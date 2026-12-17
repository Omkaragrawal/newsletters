---
title: "AI Agent Engineering Interview #61 - The Evolved Harness Trap"
source: "AI Interview Prep"
date: 2026-12-04
topic: ai-engineering
tags: [agent-harness, self-improving-agents, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-61"
gmail_thread: "1a24014a4a9622e4"
---

## Summary

A paid interview question: an agent has spent three months self-evolving its harness for Objective A and the product pivots to Objective B; keep the evolved harness or reset? The public part rejects both extremes, because an evolved harness is a mix of parts with different value after a pivot, and keeping all of it causes silent negative transfer. Only the first category of parts (transferable capabilities) is visible; the rest is paywalled.

## Key takeaways

- Don't keep or reset the whole harness after an objective change; strip it for parts.
- Transferable capabilities usually survive a pivot: better tools (line-range file reads, a cleaner edit tool), solid error handling, sane memory read/write.
- Objective-specific adaptations are dead weight or worse: kept wholesale they cause negative transfer (the "tank treads on a plane" analogy).
- Remaining categories and the decision procedure: not available (paywall).

## Links

- [AI Agent Engineering Interview #61](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-61) — The post; only the scenario and the first category of harness parts are public (not read: paywall for the rest).

## Worth learning next

- Tracking which harness changes were tuned for which objective (versioned prompts and tools with eval provenance).
- Transfer vs negative transfer in prompt and tool optimisation.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-61
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a24014a4a9622e4)
