---
title: "How to Use AI to Onboard Into a Codebase Faster"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-05-10
topic: llm-usage
tags: [claude-code, onboarding, prompting, plan-mode, claude-md]
link: "https://newsletter.eng-leadership.com/p/how-to-use-ai-to-onboard-into-a-codebase"
gmail_thread: "19e125fa7afb051a"
---

## Summary

Guest author Jeff Morhous, a senior engineer in healthcare, shares a tool-agnostic playbook for getting productive in an unfamiliar repo with a coding agent in a few hours. It has four steps (initial understanding with `/init`, architecture mapping, finding the test strategy, getting the app running) plus a bonus step of making the agent write a change plan before touching code. Each step comes with a ready-to-use prompt and notes on where Claude Code and Cursor differ.

## Key takeaways

- AI pays off most where you don't know the code: in a familiar repo typing a small change yourself is often faster, but in a new repo skipping AI costs hours.
- Start with existing `CLAUDE.md`/`AGENTS.md`, or run `/init` with a strong reasoning model (Opus); cheaper models in plan mode miss architecture more often, so the extra tokens up front are worth it.
- Architecture prompt pattern: top-level apps and libraries, a top-10 directory map, runtime boundaries (API, domain, persistence, async jobs, config), a Mermaid dependency diagram, and exact file citations for every claim, with "do not edit files". Cursor's Ask Mode draws the diagram better than Claude Code.
- Find the fastest local confidence loop (which commands to run before a PR, how fixtures, mocks and testcontainers work); most agent quality problems trace back to setup that stops the agent validating its own output.
- Setup prompt: only steps you can justify from repo files (README, Makefile, package files, devcontainer), ending in a smoke test of one key flow.
- Before any change, ask for a plan in plan mode: files involved, smallest safe change, patterns to follow, risks, tests, manual checks, open questions, with facts separated from assumptions. Correcting a plan is far cheaper than correcting edits across 8 files.
- Rough time budget: 10 to 30 minutes validating `/init` output, 20 to 40 minutes on architecture, about 15 on tests, then setup.

## Links

- [Claude Code best practices](https://code.claude.com/docs/en/best-practices) — Anthropic's guide, which lists codebase onboarding as a core workflow and gives the "I'm new to this codebase, can you explain it?" prompt. (not read: fetch limit)
- [How Anthropic teams use Claude Code](https://www.anthropic.com/news/how-anthropic-teams-use-claude-code) — Case study where several internal teams use Claude Code for onboarding. (not read: fetch limit)
- [Jeff Morhous on Substack (The AI-Augmented Engineer)](https://substack.com/@jeffmorhous) — The guest author's newsletter on using AI as an engineer. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent; `/init` generates `CLAUDE.md`, plan mode drafts changes without editing. · area: ai-llm
- [Cursor](https://cursor.com) — AI editor; Ask Mode explores and explains a repo and renders good diagrams. · area: ai-llm
- [OpenAI Codex](https://github.com/openai/codex) — OpenAI's coding agent; the same framework applies. · area: ai-llm
- [Mermaid](https://github.com/mermaid-js/mermaid) — Text-to-diagram syntax used for the dependency map. · area: utilities
- [Testcontainers](https://testcontainers.com/) — Throwaway Docker dependencies for integration tests, one of the things the test prompt looks for. · area: testing
- [Depot CI](https://depot.dev/) — Fast programmable CI engine that runs migrated GitHub Actions workflows (sponsor mention). · area: devops-infra

## Worth learning next

- Turn these prompts into reusable Claude Code skills or slash commands for every new service you touch.
- Make your own Node.js repos agent-friendly: a `CLAUDE.md` with the test loop, a devcontainer and a one-command smoke test.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-to-use-ai-to-onboard-into-a-codebase
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e125fa7afb051a)
