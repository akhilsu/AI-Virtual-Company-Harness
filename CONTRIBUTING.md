# Contributing

Use Python 3.11 or newer. The repo uses standard-library tooling for generation, installation, and automated checks.

- Update `roles/<slug>.toml` for a role. Use a lowercase hyphenated slug. Give the role a clear task, practical working steps, and a concrete handoff. Select advisory access unless the role needs scoped local edits or command execution.
- Update `roles/_policy.md` for boundaries common to every agent, or `workflows/virtual-company.md` for shared orchestration.
- Regenerate the native files and role roster, run the checks, then review the diff. Avoid editing generated files directly.
- Use fictional examples and keep the smallest useful scope per commit. Check [security reporting](SECURITY.md) for sensitive issues.

```sh
python3 scripts/harness.py sync
python3 scripts/harness.py check
python3 -m unittest discover -s tests -v
python3 -m unittest discover -s examples/reading-list -v
git diff --check
```

For workflow changes, run the [demo](examples/reading-list/README.md) in a disposable checkout in each client you have available. Record the client version and whether a named role appeared as a native subagent.
