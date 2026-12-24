---
title: "How to Fight Clickbait: Meta, LinkedIn & YouTube Case Studies"
source: "ByteByteGo"
date: 2026-08-10
topic: system-design
tags: [recommendation-systems, embeddings, ranking, cold-start, case-study]
link: "https://blog.bytebytego.com/p/how-to-fight-clickbait-meta-linkedin"
gmail_thread: "19fec51c5239817a"
---

## Summary

Feeds that retrieve candidates by engagement reward engagement bait, because the system optimizes the measurable proxy rather than relevance, and post-ranking demotions only treat the symptom. The issue compares how LinkedIn, Meta (Instagram) and YouTube rebuilt the retrieval stage around the meaning of content: LinkedIn merged five retrieval systems into one LLM dual encoder, Meta kept a funnel of over a thousand specialised models with a multi-objective value model, and YouTube's PLUM generates the next video's semantic ID with an adapted language model. It closes with cold start and the trade-offs of each design.

## Key takeaways

- Feeds are two steps: cheap retrieval cuts hundreds of millions of candidates to about a thousand, then expensive ranking orders them; changing what retrieval measures (meaning instead of interaction counts) removes bait's leverage at the source.
- Two-tower (dual-encoder) retrieval embeds users and items separately, precomputes item embeddings into an index, and does nearest-neighbour search at request time; the same pattern powers search, RAG and product recommendations.
- LinkedIn's single fine-tuned LLaMA-3 dual encoder serves the feed at under 50 ms; feeding raw popularity counts into the text prompt barely correlated with relevance, while converting them to percentile buckets improved retrieval accuracy by about 15%. Data representation, not the model, is where the effort goes.
- Meta's Instagram funnel goes retrieval, lightweight two-tower early ranking, heavy late ranking, then diversity and integrity passes; the late model predicts many actions and a value model adds positive ones (saves) and subtracts negative ones ("See fewer posts like this").
- YouTube's PLUM gives each video a content-derived semantic ID, adds those IDs to a Gemini-family model's vocabulary, and beam-decodes the next IDs; invalid IDs stay under 5%, long-tail coverage rose and Shorts panel CTR went up 4.96%.
- Pretrained language models help cold start most: they can infer interests from a profile alone, which is where LinkedIn's gains concentrated, but they can also stereotype sparse profiles.
- Trade-offs: one model is simpler but harder to roll back per case than five separate sources; LLM embeddings cost more compute; generative retrieval removes the index but can emit IDs that map to nothing.

## Links

- [Large Scale Retrieval for the LinkedIn Feed using Causal Language Models](https://arxiv.org/abs/2510.14223) — LinkedIn's paper on replacing its feed retrieval sources with one fine-tuned causal LLM dual encoder, including the prompt library for structured features and the percentile-bucket trick. (not read: fetch limit)
- [Scaling the Instagram Explore recommendations system](https://engineering.fb.com/2023/08/09/ml-applications/scaling-instagram-explore-recommendations-system/) — Meta engineering post on Explore's multi-stage retrieval and ranking funnel. (not read: fetch limit)
- [Journey to 1000 models: Scaling Instagram's recommendation system](https://engineering.fb.com/2025/05/21/production-engineering/journey-to-1000-models-scaling-instagrams-recommendation-system/) — How Instagram manages more than a thousand recommendation models in production. (not read: fetch limit)
- [Powered by AI: Instagram's Explore recommender system](https://ai.meta.com/blog/powered-by-ai-instagrams-explore-recommender-system/) — Meta AI post on Explore's candidate generation and the value model that combines predicted positive and negative actions. (not read: fetch limit)
- [PLUM: Adapting Pre-trained Language Models for Industrial-scale Generative Recommendations](https://arxiv.org/abs/2510.07784) — YouTube's paper on semantic IDs and generative retrieval with an adapted pretrained LM. (not read: fetch limit)

## Packages and tools

- [Llama 3](https://github.com/meta-llama/llama3) — Meta's open model family; LinkedIn fine-tuned it as its feed retrieval dual encoder. · area: ai-llm

## Worth learning next

- Build a small two-tower retriever with an ANN index (pgvector or FAISS) and measure recall vs latency.
- Semantic IDs (residual quantization) and generative retrieval as an alternative to embedding indexes.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-to-fight-clickbait-meta-linkedin
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fec51c5239817a)
