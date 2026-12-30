---
title: "AI Agent Engineering Interview #78 - The \"Capture Everything\" Trap"
source: "AI Interview Prep"
date: 2026-12-27
topic: ai-engineering
tags: [browser-agents, training-data, ai-interview, agent-design]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-78"
gmail_thread: "1a2b71cc65010a80"
---

## Summary

An interview-style question on logging human demonstrations to train a browser agent: why "storage is cheap, capture everything and decide later" is the wrong answer. The post shows the storage maths, three ways full capture still fails, and a recipe for designing demo logs backwards from what the agent sees at inference.

## Key takeaways

- Choose the log format by what the agent will observe at inference, not by fidelity, and spend extra effort on what can't be rebuilt later, starting with action grounding.
- "Cheap" storage isn't: 10,000 demos × 20 steps × 5 GB per full VM snapshot is about 1 PB.
- Action grounding: a raw click at (412, 380) is meaningless later; record the exact element clicked at that moment (element id, bounding box, timestamp).
- Observation mismatch: if the human reacted to a visual cue but the agent only reads the accessibility tree, you train it to act on information it can't see, which teaches guessing.
- High fidelity isn't replayable: a VM snapshot freezes the browser but not the website's server, so a month later sessions have expired and prices or items have changed.
- Recipe: fix the production observation and action space, log exactly that just before each action, add cheap grounding, keep one screenshot per step as insurance, keep full snapshots only for a small debug sample, and mask passwords and personal data at capture time.

## Links

- [AI Agent Engineering Interview #78](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-78) — The post itself; it has no outbound content links. (not read: from issue text)

## Worth learning next

- Accessibility-tree versus screenshot observation spaces for browser agents (for example with Playwright) and how each affects reliability.
- PII masking at ingestion time in data pipelines, the same discipline as redacting logs in a Node.js backend.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-78
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2b71cc65010a80)
