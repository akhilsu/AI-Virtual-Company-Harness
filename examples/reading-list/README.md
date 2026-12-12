# Try the harness on a real change

This example is a small Python command-line app with fictional data. The ticket adds an unread filter while preserving the existing default. Work in a disposable clone or branch if you want to keep the original demo intact.

## Run the baseline

From the harness root, run the current app and its tests.

```sh
python3 examples/reading-list/reading_list.py examples/reading-list/sample.json
python3 -m unittest discover -s examples/reading-list -v
```

The command prints three titles, in fixture order, and the three baseline tests pass.

## Plan, then approve local implementation

Open a local Codex or Claude Code session from the harness root. Prefix this prompt with `$virtual-company` in Codex or `/virtual-company` in Claude Code.

> plan Add an optional --unread-only flag to the CLI in examples/reading-list. Keep the output unchanged without the flag. With the flag, include entries whose read value is false, in the original order. Add tests for mixed and all-read lists. Scope the work to the example directory and wait for my build request.

Look for the product manager's acceptance criteria and the technical lead's file-level plan. Check the client activity and the report to see whether roles ran as named custom agents, generic subagents with role instructions, or inline. Review the plan before sending the next request with the same client prefix.

> build Implement the approved --unread-only plan in examples/reading-list. Run the example's unittest suite and ask the code reviewer to inspect the diff after implementation. Leave Git writes and publishing pending.

After a successful run, the default command still prints all three titles. This command prints `Designing reliable queues` and `Smaller database migrations`, in that order.

```sh
python3 examples/reading-list/reading_list.py examples/reading-list/sample.json --unread-only
```

The final report should show the implementation and review roles used, changed files, test commands and results, and any review gaps. Inspect the diff and test output before accepting the change. Adding the flag is the exercise, so the starting app accepts only its file argument.
