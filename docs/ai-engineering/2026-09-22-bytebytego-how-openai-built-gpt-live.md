---
title: "How OpenAI Built GPT-Live"
source: "ByteByteGo"
date: 2026-09-22
topic: ai-engineering
tags: [voice-agents, webrtc, realtime-systems, tail-latency, inference]
link: "https://blog.bytebytego.com/p/how-openai-built-gpt-live"
gmail_thread: "1a0c9c3c8b21f789"
---

## Summary

Based on interviews with OpenAI's GPT Voice engineers Zahan Malkani and Justin Uberti (creator of WebRTC), the article explains GPT-Live-1, OpenAI's full-duplex voice model family launched in July 2026. It walks through three generations of voice systems (cascaded ASR-LLM-TTS, turn-based speech-to-speech, full-duplex), the core idea of separating talking from thinking, the live and async serving paths, how evaluation changes without turns, and lessons for realtime systems. Sponsor slots are left out.

## Key takeaways

- Cascaded pipelines lose tone and emotion and add up three latencies; turn-based speech models still depend on a turn detector that either cuts users off or adds awkward delay, and lag behind new frontier models.
- Full-duplex models listen and speak continuously on a fixed clock (about one frame per 80 ms in the open Moshi model), emitting silence tokens instead of using a turn detector, but they are costly to serve and must stay small.
- Separate talking from thinking: a small fast voice model keeps the conversation going while delegating reasoning and tool calls (for example a web search) to a frontier model, which also makes swapping in new frontier models easier.
- Split traffic into a live path that only moves audio and an async path for delegations and tools, so a slow tool call never stalls audio frames.
- Live-path tricks: WARP collapses WebRTC's six setup steps into one round trip, sessions stay pinned to the GPU instance holding their context so each new frame is the only new work, and managed handoff preloads a replacement instance (also used for context compaction) before switching.
- Cut delegation latency by pre-filling the frontier model with the conversation as soon as a session starts, so prefill is done before the first delegation.
- For always-on streams p95 events happen several times a minute; engineer around p999 and fast recovery, plan capacity in concurrent sessions rather than requests, and use silent launches on real traffic (one found a CPU-side service ran out before the GPUs did).

## Links

- [How OpenAI Built GPT-Live](https://blog.bytebytego.com/p/how-openai-built-gpt-live) — The article itself, with diagrams of the three voice architectures and the two serving paths (not read: from issue text).

## Packages and tools

- [WebRTC](https://webrtc.org/) — Realtime media protocol GPT-Live uses for audio transport · area: http-networking
- [Moshi](https://github.com/kyutai-labs/moshi) — Open full-duplex speech model used as the reference architecture · area: ai-llm

## Worth learning next

- Design a two-path (realtime vs async) architecture for any latency-critical Node.js service that also calls slow tools.
- Measure p99.9 and per-session worst-case latency instead of averages for a streaming API.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-openai-built-gpt-live
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0c9c3c8b21f789)
