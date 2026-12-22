---
title: "How Netflix Taught an LLM to Recommend Movies So That You Keep Watching"
source: "ByteByteGo"
date: 2026-10-07
topic: ai-engineering
tags: [recommendation-systems, context-engineering, llm-inference, case-study]
link: "https://blog.bytebytego.com/p/how-uber-built-a-genie-to-answer"
gmail_thread: "1a11701c13380e73"
---

## Summary

A case study of GenRec, Netflix's LLM-native recommender. Instead of thousands of hand-built features, user history and context are "verbalised" into text, an open-source LLM is adapted to Netflix data, then post-trained to rank the catalog with a scoring head over item embeddings. It covers training data built from engagement events, context engineering to cut tokens, reward-weighted training, prefill-only serving on vLLM, and offline/online evaluation. (The email's web link carries an unrelated slug; it is kept as given.)

## Key takeaways

- An off-the-shelf LLM is a poor recommender: it favours globally popular titles, invents items not in the catalog and doesn't personalise; GenRec fixes this with a ranking head that can only score catalog items.
- Two training phases: a slowly updated Netflix-aware foundation model, then frequent post-training for ranking as titles and tastes change.
- Training examples are conversations: user message = history, context and task; assistant message = what the member actually did next.
- Context engineering: drop weak signals (short plays, hovers), compress repeated behaviour into one event, add rich metadata only for cold-start items; this cut tokens to about a third and serving cost by a similar amount.
- Prefill-only inference: one forward pass, take a pooled hidden state, score it against item embeddings (dot product or small network) and softmax; no token-by-token decoding.
- Serving uses vLLM, distilled models and prompts built to maximise shared prefixes for prefix caching.
- A 4-week A/B test on ~10% of traffic gave +0.115% short-term homepage engagement and +0.006% on a long-term core metric, both statistically significant; offline metric was MRR.

## Links

- GenRec: Towards LLM-Native Recommendation at Netflix — Netflix's own write-up the article is based on, cited by title only (no clean URL in the email). (not read: from issue text)
- Effective context engineering for AI agents — second reference, cited by title only (no clean URL in email). (not read: from issue text)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — Serving engine Netflix uses for GenRec's prefill-only inference with prefix caching. · area: ai-llm

## Worth learning next

- Prefix caching and prompt layout for cheap repeated LLM calls in a backend.
- Mean Reciprocal Rank and other offline ranking metrics.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-uber-built-a-genie-to-answer
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a11701c13380e73)
