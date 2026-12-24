---
title: "Clouded Judgement 1.23.26 - The Year of Multi-Modal"
source: "Clouded Judgement (Jamin Ball)"
date: 2026-01-23
topic: business-strategy
tags: [multimodal, voice-ai, inference-economics, saas, ai-industry]
link: "https://cloudedjudgement.substack.com/p/clouded-judgement-12326-the-year"
gmail_thread: "19beb31b5709fc66"
---

## Summary

Jamin Ball argues that 2026 will be the year AI moves beyond text boxes to multi-modal input and output. Three trends are converging: multi-modal models are good enough (a burst of production-grade text-to-speech releases in one week), inference is getting cheaper and faster, and cameras, microphones, wearables, sensors and robots now produce streams that models can understand in real time. The rest of the issue is his weekly table of public SaaS valuation multiples and operating metrics.

## Key takeaways

- Text was the on-ramp because it was easy to collect, tokenise and serve with loose latency needs; it was never the end state, since work and the physical world are not text.
- What made multi-modal impractical was cost, latency and brittleness, not capability. Batching, speculative decoding, better GPU use and small specialised models per modality (vision, audio, sensors) are fixing that, so always-on perception becomes affordable.
- Distribution will shift to agents, devices, vehicles and embedded systems rather than chat UIs; text-only AI may soon feel as limited as desktop-only software did once mobile arrived.
- The real change is not "LLM plus voice" but systems that sense the world continuously and in context.
- SaaS valuation snapshot: overall median EV/NTM revenue 4.5x, top 5 median 19.9x; high growth (>22%) 13.0x, mid 7.7x, low 3.3x; 10-year yield 4.2%.
- Median operating metrics: 12% NTM growth, 76% gross margin, 20% FCF margin, 108% net retention, 36-month CAC payback, S&M 37% of revenue. GM-adjusted payback = previous quarter S&M / (net new ARR x gross margin) x 12.

## Packages and tools

- [PersonaPlex](https://github.com/NVIDIA/PersonaPlex) — NVIDIA's expressive, controllable conversational voice model for characters and agents. · area: ai-llm
- [Inworld TTS](https://inworld.ai/blog/introducing-inworld-tts-1-5) — Text-to-speech tuned for low-latency interactive dialogue; TTS-1.5 released this week. · area: ai-llm
- [Chroma 1.0](https://huggingface.co/FlashLabs/Chroma-4B) — FlashLabs' open, real-time end-to-end spoken dialogue model with voice cloning. · area: ai-llm
- [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) — Alibaba's open-source text-to-speech family with voice design and cloning. · area: ai-llm

## Worth exploring next

- Inference cost levers (batching, speculative decoding, small specialised models) and how they change what is affordable to run always-on.
- Real-time voice pipelines for agents: streaming speech-to-text, LLM and TTS with tight latency budgets, and the backend design that needs (WebSockets, WebRTC, backpressure).
- SaaS metrics used to value software businesses: EV/NTM revenue, Rule of 40, net retention, CAC payback.

## Source

- Issue on the web: https://cloudedjudgement.substack.com/p/clouded-judgement-12326-the-year
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19beb31b5709fc66)
