---
title: "Build a real-time hotel booking voice agent"
source: "Daily Dose of Data Science"
date: 2026-09-30
topic: ai-engineering
tags: [voice-agents, livekit, latency, llm-inference, gpu-memory]
link: "https://blog.dailydoseofds.com/p/build-a-real-time-hotel-booking-voice"
gmail_thread: "1a0ef077ff85a4ff"
---

## Summary

Three parts. A sponsored item on serving several small models (embedder, reranker, extractor, generator) behind one inference server on one GPU with on-demand loading and LRU eviction, instead of one vLLM process per model. The main hands-on piece builds a hotel booking voice agent: browser audio into a LiveKit room, Speechmatics speech-to-text with partial transcripts, an LLM via OpenRouter, and Fish Audio text-to-speech, with latency events shown in a Streamlit UI. Finally, an explainer on where GPU memory goes during inference: weights, KV cache, activations/workspace and runtime overhead. Sponsored by Speechmatics.

## Key takeaways

- Keep speech-to-text, LLM and text-to-speech as swappable components behind a real-time session layer.
- Show partial vs final transcripts and measure "final transcript → agent speaking" separately; that gap (LLM plus TTS start) is the delay callers feel.
- Prompt voice agents to ask only for missing fields, repeat names, dates and references exactly, keep corrections, keep replies short, and never claim a backend change that didn't happen.
- "The model fits on the GPU" is not "the workload fits": the KV cache grows with context length and concurrent requests and can run out of memory after the model loads fine.
- Quantizing weights frees VRAM for larger KV caches and batches; it doesn't shrink those components itself.
- Inference is often memory-bandwidth bound: idle compute may be waiting on weights or KV-cache reads.

## Links

- [Build a real-time hotel booking voice agent](https://blog.dailydoseofds.com/p/build-a-real-time-hotel-booking-voice) — the post itself; links to the SIE repo, Speechmatics and LiveKit docs and the GPU article were tracking redirects that could not be resolved.

## Packages and tools

- [LiveKit Agents](https://docs.livekit.io/agents/) — Real-time audio/video rooms and agent sessions wiring STT, LLM and TTS. · area: ai-llm
- [OpenRouter](https://openrouter.ai/) — OpenAI-compatible API that routes to many LLM providers. · area: ai-llm
- [Streamlit](https://streamlit.io/) — Python UI framework used for the demo front end. · area: frontend-ui

## Worth learning next

- KV-cache sizing and paged attention.
- Turn detection and barge-in handling in voice agents.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/build-a-real-time-hotel-booking-voice
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ef077ff85a4ff)
