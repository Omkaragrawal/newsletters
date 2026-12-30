---
title: "12 AI Agent Design Patterns Every Engineer Should Know"
source: "The Coding Gopher"
date: 2026-12-29
topic: ai-engineering
tags: [ai-agents, agent-design, multi-agent, agent-guardrails, agent-loop]
link: "https://thecodinggopher.substack.com/p/ai-agent-design-patterns"
gmail_thread: "1a2c2894ba49881c"
---

## Summary

Part 2 of the author's AI Engineer's Field Guide: twelve agent design patterns, each shown on a real job with what it fixes, what it costs and what goes wrong next. The first five follow Anthropic's "Building effective agents" (prompt chain, router, parallel, voting, orchestrator-workers); the rest are maker-checker, handoff, the ReAct loop, plan first, reflection, shared board and human gate. The thesis: most agent projects fail from too many boxes, not a weak model, so pick the smallest shape that does the job.

## Key takeaways

- Every arrow in an agent diagram is another call to pay for, wait for and debug: start with one prompt plus a check, add one pattern at a time, and re-measure on the same 20 real cases.
- Errors compound across chains: five steps at 95% each are all right only 77% of the time, so put a plain code check between steps to stop a bad one early.
- Maker-checker is the one pattern to build if you build one: a test, compiler, schema or strict second model decides, not the model judging itself. Lock the check, because an agent allowed to edit tests will eventually delete the failing one.
- Give a router a "not sure" door and count how often it is used; without it, unseen messages get routed with full confidence, and the count shows which door is missing.
- Voting (self-consistency) lifts 80% to about 90% with three samples only if errors are independent; the same prompt often repeats the same slip, so vary wording or models, and use it only where being wrong costs more than three calls.
- Ask orchestrator helpers for findings with sources (file and line), never "a summary"; on handoff, pass a few key facts rather than the whole conversation.
- Cap ReAct loops by steps and budget and inspect runs that hit the cap (40 steps for a 6-step job means a broken tool or prompt); tell planners to re-plan when a step finds something unexpected.
- A shared board scales better than all-to-all chat (six agents means fifteen links), but give each section one owner to avoid lost writes. Gate irreversible actions (send, pay, delete, publish) in code, not prompts, and ask once per batch so approvals stay meaningful.

## Links

- Anthropic: Building effective agents — The short guide the first five patterns follow; the author calls it the best text on the topic. (not read: from issue text; redirect-only link)
- Wang et al., 2022: self-consistency — Paper on sampling several reasoning paths and taking the majority answer, strongest on maths and logic. (not read: from issue text; redirect-only link)
- OpenAI Agents SDK: handoffs — Docs for handing a conversation to another agent; the full history passes along unless filtered. (not read: from issue text; redirect-only link)
- Yao et al., 2022: ReAct — The think-act-observe loop at the core of tool-using agents. (not read: from issue text; redirect-only link)
- Shinn et al., 2023: Reflexion — Self-critique that keeps lessons in memory for the next attempt. (not read: from issue text; redirect-only link)
- The AI Engineer's Field Guide, all parts — Index of the series; next part is 8 prompt patterns. (not read: from issue text; redirect-only link)

## Packages and tools

- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) — Agent framework with handoffs between specialised agents. · area: ai-llm

## Worth learning next

- Build a maker-checker loop around a Node.js code-generation task with a locked test suite as the checker.
- Put human-approval gates for irreversible tool calls in code, with batch approval, for an agent that touches payments or email.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/ai-agent-design-patterns
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2c2894ba49881c)
