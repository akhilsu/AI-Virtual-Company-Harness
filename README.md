# AI Virtual Company Harness

A team of 42 software-company agents you can use in **Codex** or **Claude Code**. Ask a product manager to scope a ticket, hand work to an engineer, get an independent review, or prepare a release checklist from your project. The clients run the agents in their existing sessions, using your project context and permissions.

## Quick start

Install and sign in to a current version of [Codex](https://learn.chatgpt.com/docs/codex/cli) or [Claude Code](https://code.claude.com/docs/en/quickstart). The harness uses that client's existing access. The installer needs Python 3.11 or newer and uses the standard library.

Clone the harness. To try it immediately, launch your client from that clone and use the [runnable demo](examples/reading-list/README.md).

```sh
git clone https://github.com/akhilsu/AI-Virtual-Company-Harness.git
cd AI-Virtual-Company-Harness
```

To use the harness in an existing project, first preview the new files, then install them. Replace `/path/to/your/project` and choose `codex`, `claude`, or `both`.

```sh
python3 scripts/harness.py install "/path/to/your/project" --client both
python3 scripts/harness.py install "/path/to/your/project" --client both --apply
```

Start a fresh local client session at the root of **your project**. In Codex desktop, open that project and start a local chat. Use your project's normal trust and approval settings.

| Client | Open from the project root | First prompt |
| --- | --- | --- |
| Codex | `codex` in a terminal, or a local desktop project chat | `$virtual-company plan Add an export option for the existing report. Include acceptance criteria and a test plan.` |
| Claude Code | `claude` in a terminal | `/virtual-company plan Add an export option for the existing report. Include acceptance criteria and a test plan.` |

See the [setup guide](docs/setup.md) for Windows, copying files without Python, direct agent invocation, updates, and troubleshooting.

## Everyday engineering tasks

Use the prefix for your client, followed by one of these requests. Start with one or two roles. Additional agents add context, latency, and client usage.

| Situation | Request |
| --- | --- |
| An ambiguous ticket | `plan Turn this bug report into acceptance criteria, scope, and a file-level implementation plan.` |
| A small implementation | `build Add an empty-state message on the saved reports page. Follow existing UI patterns, add a focused check, and review the diff.` |
| Before opening a pull request | `review Compare the current branch with main. Focus on compatibility and gaps in the changed behavior.` |
| A failing test or incident report | `triage Summarize this redacted error and identify the next two local checks.` |
| Before deployment | `release Draft a go/no-go checklist with validation, monitoring, and rollback criteria.` |
| A documentation gap | `docs Update the local setup guide after verifying commands against the repository.` |
| One specialist's perspective | `role avc-software-architect Compare two ways to separate report generation from request handling.` |

The [agent roster](docs/roles.md) covers leadership, delivery, product, design, engineering, quality, security, data, operations, and customer and business functions. The [workflow guide](docs/workflows.md) explains role selection, handoffs, review, and approval gates.

## What runs on your machine

The installer adds project-scoped prompt and agent files. It previews writes, refuses conflicts, and leaves existing user settings and instructions in place. It does not make network requests. The harness ships no hooks, connectors, scheduled tasks, credential files, or production integrations.

Advisory roles produce findings and drafts. Implementation roles make scoped local edits when asked. The workflow stops for human approval before Git writes, external communications, deployments, or other actions that change shared systems. Enforce access through your client's sandbox and permissions, and keep sensitive data outside agent inputs. See the [security policy](SECURITY.md).

## Contributing

The repository is licensed under the [MIT License](LICENSE). See the [contribution guide](CONTRIBUTING.md) to update a role or workflow, rebuild native definitions, and run the checks.
