---
title: "How I AI: How to write AI agent loops in Claude Code and Codex + How Claude Mythos found a 15-year-old bug in Mozilla Firefox"
source: "Lenny's Newsletter (How I AI)"
date: 2026-06-22
topic: llm-usage
tags: [agent-loop, claude-code, codex, subagents, agent-harness, appsec]
link: "https://www.lennysnewsletter.com/p/how-i-ai-how-to-write-ai-agent-loops"
gmail_thread: "19eefe2eceab4998"
---

## Summary

The weekly How I AI digest with two episodes. The first is a beginner-friendly tutorial on "loop engineering": the difference between heartbeats, crons, hooks and goal-based loops, with real automations built in Claude Code and Codex (a daily PR-review loop and a weekly skills loop that spawns its own subagents). The second has a Mozilla distinguished engineer explaining how a custom harness around Claude Mythos helped ship 423 Firefox security fixes in one month: LLM-scored file prioritisation, goal loops, crash-based verification and a verifier subagent, with humans still reviewing patches.

## Key takeaways

- A loop is just a prompt that fires itself (on a schedule, a hook or a goal); write it like a job description: what to check, how often, what output, who to alert.
- Goal loops stop when the outcome is validated, not on a timer, so vague success criteria make them loop forever and burn tokens; monitor cost and output quality from day one.
- Firefox's false positives nearly vanished with two-stage verification: the agent must trigger a real crash in a fuzzing build, then a verifier subagent checks the report isn't based on test-only configuration.
- Prioritise a huge codebase with a simple LLM judge scoring each file on likelihood of memory-safety bugs and reachability from a web page.
- Build the harness on the vendor's own agent SDK (Claude Agent SDK, OpenAI Agents SDK) rather than third-party frameworks, since models are tuned for their own tooling; it can be done in an afternoon.
- Agents fix the one reported spot; humans still need to ask "where else does this pattern occur?"; and defenders should scan with several models and harnesses because each finds different bugs.

## Links

### How to write AI agent loops in Claude Code and Codex

- [How I AI: Designing AI Agent Loops in Claude Code and Codex](https://www.chatprd.ai/how-i-ai/how-i-ai-designing-ai-agent-loops-in-claude-code-and-codex) — Episode write-up explaining loop types and walking through the PR-review and skills loops. (not read: fetch limit)
- [Build a Self-Improving AI to Generate Agent Skills in Codex](https://www.chatprd.ai/how-i-ai/workflows/build-a-self-improving-ai-to-generate-agent-skills-in-codex) — Workflow for a weekly Codex automation that reviews merged PRs, finds missing agent skills and spawns subagents to validate each with a goal loop. (not read: fetch limit)
- [Automate Daily Pull Request Reviews with a Claude Code Agent](https://www.chatprd.ai/how-i-ai/workflows/automate-daily-pull-request-reviews-with-a-claude-code-agent) — Workflow for a scheduled Claude Code loop that checks open PRs and spins off subagents to babysit each one until merge checks pass. (not read: fetch limit)

### How Claude Mythos found a 15-year-old bug in Mozilla Firefox

- [How Mozilla Fixed 500 Security Bugs with Claude Mythos](https://www.chatprd.ai/how-i-ai/how-mozilla-fixed-500-security-bugs-with-mythos) — Episode write-up on the Firefox bug-hunting harness, verification and human review. (not read: fetch limit)
- [Create an AI-Powered Patch and Verification Loop for Security Bugs](https://www.chatprd.ai/how-i-ai/workflows/create-an-ai-powered-patch-and-verification-loop-for-security-bugs) — Workflow pairing a patching agent with crash reproduction and a verifier subagent before humans review. (not read: fetch limit)
- [Use an LLM as a Security Judge to Prioritize Codebase Analysis](https://www.chatprd.ai/how-i-ai/workflows/use-an-llm-as-a-security-judge-to-prioritize-codebase-analysis) — Workflow for scoring files by memory-safety risk and web reachability to decide where agents look first. (not read: fetch limit)
- [Build an AI Agentic Harness for Automated Security Bug Hunting](https://www.chatprd.ai/how-i-ai/workflows/build-an-ai-agentic-harness-for-automated-security-bug-hunting) — Workflow for wrapping a vendor agent SDK with the tools needed to find, reproduce and fix bugs. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent; used for the scheduled PR-review loop with subagents. · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent; used for goal loops and the weekly skills automation. · area: ai-llm
- [Claude Agent SDK](https://www.npmjs.com/package/@anthropic-ai/claude-agent-sdk) — Programmatic wrapper around Claude Code that streams JSON and exposes hooks; the base of Firefox's harness. · area: ai-llm
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) — OpenAI's vendor agent framework, recommended alongside Anthropic's over third-party frameworks. · area: ai-llm
- [Claude Cowork](https://claude.com/) — Anthropic's desktop agent; its scheduled morning briefing is offered as a no-code first loop. · area: ai-llm

## Worth learning next

- Writing goal loops with verifiable success criteria and cost caps for your own repos (PR triage, dependency updates).
- Building a small harness on the Claude Agent SDK in Node.js that scores files and runs a verify-then-report loop.
- Applying the same score-then-verify pattern to performance or tech-debt hunting in a backend codebase.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-how-to-write-ai-agent-loops
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eefe2eceab4998)
