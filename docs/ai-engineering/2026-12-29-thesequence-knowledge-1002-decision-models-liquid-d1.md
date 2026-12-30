---
title: "The Sequence Knowledge - Issue #1002: Decision Models: Inside Liquid d1 from Cloud to Edge"
source: "TheSequence"
date: 2026-12-29
topic: ai-engineering
tags: [decision-models, edge-ai, model-routing, calibration, multimodal]
link: "https://thesequence.substack.com/p/the-sequence-knowledge-issue-1002"
gmail_thread: "1a2c179e7b0b1810"
---

## Summary

The fourth part of TheSequence's decision-models series looks at Liquid AI's d1 family, which offers one bounded decision interface (yes/no judgments, named choices and ordered scores, returned as probabilities) across small local checkpoints (d1-3B, d1-400M, d1-omni) and a larger hosted multimodal model (d1-ultra). The free preview frames it with a warehouse camera that must decide continue, divert or re-capture before a parcel leaves the belt, so model choice becomes a systems problem with a physical deadline. Paid post: only the TLDR and the opening are covered; the sections on the request-time interface, decoder versus encoder checkpoints, multimodal evidence, deployment choice and calibration testing are for paid subscribers.

## Key takeaways

- One shared decision vocabulary across edge and cloud models lets an application decide routine cases locally and escalate only uncertain ones to the hosted model, without changing how the app asks questions.
- Latency that matters is the whole observe-decide-act loop (capture, evidence resolution, decision, action), not warm inference time alone; a deadline like a parcel leaving the camera sets the budget.
- Separate what the model must learn (interpreting current evidence) from what belongs in application policy (thresholds, what to do with each answer).
- A local-plus-hosted hybrid only works if confidence is calibrated, because the escalation rule depends on trusting the local model's probabilities; test calibration and escalation rates explicitly.
- The family mixes a decoder-derived checkpoint (d1-3B) and an encoder-derived one (d1-400M), plus a multimodal local model (d1-omni), so architecture and inputs differ even though the interface is the same.

## Links

- [The Sequence Knowledge #1002: Decision Models: Inside Liquid d1 from Cloud to Edge](https://thesequence.substack.com/p/the-sequence-knowledge-issue-1002) — The issue itself; the free part covers the TLDR and the warehouse framing, the analysis is for paid subscribers (not read: paywall)
- Liquid AI d1 announcement — Liquid AI introduced the text and image d1 model on October 5, 2026, followed by local checkpoints and a hosted model (not read: from issue text; redirect-only link)
- [The Sequence Knowledge #998: Decision Models: One Input, a Hundred Decisions](../ai-engineering/2026-12-22-thesequence-knowledge-998-decision-models-gemini-decision-2.md) — The previous part of the series (Gemini Decision 2), filed earlier.
- [The Sequence Knowledge #993: Decision Models: Inside Jev](../ai-engineering/2026-12-15-thesequence-knowledge-993-decision-models-jev.md) — The second part of the series, filed earlier.
- [The Sequence Knowledge #988: the rise of decision models](../ai-engineering/2026-12-08-thesequence-knowledge-988-rise-of-decision-models.md) — The first part of the series, filed earlier.

## Packages and tools

- [Liquid AI](https://www.liquid.ai) — Maker of the d1 decision-model family: local d1-3B, d1-400M and d1-omni checkpoints and hosted multimodal d1-ultra · area: ai-llm

## Worth learning next

- Confidence-based escalation: a cheap local classifier with a calibrated threshold that falls back to a larger API model, and how to measure calibration (reliability diagrams, ECE).
- Latency budgets for an end-to-end event loop in a backend service (capture to action), not just model inference.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-knowledge-issue-1002
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2c179e7b0b1810)
