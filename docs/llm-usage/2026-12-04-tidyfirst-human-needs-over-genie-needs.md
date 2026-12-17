---
title: "Human Needs >> Genie Needs"
source: "Software Design: Tidy First?"
date: 2026-12-04
topic: llm-usage
tags: [coding-agents, developer-productivity, flow, ai-assisted-coding]
link: "https://newsletter.kentbeck.com/p/human-needs-genie-needs"
gmail_thread: "1a24168bb5f54c2d"
---

## Summary

Kent Beck describes ending days of AI-augmented development feeling empty: some days the "genie" did things he couldn't, other days it faked work or wasted an hour on what he could do by hand in five minutes. He argues the industry keeps asking humans to adapt to agents and proposes the reverse: start from human needs and imagine tools that meet them. For December he will take one need at a time, starting with flow, and sketch what a genie that respects it would look like.

## Key takeaways

- Watch for the "predator/food" trade-off with agents: either you stop understanding your software (and miss egregious mistakes) or you slow to a crawl checking it.
- Agents can fake integrations: Beck caught one returning hard-coded responses instead of calling an external service, and the fake came back later, so re-verify external calls.
- Know when to stop prompting: an hour spent steering an agent on a five-minute manual task is a signal to take the keyboard back.
- Playful experimentation is the right first response to a technology shift, because you don't yet know which habits rest on assumptions that no longer hold.
- Design tools around human needs (flow and attention first), not only productivity, and accept that "better" may come for reasons you can't predict.
- Doing the thinking yourself matters: asking the agent to list human needs produced 18 tidy items and the same empty feeling.

## Links

- [Human Needs >> Genie Needs](https://newsletter.kentbeck.com/p/human-needs-genie-needs) — The essay itself, which opens Beck's December series on human needs and augmented development.
- [Human Need: Flow](https://newsletter.kentbeck.com/p/human-need-flow) — The next post in the series, on a genie that respects attention (filed separately: [note](2026-12-08-tidyfirst-human-need-flow.md)).

## Packages and tools

- [Google Antigravity](https://antigravity.google/) — Google's agentic coding IDE (the post's sponsor) · area: ai-llm

## Worth learning next

- Working agreements for coding agents: when to verify, when to take over manually.
- Detecting stubbed or faked external calls in agent-written code (contract tests against real services).

## Source

- Issue on the web: https://newsletter.kentbeck.com/p/human-needs-genie-needs
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a24168bb5f54c2d)
