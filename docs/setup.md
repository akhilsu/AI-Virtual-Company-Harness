# Setup and client usage

Use a current local Codex or Claude Code release that supports project-scoped custom agents and skills. Each client uses its own sign-in and model access. Project and organization settings can limit delegation and file or shell access.

## Install into a project

Run this from the harness clone. Replace the destination with your existing project directory. Use `--client codex` or `--client claude` to install a single client.

```sh
python3 scripts/harness.py install "/path/to/project" --client both
python3 scripts/harness.py install "/path/to/project" --client both --apply
```

On Windows, if Python was installed with the Python launcher, use `py -3 scripts/harness.py install "C:\path\to\project" --client both` and repeat with `--apply`. On any platform use an interpreter at version 3.11 or newer.

The installer prints every new path, skips identical files, and reports differing files before writing anything. Review conflicts in your project, including local customizations, before applying. The installer also reports a conflict when a symbolic link or Windows directory junction redirects one of its destination paths. It leaves client settings and repository instruction files untouched.

### Copy individual files

You can also download or clone the harness and copy the desired files, including their hidden directories, to these relative locations in your project. Merge into existing folder trees and inspect any same-name file before replacing it. When using the workflow, copy the full agent set for that client so every route is available.

| Client | Project-scoped agents | Project-scoped skill |
| --- | --- | --- |
| Codex | `.codex/agents/avc-*.toml` | `.agents/skills/virtual-company/` |
| Claude Code | `.claude/agents/avc-*.md` | `.claude/skills/virtual-company/` |

### Update or remove

Preview the installer from the new checkout to see which files are new or differ. Inspect any conflicts with `git diff --no-index` or a file comparison tool and copy the incoming version or retain your customization. Re-run the preview after resolving differences. Git is useful for reviewing updates to checked-in project configuration.

To uninstall, remove the harness's `avc-*` agent files and `virtual-company` skill directory for that client after reviewing your customizations. Leave other files in the client configuration directories in place. Start a fresh session after changing files.

## Codex

1. Open your project in a new local desktop chat, or run `codex` from its root in a terminal.
2. Invoke `$virtual-company`, select the skill if prompted, and append a request such as `review the changed validation rules and list regression risks`. You can also invoke the skill from the client's skill picker.
3. If the session can select a named custom agent, ask `Use the avc-code-reviewer subagent to review the current diff. Report issues with file references.` Inspect the subagent activity in the client. In the CLI you can use `/subagents`.

Some Codex sessions can spawn subagents without exposing custom-agent selection. In those sessions, use `$virtual-company role avc-code-reviewer` for a separate subagent that receives the role instructions in its task. Look for the workflow's report of how the role ran.

When the client asks about project trust, confirm only after reviewing the files you have installed in the project. Advisory Codex roles are instructed to do read-only work. Codex custom agents inherit the parent session's sandbox. For enforced read-only work in the CLI, start the entire session with `codex --sandbox read-only`.

[Codex custom agents](https://learn.chatgpt.com/docs/agent-configuration/subagents) · [Codex skills](https://learn.chatgpt.com/docs/build-skills)

## Claude Code

1. Run `claude` from the project root and start a fresh session.
2. Type `/virtual-company review the changed validation rules and list regression risks`.
3. To use one agent directly, type `@` and select an `avc-*` agent, or send `@agent-avc-code-reviewer Review the current diff and report issues with file references.` The `/agents` command lists available agents in an interactive session.

Claude Code advisory agents have `Read`, `Grep`, and `Glob`. Pass relevant diffs and command results through the coordinating session when they are needed. Implementation agents also have editing and shell tools, subject to client permissions.

[Claude Code custom agents](https://code.claude.com/docs/en/sub-agents) · [Claude Code skills](https://code.claude.com/docs/en/skills)

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Skill or agent is missing | Confirm the exact paths above, including the leading dot. Open a fresh local session from the project root and check client version, project trust, and managed restrictions. |
| The installer reports a conflict | Compare your project file to the incoming file. The preview prints the path so you can retain or merge your changes. |
| Review agent did not see a change | Specify the diff or commit range in your request. Ask the coordinator to pass it, its affected paths, and acceptance criteria to the reviewer. |
| The client reports a generic subagent or inline work | The current session controls custom role selection and delegation. A generic subagent is a separate worker given the role instructions. Inline review is performed by the coordinator. Use the reported mode to decide whether further review is needed. |
| Shell checks need permission | Use the client's normal approval flow after reviewing the command and target. For advisory work, provide the redacted result yourself. |
| The workflow used too much context | Ask for one named role and supply a small set of files or a focused diff. |
