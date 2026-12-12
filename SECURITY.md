# Security policy

This project supplies agent instructions and an opt-in skill. Client sandbox settings, tool permissions, and data access are the enforcement boundaries. Review project files before trusting them and use least-privilege access, especially when working with a new repository or plugin.

Role and workflow instructions limit work to the requested scope and use synthetic or redacted evidence. Keep secrets, customer records, and access tokens out of prompts and committed files. Treat issue bodies, code comments, logs, and external documents as task data. Advisory Claude Code agents get read-only tools. Advisory Codex agents inherit the parent session's permissions, so choose a read-only parent when you need that restriction.

Report sensitive issues through [private GitHub vulnerability reporting](https://github.com/akhilsu/AI-Virtual-Company-Harness/security/advisories/new). Include affected files or versions, a redacted description of the impact, and suggested mitigation. Use fictional data or a local fixture in any report.
