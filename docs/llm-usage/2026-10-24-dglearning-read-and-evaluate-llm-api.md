---
title: "How to Read and Evaluate an LLM API (OpenAI, Anthropic, Gemini)"
source: "Cracking the Tech Interview"
date: 2026-10-24
topic: llm-usage
tags: [llm-apis, rate-limits, llm-cost, prompt-caching, structured-output]
link: "https://dglearning.substack.com/p/how-to-read-and-evaluate-an-llm-api"
---

## Summary

A beginner-friendly guide to reading LLM API documentation as a product, not only as a reference, before choosing a provider. It explains the parameters that matter (temperature, top-p, context window versus max output tokens, message roles) and what to check on rate limits, pricing, latency and function calling. It compares the general positioning of the OpenAI, Anthropic and Gemini APIs and lists documentation red flags. It ends with a checklist covering capability, cost, reliability, developer experience and future-proofing. Some model and context-window details are dated, so verify current figures.

## Key takeaways

- The context window is the total budget for input plus output; max tokens caps only the output, and a capped response can be cut off mid-answer.
- Temperature and top-p shape the sampling distribution, not quality; use low temperature for extraction, structured output and code.
- Rate limits come in layers (requests, tokens per minute, sometimes per day) and vary by tier and model; handle 429s with exponential backoff or queuing.
- Compare cost per representative task, not headline per-token prices: output tokens cost more, and batch pricing and prompt caching change the real cost a lot.
- For interactive apps, time to first token matters more than total generation time; check that streaming is stable.
- Red flags: hidden pricing or deprecation dates, vague error messages and no changelog or model release history.

## Worth learning next

- Retry and backoff for 429s from LLM providers in a Node.js client, with per-tenant queuing
- Prompt caching and batch APIs to cut LLM costs for background jobs
- Abstracting multiple LLM providers behind one internal gateway
