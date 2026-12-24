---
title: "How to Do AI-Assisted Engineering"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-03-23
topic: llm-usage
tags: [ai-assisted-engineering, spec-driven-development, claude-md, ai-code-review, parallel-agents]
link: "https://newsletter.eng-leadership.com/p/how-to-do-ai-assisted-engineering"
gmail_thread: "19d17895ac5f364b"
---

## Summary

A special edition in which 15 engineers and engineering leaders (from Coupa, Capital
One, Slack, GitHub, Wiley, startups and solo founders) describe how they use AI across
ideation, design, building, review, merging and monitoring. Common threads: invest in
specs and design before code, codify standards in instruction files and reusable
workflows or skills, separate generation from verification with different agents or
modes, keep humans on merge and deploy decisions, and turn every recurring mistake into
a rule or check the agent can apply next time. The issue closes with John Crickett's
full phased workflow (project skeleton, EARS requirements, per-task specs, one task per
context, review-and-fix plans).

## Key takeaways

- Design is the new bottleneck: one founder spends up to half the project on AI-assisted design (10+ iterations, challenging every table and failure mode) because "AI can build code fast, but it can't fix bad architecture"; the design doc becomes the implementation brief.
- Separate generation from verification: a different agent or mode writes tests and reviews code (correctness, then security, then performance), and a second agent checks tests aren't just testing mocks.
- Codify every repeated instruction: global and project CLAUDE.md files (branch names, PR templates, lint and type checks before every commit, "never propose changes to code you haven't read"); one Slack engineer shipped a SEV2 fix in 27 minutes using MCPs for Slack, feature flags and analytics.
- Keep context small and fresh: CLAUDE.md under 100 lines plus architecture docs, plan until the context is about 40% used, clear context between tasks, and record learnings in a memory file for the next session.
- Reusable workflows beat ad hoc prompts: separate instructions, resources and scripts (the Agent Skills pattern) for pre-PR review, PR prep and planning from tickets.
- AI raises cognitive load and tech-debt speed rather than lowering them; it amplifies your current process, so tighten linting, dependency checks and review before scaling it up.
- At GitHub's infrastructure org, AI assists docs, code and review, but merging and deployment stay human or classic CI/CD; Figma MCP gets front-end layouts about 85 to 90% right, with spacing and sizes needing fixes.
- Crickett's loop: AGENTS.md (commands, structure, process rules like "never change a test to make it pass"), requirements in EARS syntax, a plan table with one spec per task, then "pick the next task, write tests, implement, lint, record learnings, stop after one task".

## Links

- [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD) — Agile AI-driven development framework with role-based agents, used by one team for ideation and requirements. (not read: fetch limit)
- [CCPM (Claude Code Project Manager)](https://github.com/automazeio/ccpm) — Project management system for Claude Code built on GitHub Issues and spec-driven tasks. (not read: fetch limit)
- [Every's compound engineering](https://every.to/p/compound-engineering) — Every's approach where each solved problem is fed back into agent instructions so later work gets easier; cited as inspiration. (not read: fetch limit)
- [The StrongDM Software Factory](https://www.strongdm.com/blog/the-strongdm-software-factory-building-software-with-ai) — StrongDM's pipeline where agents write and validate software with minimal human coding, cited as inspiration. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Primary coding agent for most contributors, with plan mode, skills, hooks, plugins and MCP servers. · area: ai-llm
- [OpenAI Codex](https://openai.com/codex/) — Used for nightly unattended codebase scans that open tickets and fix PRs, and for small async tasks. · area: ai-llm
- [Cursor](https://cursor.com) — AI IDE used as a thinking partner for refactors, tests and query-plan analysis. · area: ai-llm
- [Windsurf](https://windsurf.com/) — AI IDE whose Workflows hold reusable structured prompts. · area: ai-llm
- [Langfuse](https://github.com/langfuse/langfuse) — LLM observability for AI features in production. · area: observability
- [uv](https://github.com/astral-sh/uv) — Fast Python package manager. · area: build-tooling
- [Bun](https://bun.sh) — Fast JS/TS runtime and package manager. · area: runtime
- [CodeRabbit](https://www.coderabbit.ai/) — AI pull request reviews. · area: ai-llm
- [Bito](https://github.com/gitbito/CodeReviewAgent) — AI code review agent for pull requests. · area: ai-llm
- [CodeQL](https://codeql.github.com/) — Static analysis run in CI alongside AI reviews. · area: security
- [Google Stitch](https://stitch.withgoogle.com/) — AI UI design tool used to extend pages without a designer. · area: frontend-ui
- [GitHub CLI](https://cli.github.com/) — Draft PR creation with auto-merge from the agent. · area: cli-terminal
- [Warp](https://www.warp.dev/) — Terminal used with Claude Code. · area: cli-terminal
- [AGENTS.md](https://agents.md/) — Open format for agent instruction files; CLAUDE.md can simply point to it. · area: ai-llm
- [Figma MCP server](https://mcp.figma.com/mcp) — Gives coding agents Figma design data for front-end implementation. · area: ai-llm

## Worth learning next

- EARS requirement syntax and per-task spec files for agent-driven work on a Node.js service.
- Setting up a separate review agent in CI (GitHub Actions) with custom review rules.
- Writing a lean CLAUDE.md or AGENTS.md plus a memory/learnings file for a backend repo.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-to-do-ai-assisted-engineering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d17895ac5f364b)
