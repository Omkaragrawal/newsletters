---
title: "Voice AI Architecture: Latency Challenges in Text-to-Speech (TTS) Systems"
source: "System Design Roadmap (systemdr)"
date: 2026-11-21
topic: ai-engineering
tags: [voice-ai, latency, streaming, llm-inference]
link: "https://systemdr.systemdrd.com/p/voice-ai-architecture-latency-challenges"
---

## Summary

Explains why a voice agent built on a TTS vendor advertising 75 ms still makes callers wait over a second: the user-perceived delay is the sum of endpointing, LLM first phrase, text buffering, network and playout buffering. The central design choice is the "chunker" that decides when to hand streamed LLM text to the synthesizer, and the article argues for adaptive chunking driven by playout-buffer headroom.

## Key takeaways

- A common target is about 800 ms from end of user speech to first audio, split roughly 200 ms each across transport, STT plus endpointing, LLM and TTS; it only works if TTS starts while the LLM is still streaming.
- Chunking options: full response (best prosody, worst latency), sentence boundaries, clause boundaries with a minimum word count (fast but pitch resets), or adaptive.
- Adaptive chunking: flush the first chunk as early as possible, then grow chunk size as the playout buffer fills; chunk size should be a function of buffer headroom.
- The worst failure is a buffer underrun mid-sentence, which sounds like a dropped call; it comes from LLM stalls (tool calls, noisy GPU neighbours) or a TTS real-time factor drifting toward 1.0 under load.
- Time-to-first-audio dashboards do not reveal underruns; monitor buffer levels and real-time factor too.

## Worth learning next

- Streaming LLM output through Node.js streams/WebSockets with backpressure.
- Designing latency budgets per pipeline stage for real-time AI features.
