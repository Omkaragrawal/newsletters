---
title: "AI Agent Engineering Interview #36 - The Greenfield Brief Trap"
source: "AI Interview Prep"
date: 2026-11-08
topic: ai-engineering
tags: [agent-evals, human-in-the-loop, interview-prep, agents]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-36"
gmail_thread: "1a1ba2a7675bce3c"
---

## Summary

An interview question: an agent succeeded at replicating a published study using a long, advisor-style prompt, and the PM now wants it to run greenfield studies from a one-paragraph brief. The answer explains why the first success predicts little about the second: replication tests execution against a spec with an answer key, while greenfield work tests judgment with no oracle. It ends with what to actually ship: keep the agent on execution, add an expert design checkpoint, and build a separate eval set.

## Key takeaways

- In replication, the hard decisions (question, variables, model, robustness checks) were already made; the agent only executed.
- A long expert prompt is compressed tacit judgment, not "extra context"; replacing it with a short brief asks the agent to generate that judgment itself.
- Oracle availability: replication can check itself against published numbers; greenfield has no cheap way to tell right from wrong, so errors look plausible rather than loud.
- Task underspecification: when a brief leaves the high-leverage choices open, the agent fills them with generic defaults.
- Evidence cited: accepted AI-authored papers still had more human input on ideation and design; LLM ideas rated more novel on paper lost that edge once executed.
- Ship pattern: agent proposes question, hypotheses, method and failure criteria; a domain expert approves before compute is spent; version the advisor prompt as a product artifact.

## Links

- [AI Agent Engineering Interview #36 - The Greenfield Brief Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-36) — The post itself, read in full from the email (the web copy sits behind a free-post gate). It argues that an agent replicating a published study only executed choices the paper had already made, with numbers to check against, so the win says little about designing new studies from a short brief. It recommends keeping the agent on execution, adding an expert approval step on the study design, and building a separate greenfield eval set. The Agents4Science venue and the research-ideas study it cites are not linked.

## Worth learning next

- Designing human approval checkpoints in agent workflows (LangGraph interrupts or a queue-based approval step).
- Building task-specific eval sets instead of reusing benchmarks from a different task type.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-36
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1ba2a7675bce3c)
