---
title: "AI Agent Engineering Interview #41 - The Context-Blind Agent Trap"
source: "AI Interview Prep"
date: 2026-11-12
topic: ai-engineering
tags: [ai-agents, sycophancy, evals, agent-design, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-41"
gmail_thread: "1a1cf0c21ce72830"
---

## Summary

An interview scenario about a paper-review agent whose critiques are accurate but useless to users. The diagnosis is that the agent ignores the user's decision context (such as time to deadline), so the fix is architectural rather than a tone tweak, while guarding against the sycophancy that context-conditioning can introduce.

## Key takeaways

- Accuracy is not the product; actionability is. The same valid critique is gold three weeks out and harmful two hours before a deadline.
- Make user context (deadline, stage, resources) a first-class input; ask for it or pull it from metadata rather than guessing.
- Pair every diagnosis with a concrete prescription, and triage by severity x fixability within the remaining time.
- Split the agent into a context-blind diagnosis layer (severity never changes) and a context-aware prescription layer (what to do and in what order).
- Verify with counterfactual consistency tests: run the same input with different contexts; severity labels must match while recommendations differ. If severity moves, you built a sycophant.
- Encouragement should be specific and earned, never generic.

## Links

- [AI Agent Engineering Interview #41 - The Context-Blind Agent Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-41) — The post itself, read from the email. Using a paper-review agent whose correct critiques frustrate students, it argues that the missing input is the user's decision context (time to deadline, stage, resources) and proposes a context-blind diagnosis layer plus a context-aware prescription layer, checked with counterfactual deadline tests so severity never shifts. It has no outbound links.

## Worth learning next

- Designing structured agent outputs (diagnosis vs action) with JSON schemas in a Node.js service.
- Counterfactual and metamorphic tests for LLM features.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-41
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1cf0c21ce72830)
