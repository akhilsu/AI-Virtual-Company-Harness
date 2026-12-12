import io
import json
import os
import re
import subprocess
import tempfile
import tomllib
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from scripts import harness


class AgentConfigurationTests(unittest.TestCase):
    def test_checked_in_outputs_match_sources(self):
        self.assertGreater(harness.sync(harness.ROOT, check=True), 3)

    def test_clients_share_role_names_instructions_and_workflow_routes(self):
        actual_names = set()
        for agent_file in (harness.ROOT / ".codex/agents").glob("avc-*.toml"):
            with self.subTest(role=agent_file.stem):
                codex = tomllib.loads(agent_file.read_text(encoding="utf-8"))
                self.assertEqual(set(codex), {"name", "description", "developer_instructions"})
                self.assertEqual(codex["name"], agent_file.stem)
                actual_names.add(codex["name"])
                claude_file = harness.ROOT / ".claude/agents" / f"{agent_file.stem}.md"
                _, frontmatter, body = claude_file.read_text(encoding="utf-8").split("---\n", 2)
                fields = dict(line.split(": ", 1) for line in frontmatter.splitlines())
                self.assertEqual(fields["name"], codex["name"])
                self.assertEqual(json.loads(fields["description"]), codex["description"])
                self.assertEqual(fields["model"], "inherit")
                self.assertEqual(body.split("-->\n\n", 1)[1], codex["developer_instructions"])
                role_file = harness.ROOT / "roles" / f"{agent_file.stem.removeprefix('avc-')}.toml"
                role = tomllib.loads(role_file.read_text(encoding="utf-8"))
                expected = {"Read", "Grep", "Glob"}
                if role["access"] == "implementation":
                    expected |= {"Edit", "Write", "Bash"}
                self.assertEqual(set(fields["tools"].split(", ")), expected)

        workflow = (harness.ROOT / "workflows/virtual-company.md").read_text(encoding="utf-8")
        routed = set(re.findall(r"`(avc-[a-z0-9-]+)`", workflow)) - {"avc-"}
        self.assertTrue(routed)
        self.assertFalse(routed - actual_names, f"Missing routed agents: {routed - actual_names}")

    def test_workflow_is_user_invoked_in_both_clients(self):
        codex = harness.ROOT / ".agents/skills/virtual-company/agents/openai.yaml"
        claude = harness.ROOT / ".claude/skills/virtual-company/SKILL.md"
        self.assertIn("allow_implicit_invocation: false", codex.read_text(encoding="utf-8"))
        self.assertIn("disable-model-invocation: true", claude.read_text(encoding="utf-8"))
        self.assertIn("$ARGUMENTS", claude.read_text(encoding="utf-8"))


class InstallationTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.project = Path(directory.name)

    def install(self, client="both", apply=False):
        output = io.StringIO()
        with redirect_stdout(output):
            harness.install(harness.ROOT, self.project, client=client, apply=apply)
        return output.getvalue()

    def test_preview_is_read_only_then_install_is_idempotent(self):
        self.assertIn("Would add", self.install())
        self.assertEqual(list(self.project.iterdir()), [])
        self.install(apply=True)
        self.assertTrue((self.project / ".codex/agents/avc-code-reviewer.toml").is_file())
        self.assertTrue((self.project / ".claude/agents/avc-code-reviewer.md").is_file())
        self.assertTrue((self.project / ".agents/skills/virtual-company/SKILL.md").is_file())
        self.assertTrue((self.project / ".claude/skills/virtual-company/SKILL.md").is_file())
        self.assertIn("0 added", self.install(apply=True))

    def test_single_client_preserves_local_configuration(self):
        originals = {
            Path("AGENTS.md"): "Existing Codex instructions.",
            Path("CLAUDE.md"): "Existing Claude Code instructions.",
            Path(".codex/config.toml"): 'approval_policy = "on-request"',
            Path(".claude/settings.json"): '{"permissions":{}}',
        }
        for relative, contents in originals.items():
            path = self.project / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(contents, encoding="utf-8")

        self.install(client="codex", apply=True)
        self.assertTrue((self.project / ".codex/agents").is_dir())
        self.assertFalse((self.project / ".claude/agents").exists())
        for relative, contents in originals.items():
            self.assertEqual((self.project / relative).read_text(encoding="utf-8"), contents)

    def test_conflict_prevents_all_writes(self):
        conflict = self.project / ".claude/agents/avc-code-reviewer.md"
        conflict.parent.mkdir(parents=True)
        conflict.write_text("Keep my local agent.", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "existing content differs"):
            self.install(apply=True)
        self.assertFalse((self.project / ".codex").exists())
        self.assertEqual(conflict.read_text(encoding="utf-8"), "Keep my local agent.")

    def test_non_directory_parent_refuses_installation(self):
        conflict = self.project / ".claude"
        conflict.write_text("Existing file", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "parent path is not a directory"):
            self.install(apply=True)
        self.assertFalse((self.project / ".codex").exists())

    def test_symbolic_link_refuses_installation(self):
        with tempfile.TemporaryDirectory() as outside:
            try:
                (self.project / ".claude").symlink_to(outside, target_is_directory=True)
            except (OSError, NotImplementedError) as exc:
                self.skipTest(f"Cannot create symbolic links: {exc}")
            with self.assertRaisesRegex(ValueError, "symbolic link"):
                self.install(apply=True)
            self.assertEqual(list(Path(outside).iterdir()), [])
            self.assertFalse((self.project / ".codex").exists())


    @unittest.skipUnless(os.name == "nt", "Windows directory junctions require NTFS")
    def test_directory_junction_refuses_installation(self):
        with tempfile.TemporaryDirectory() as outside:
            subprocess.run(
                ["cmd.exe", "/d", "/c", "mklink", "/j", ".claude", outside],
                cwd=self.project,
                capture_output=True,
                check=True,
            )
            with self.assertRaisesRegex(ValueError, "directory junction"):
                self.install(apply=True)
            self.assertEqual(list(Path(outside).iterdir()), [])
            self.assertFalse((self.project / ".codex").exists())


if __name__ == "__main__":
    unittest.main()
