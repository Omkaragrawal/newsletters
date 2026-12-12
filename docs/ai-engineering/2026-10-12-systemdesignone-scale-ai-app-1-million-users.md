---
title: "How to Scale an \"AI App\" to 1 Million Users in Production"
source: "System Design One"
date: 2026-10-12
topic: ai-engineering
tags: [llm-cost, model-routing, semantic-caching, prompt-caching, capacity-planning]
link: "https://newsletter.systemdesign.one/p/llm-inference-cost-optimization"
gmail_thread: "1a12fe55e290424d"
---

## Summary

Part 7 of a Generative AI series (guest author Louis-François Bouchard) on taking a chat assistant from prototype to a million daily users. The emailed part covers cost engineering: why API-based AI costs scale linearly with usage, a worked cost model, and the three main levers (model routing, semantic caching, prompt optimization). Later parts on self-hosting, inference optimization and production infrastructure are for paid members only.

## Key takeaways

- Worked example: 8 requests per conversation, 1,424 input + 300 output tokens each; at $2.50/$15 per million tokens, 100K conversations/day costs about $193K/month ($0.064 per conversation).
- Routing 70% of requests to a mini model (~$0.75/$4.50) cuts that by ~49%; adding a 30% semantic-cache hit rate and prompt tweaks can reach ~$48K (about 75% savings). Validate the router against an eval set so savings don't hide quality loss.
- Track cost per successful task, not just total spend; 10% failures turns $0.064 into ~$0.071 per useful conversation. Also count retries, agent loops, embeddings, reranking and observability.
- A 200-token system-prompt addition across 1M daily requests adds ~6B input tokens (~$15K) a month; put static instructions first to hit provider prefix caching (OpenAI needs >= 1,024-token prefixes), so shortening below that can raise cost.
- Semantic caching risks false hits and cross-tenant leakage: scope cache keys by tenant and auth, include prompt/model/index versions, set TTLs, and never replay cached responses for requests that perform actions.
- Reasoning tokens are billed as output; set reasoning effort explicitly so a model upgrade doesn't silently raise the bill. Use Batch APIs (e.g. 50% off, 24h window) for non-interactive work.

## Links

- [How to Scale an "AI App" to 1 Million Users in Production](https://newsletter.systemdesign.one/p/llm-inference-cost-optimization) — The article itself, which cites no outside sources: it sizes a chat assistant at 100K conversations a day, builds a token cost model, and shows how model routing, semantic caching and prompt optimization bring the monthly bill down. Its other links point to an earlier part of the series, the guest author's own pages, an affiliate book link and a sponsor.

## Packages and tools

- [GPTCache](https://github.com/zilliztech/GPTCache) — Open-source semantic cache for LLM responses, named as one way to serve repeated or similar queries without a model call. · area: ai-llm
- [OpenAI Batch API](https://platform.openai.com/docs/guides/batch) — Asynchronous batch endpoint billed at about half price with a 24-hour completion window, suggested for non-interactive work. · area: ai-llm
- [OpenAI prompt caching](https://platform.openai.com/docs/guides/prompt-caching) — Automatic discount on repeated prompt prefixes of 1,024 tokens or more, which is why static instructions should go first. · area: ai-llm
- [Anthropic prompt caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching) — Explicit prompt-prefix caching with its own write and read pricing, cited next to OpenAI's automatic caching. · area: ai-llm

## Worth learning next

- Building an LLM gateway in Node.js that logs tokens, cost and latency per request and routes between models.
- Semantic cache design with tenant isolation (Redis vector search or pgvector).
- Break-even analysis of API vs self-hosted inference (GPU utilization, batching, vLLM).

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/llm-inference-cost-optimization
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a12fe55e290424d)
