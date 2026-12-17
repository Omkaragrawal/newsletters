---
title: "The Sequence Learning Loop - Issue #989: Last Week in AI: Cells, Clinics, and Chips"
source: "TheSequence"
date: 2026-12-09
topic: ai-engineering
tags: [ai-news, tool-calling, inference, open-models]
link: "https://thesequence.substack.com/p/the-sequence-learning-loop-issue-c42"
gmail_thread: "1a25ab1b08c88a24"
---

## Summary

A follow-up analysis of three releases from the previous week: Google DeepMind's CellGemma (predicting how cells respond to drugs and genetic edits), MedGemma 2 (medical reasoning with native tool calling over records, calculators and guidelines) and Amazon's Ergo (an open-weights coding model paired with new Trainium3SR inference hardware). The shared argument is that the same transformer machinery becomes useful only when the surrounding system fits the job. Only the introduction is free; the per-model analysis is for paid subscribers.

## Key takeaways

- The engineering around the model decides its usefulness: the right representation and prediction target (CellGemma), live evidence through tool calls (MedGemma 2), and serving hardware that makes agent loops cheap and fast (Ergo).
- For agents, cost and latency per loop step are a hardware and serving problem as much as a model problem, which is why Amazon co-designs Ergo with Trainium3SR (up to about 2,200 tokens/s in a limited preview, per the earlier radar issue).
- Grounding reasoning in records and guidelines via tool calls, with citations, is the pattern for regulated domains; hospitals still own validation and responsibility.

## Links

- [Last Week in AI: Cells, Clinics, and Chips](https://thesequence.substack.com/p/the-sequence-learning-loop-issue-c42) — The post itself; the introduction frames the three releases as system design problems, and the analysis of each is behind the paywall. (partly read: paywall)

## Packages and tools

- [CellGemma](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/) — Open model predicting cell responses to drugs, cytokines and CRISPR edits · area: ai-llm
- [MedGemma 2](https://blog.google/innovation-and-ai/technology/health/medgemma-2/) — Open health model with native tool calling and cited answers over FHIR records · area: ai-llm
- [Amazon Ergo](https://www.aboutamazon.com/amazon-ergo) — Amazon's open-weights coding and agent model served on Trainium3 in Bedrock · area: ai-llm

## Worth learning next

- Measuring cost and latency per agent step (tokens per step, time per tool call) to decide when faster serving matters more than a smarter model.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-learning-loop-issue-c42
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a25ab1b08c88a24)
