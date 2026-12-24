---
title: "Web AI Monthly #34: Realtime vision, physical robotics, agentic architectures / sandboxes, and RFP for Web AI Summit 2026!"
source: "Web AI Monthly (Jason Mayes)"
date: 2026-08-07
topic: ai-engineering
tags: [browser-ai, on-device-ai, computer-vision, agent-sandboxes, webcontainers]
link: "https://www.linkedin.com/pulse/web-ai-monthly-34-realtime-vision-physical-robotics-agentic-mayes-rmrhf"
gmail_thread: "19fda67e1a403d9a"
---

## Summary

Jason Mayes (Google's Web AI lead) features four client-side AI projects and opens the call for talks for the Web AI Summit 2026 (Google Sunnyvale, 30 October; proposals due 20 August). The projects are a browser-only visual location recogniser built on image embeddings and cosine similarity, hand-gesture control of a small robot with MediaPipe and p5.js, Rob Manson's essay on an "agentic web" where sites expose typed tools to local agents, and Mayes's own experiment letting an in-browser Gemma model write and run Node.js code inside WebContainers instead of guessing answers.

## Key takeaways

- Let a local model compute instead of guess: giving an in-browser LLM a sandboxed Node.js runtime (WebContainers on Wasm) let it write and run its own tools and return correct answers to tasks it would otherwise hallucinate.
- Browser sandboxes inherit CORS: npm installs and other third-party downloads from WebContainers need a proxy, and the demo needs localhost to control the required headers.
- Visual place recognition can run fully client side (frame to vision-encoder embedding to cosine similarity against a pre-indexed set), with no GPS, GPU or API key, but it is fragile to lighting changes and scenes that share objects.
- Classic small vision models such as MediaPipe hand tracking give low-latency physical control that a multimodal LLM would need far more VRAM and time to match.
- The agentic-web vision: web apps expose typed, structured tools (WebMCP-style) for local agents that browse alongside humans.

## Links

- [WebContainers](https://webcontainers.io/) — StackBlitz's in-browser Node.js runtime built on WebAssembly, used here as the code-execution sandbox for a local Gemma model. (not read: fetch limit)
- Web AI Summit 2026 call for talks, Alexson Chu's location-recognition post, Yosuke Toyota's StackChan robot demo on X, Rob Manson's Agentic Web essay on Medium and the CodePen test demo are linked only inside LinkedIn's tracked page, so no clean URL is kept here. (not read: fetch limit)

## Packages and tools

- [WebContainers](https://webcontainers.io/) — Runs a full Node.js environment inside a browser tab via Wasm · area: runtime
- [MediaPipe](https://github.com/google-ai-edge/mediapipe) — On-device ML pipelines; hand tracking drives the robot demo · area: ai-llm
- [p5.js](https://www.npmjs.com/package/p5) — Creative-coding library used with MediaPipe for the gesture UI · area: frontend-ui
- [Transformers.js](https://www.npmjs.com/package/@huggingface/transformers) — Runs Hugging Face models in JavaScript, named among Web AI libraries · area: ai-llm
- [WebLLM](https://www.npmjs.com/package/@mlc-ai/web-llm) — In-browser LLM inference on WebGPU, named among Web AI libraries · area: ai-llm
- [TensorFlow.js](https://www.npmjs.com/package/@tensorflow/tfjs) — ML in JavaScript, named among Web AI libraries · area: ai-llm

## Worth learning next

- Sandboxing LLM-generated JavaScript (WebContainers, isolated-vm, containers) and its security limits.
- Embedding-based similarity search basics (cosine similarity, pre-indexed vectors) applied to images.
- WebMCP and how sites could expose tools to agents.

## Source

- Issue on the web: https://www.linkedin.com/pulse/web-ai-monthly-34-realtime-vision-physical-robotics-agentic-mayes-rmrhf
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fda67e1a403d9a)
