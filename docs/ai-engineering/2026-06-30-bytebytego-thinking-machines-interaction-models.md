---
title: "Inside Thinking Machines’ Interaction Models"
source: "ByteByteGo"
date: 2026-06-30
topic: ai-engineering
tags: [voice-ai, real-time, multimodal, inference, bitter-lesson, mixture-of-experts]
link: "https://blog.bytebytego.com/p/inside-thinking-machines-interaction"
gmail_thread: "19f192f18bc3616d"
---

## Summary

Today's real-time voice assistants are a turn-based language model wrapped in a "harness" of smaller helpers: voice activity detection, speech-to-text, text-to-speech and a dialog manager. The post explains Thinking Machines' argument that this harness caps what the system can do, and walks through their alternative, an "interaction model" that handles audio, video and text streams natively. Their first model, TML-Interaction-Small, works in 200 ms micro-turns and pairs a fast interaction model with a slower background reasoning model that shares context. The lab built new benchmarks to show behaviour turn-based systems can't reach, and lists the limits that remain.

## Key takeaways

- Capabilities added through external scaffolding are capped by the scaffolding: a VAD helper that only hears acoustic pauses can't decide to interrupt when the user says something wrong, because judging correctness lives in the main model.
- Classic voice AI pipeline: VAD to detect end of speech, STT, LLM text response, TTS, and a dialog manager to keep latency acceptable; every hop is a hand-built heuristic that the "bitter lesson" predicts scale will replace.
- Micro-turns: every 200 ms the model ingests whatever arrived on all input streams and decides what to emit, so it can speak while listening (live translation), watch while speaking (commentary) or interject on a visual event (counting push-ups).
- Fast path plus slow path: the interaction model hands the whole conversation (not a standalone query) to an asynchronous background model for tool use and deep reasoning, then weaves streamed results back in when the moment fits.
- TML-Interaction-Small is a 276B-parameter mixture-of-experts model with 12B active parameters; audio and video use small encoders trained from scratch instead of routing through models like Whisper.
- Serving needed inference work: a streaming-session feature contributed to SGLang to process 200 ms chunks efficiently.
- Open problems: context grows quickly over long audio/video sessions, the experience needs a reliable low-latency connection, and model size is capped by latency targets.
- New benchmarks (TimeSpeak, CueSpeak, RepCount-A, ProactiveVideoQA) test timing-dependent behaviour that standard voice benchmarks miss; existing models mostly stay silent or answer wrongly on them.

## Links

- [Interaction Models: A Scalable Approach to Human-AI Collaboration](https://thinkingmachines.ai/blog/interaction-models/) — Thinking Machines' research post introducing interaction models, micro-turns, the two-model design and their benchmarks. (not read: fetch limit)

## Packages and tools

- [SGLang](https://github.com/sgl-project/sglang) — LLM serving framework; gained a streaming-session feature for 200 ms chunked input. · area: ai-llm
- [Whisper](https://github.com/openai/whisper) — Speech-to-text model that interaction models deliberately avoid as a separate encoder. · area: ai-llm

## Worth learning next

- How production voice agents do turn detection and barge-in today (VAD, endpointing) and where the latency budget goes.
- The fast-path/slow-path pattern for LLM apps: a quick responder model delegating to an async reasoning or tool-use worker (maps well to a Node.js service plus a Kafka-backed job queue).
- Mixture-of-experts serving: why total vs active parameters matter for latency and memory.

## Source

- Issue on the web: https://blog.bytebytego.com/p/inside-thinking-machines-interaction
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f192f18bc3616d)
