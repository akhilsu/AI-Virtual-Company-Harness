# Workflow guide

Start the harness with `$virtual-company` in Codex or `/virtual-company` in Claude Code. Add a mode, an outcome, relevant paths or a commit range, and any constraints. Your current session coordinates the work and remains responsible for integrating findings.

## Pick a mode

- **Plan** turns a brief into acceptance criteria and an implementation sequence. Give it the current behavior, the intended change, and any constraints. A product specialist scopes the outcome and a technical lead grounds it in the code.
- **Build** makes an authorized local change. Give it concrete acceptance criteria and indicate how you want it checked. A specialist implements the change and the coordinator asks a separate reviewer to inspect the actual diff when delegation is available.
- **Review** checks a patch or commit range. Give it the baseline and explain the intended behavior. Expect findings with locations, impact, and a suggested check or fix.
- **Triage** prioritizes evidence and the next safe checks. Share a redacted report, approximate scope of impact, and observed versus expected behavior.
- **Release** drafts an evidence-based go/no-go recommendation. Supply validation, compatibility, and rollout evidence. Expect missing gates, ownership, monitoring, and recovery criteria.
- **Docs** drafts or edits local documentation, depending on your request. Give it an audience, a task they need to complete, and references.
- **Role** invokes a named specialist for focused work. For example, ask `role avc-performance-engineer Design a local benchmark for report generation.` Use the [agent roster](roles.md) to find other roles.

For cross-layer changes, ask for a plan first, then use build after reviewing it. Two independent roles can inspect the same diff in parallel. Assign writers disjoint paths or work sequentially, and ask the coordinator to inspect and integrate the changes before review.

## Supply evidence for handoffs

A handoff is what one worker passes to the next. For a review, give the reviewer the actual patch, called a diff, and the behavior the change is meant to preserve. The reviewer returns findings that the coordinator can verify.

A handoff should include the assignment, scope, relevant files or diff, acceptance criteria, expected output, and any limits on edits or tool use. Use direct questions when a decision requires domain expertise.

A useful review result gives the location of a defect, the conditions that trigger it, why it matters, and how to verify the intended behavior. Treat tests as evidence only when the report records what ran and what happened. A separate specialist review still leaves the human maintainer responsible for acceptance.

## Approval gates and run summaries

A build request can authorize edits in your project. Review, triage, and release stay advisory. The coordinator presents the exact target and impact of proposed Git writes, external posts, deployment, or shared-system changes. Continue only after the responsible human makes the decision and authorizes the action using the client's normal permissions.

Ask for a redacted run summary when a task needs an audit trail. Include the objective, roles actually invoked, changes or findings, check results, unresolved issues, and any pending decision. Keep credentials and private identifiers out of run records.
