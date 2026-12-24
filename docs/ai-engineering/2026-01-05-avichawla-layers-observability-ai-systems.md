---
title: "Layers of Observability in AI Systems"
source: "Daily Dose of Data Science"
date: 2026-01-05
topic: ai-engineering
tags: [llm-observability, tracing, rag, cost-tracking, monitoring]
link: "https://blog.dailydoseofds.com/p/layers-of-observability-in-ai-systems"
gmail_thread: "19b8eb68decea631"
---

## Summary

A short visual explainer that applies distributed-tracing ideas to an LLM pipeline, using RAG as the example. One trace covers a user request from query to response, and each stage inside it is a span: query, embedding, retrieval, context assembly and generation. Each span records its own latency, tokens, cost and failures, which is what lets you tell bad retrieval apart from bad context or a hallucinating model. (Most of the email is a lifetime-membership sale, which is left out here.)

## Key takeaways

- Watching only the input and output of an LLM app makes debugging nearly impossible; trace each stage as a span so you know whether retrieval, context or generation failed.
- A trace ID is created per request and carried by every span in it: 1,000 queries mean 1,000 traces, each with several linked spans.
- The retrieval span is where most RAG problems show up: bad chunks, low relevance scores and wrong top-k values.
- The context span shows exactly what was sent to the model, so an overlong or badly assembled prompt is visible there.
- The generation span is usually the slowest and most expensive; log input and output tokens and latency there for cost attribution.
- Span-level metrics catch drift over time and let you tune each component on its own.

## Worth learning next

- Instrument a small Node.js RAG endpoint with OpenTelemetry spans per stage, and attach token counts and model name as span attributes.
- Look at the OpenTelemetry semantic conventions for generative-AI spans so your traces work with existing backends.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/layers-of-observability-in-ai-systems
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b8eb68decea631)
