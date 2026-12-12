---
title: "What Is Mixture of Experts?"
source: "LLMs Research"
date: 2026-12-02
topic: ml-fundamentals
tags: [mixture-of-experts, llm, inference, model-architecture]
link: "https://llmsresearch.substack.com/p/what-is-mixture-of-experts"
gmail_thread: "1a236cedace147b6"
---

## Summary

A plain-language explainer of mixture-of-experts (MoE) models: the feed-forward block is split into many experts and a router picks a few per token per layer, so per-token cost follows "active" parameters while capacity follows "total" parameters. It debunks the idea of topic experts, explains the memory and load-balancing catches, and shows how to read model names that encode total and active sizes.

## Key takeaways

- Kimi K2: about 1T total parameters, 384 experts per MoE layer, 8 routed plus 1 shared per token, about 32B active. Speed and cost per token follow active parameters.
- Routing happens for every token in every layer independently, not once per prompt.
- Mixtral's analysis found experts do not specialise by topic; routing patterns follow syntax (e.g. Python `self`, indentation).
- MoE decouples knowledge capacity (total params) from per-token compute (active params), which also cuts training cost (DeepSeek-V3: 671B total, 37B active).
- Catch 1: all experts must sit in GPU memory, so a 1T model needs roughly 1 TB of weights at 8-bit even if only 32B are active.
- Catch 2: routers collapse onto favourite experts; fixes include auxiliary load-balancing losses or DeepSeek's per-expert bias nudging. Overflowing tokens may skip a layer's experts.
- Name decoding: Qwen3-235B-A22B means 235B total, 22B active; Mixtral 8x7B is about 47B total, 13B active.

## Links

- [What Is Mixture of Experts?](https://llmsresearch.substack.com/p/what-is-mixture-of-experts) — The article itself, which links to no outside sources apart from a sponsor slot: a plain-language walk through routers, experts, total versus active parameters, the memory and load-balancing catches, and how to read MoE model names.

## Worth learning next

- How MoE affects self-hosting choices (GPU memory sizing, expert parallelism in vLLM).
- Comparing cost/latency of MoE vs dense models behind your LLM API calls.

## Source

- Issue on the web: https://llmsresearch.substack.com/p/what-is-mixture-of-experts
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a236cedace147b6)
