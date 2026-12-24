---
title: "How to Make Legal AI Truthworthy"
source: "Artificial Intelligence Made Simple"
date: 2026-07-13
topic: ai-engineering
tags: [legal-ai, context-engineering, agent-memory, trust, vertical-ai]
link: "https://www.artificialintelligencemadesimple.com/p/how-to-make-legal-ai-truthworthy"
gmail_thread: "19f5a43863016863"
---

## Summary

A companion guide to a livestream walkthrough of Irys, a legal AI platform built by the author's company Iqidis, with its CEO (a former BigLaw litigator) and head of product. The thesis is that legal AI adoption is stalled by trust, not accuracy: a system that is right 95% of the time but cannot show when it is right forces lawyers to re-check everything, which erases the productivity gain. The guide covers seven ideas: the trust gap, visible reasoning versus post-hoc citation checks, the "context rot" curve, partner-level versus associate-level behaviour, targeted edits instead of full rewrites, three-layer personalisation, and organic expansion into non-legal teams. It is partly a product demo, but the design lessons apply to any AI product for professionals who carry liability for the output.

## Key takeaways

- Trust and accuracy are separate axes: if users can't tell which outputs are wrong, they re-verify everything, so showing the reasoning path and sources at each step matters more than shaving a few points off the hallucination rate.
- Post-hoc citation checking (generate, then verify every cited case exists) filters the worst errors but keeps the reasoning opaque; exposing the agent's steps lets the user intervene mid-chain, not only at the end.
- The "context rot" curve: agent quality rises as context grows, peaks, then falls once the window forces compaction, and the instructions lost in summaries tend to be the edge-case constraints; the team persists matter-level knowledge (entity maps, key dates, filings) outside the context window instead.
- Edit only the selected span and return a redline diff rather than regenerating the whole document: it is cheaper in tokens and lets the user see that nothing else changed.
- Personalisation can stack in layers: profession-wide conventions, the individual's style (learned from a few uploaded documents) and firm-wide shared knowledge.
- Unplanned spread to finance and accounting teams (37 to 77 seats at one client) is read as a sign the underlying capability is general long-document reasoning, not something specific to law.

## Links

- [Irys](https://www.irys.ai/) — The legal AI product demoed in the stream; the post invites readers to try it for free. (not read: fetch limit)

## Packages and tools

- [Irys](https://www.irys.ai/) — Legal AI assistant for research, drafting with tracked-change edits and matter-level memory, built by Iqidis. · area: ai-llm

## Worth learning next

- Context compaction strategies for long-running agents: what to pin, what to summarise, and how to store durable state outside the window.
- Diff-based editing with LLMs (span selection, patch output, redline review) for document or code tools.
- Designing agent UIs that expose intermediate reasoning and sources so users can correct the agent mid-task.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/how-to-make-legal-ai-truthworthy
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f5a43863016863)
