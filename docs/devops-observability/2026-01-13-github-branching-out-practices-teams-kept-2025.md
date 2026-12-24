---
title: "The software practices teams didn't abandon in 2025 (and why they still matter)"
source: "GitHub (Branching Out, LinkedIn)"
date: 2026-01-13
topic: devops-observability
tags: [mcp, github-copilot, open-source, documentation, developer-workflow]
link: "https://www.linkedin.com/pulse/software-practices-teams-didnt-abandon-2025-why-still-matter-github-gygkc"
gmail_thread: "19bb88d41b445d8d"
---

## Summary

GitHub's LinkedIn newsletter picks three habits that survived 2025 despite the churn of new tools: caring about how tools fit together (with MCP as the example), building small purpose-built tools, and making a project's values visible through its repository files. Each idea comes with a few concrete steps to try in a repo today.

## Key takeaways

- When adding an AI agent to a repo, give it MCP-backed tools with scoped access (issues, PRs, security findings, workflows) and start read-only with an explicit allowlist before granting write access.
- MCP's value is plumbing: one consistent way for agents to reach real tools and context, instead of custom glue code per integration.
- Small, single-purpose builds (a README stating the problem, one branch, one script or workflow, one merged PR) are easier to understand, maintain and grow than a planned "product".
- Project health files carry the project's values: README (what it is, who it is for, what it won't do), CONTRIBUTING, SECURITY (how to report issues), plus CODE_OF_CONDUCT, SUPPORT and FUNDING where they fit.

## Links

- [The software practices teams didn't abandon in 2025](https://www.linkedin.com/pulse/software-practices-teams-didnt-abandon-2025-why-still-matter-github-gygkc) — The full post; the email carries the whole text, and its podcast links are LinkedIn redirects not listed here. (not read: failed)

## Packages and tools

- [GitHub Copilot coding agent](https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent) — GitHub's agent that works issues and opens PRs; can be extended with MCP servers. · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Open standard for connecting AI agents to tools and data. · area: ai-llm

## Worth learning next

- Configure an MCP server for a coding agent with read-only scopes first, and review what the agent can reach.
- Add SECURITY.md and CONTRIBUTING.md to your own repos.

## Source

- Issue on the web: https://www.linkedin.com/pulse/software-practices-teams-didnt-abandon-2025-why-still-matter-github-gygkc
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bb88d41b445d8d)
