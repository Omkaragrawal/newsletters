---
title: "The Sequence Radar - Issue #967: Last Week in AI: The Models Got Smarter. The Money Got Nervous."
source: "TheSequence"
date: 2026-11-08
topic: ai-engineering
tags: [ai-news, context-engineering, security, mixture-of-experts]
link: "https://thesequence.substack.com/p/the-sequence-radar-issue-967-last"
---

## Summary
The editorial contrasts a sharp AI-led tech selloff with a week of capable releases: a cheaper Gemini video model with conversational editing, OpenAI's GPT-6 Cyber for authorized vulnerability work under gated access, and Thinking Machines' Inkling 2 Small, a 594B-parameter mixture-of-experts model with 17B active parameters. The research section is the most useful part for engineers, covering verifiable LLM inference proofs, automated kernel exploit discovery, formal verification of agent-written code, and evidence that agents rarely need very long context windows.

## Key takeaways
- NVIDIA research found that frequent context compaction and selective file reading keep agent contexts around 7K-9K tokens while matching full-context accuracy, and serving 256K context costs several times more per token than 16K.
- Microsoft and GitHub Next's PDD Kit turns plain-language intent into formal Rust specs, using mutation checks to make sure specs are strong enough to reject planted bugs.
- Security-focused models are being released with identity checks and approved-customer access rather than open availability.
- Mixture-of-experts lets a very large model run only a fraction of its parameters per token, so "small" can mean small active compute.
- Several deals point at agent infrastructure: S3-compatible storage for agents, startups securing agent access to company systems, and coding-agent tooling acquisitions.

## Worth learning next
- Apply context compaction in your own LLM features: summarize history and fetch only needed files instead of sending full conversations.
- Learn the basics of mutation testing as a way to check whether your tests (or specs) actually catch bugs.
