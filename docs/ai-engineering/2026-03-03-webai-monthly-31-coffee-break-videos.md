---
title: "Web AI Monthly #31: Feel like AI is moving too fast? Check these 20 coffee break sized videos to catch up now!"
source: "Web AI Monthly (Jason Mayes)"
date: 2026-03-03
topic: ai-engineering
tags: [browser-ai, on-device-ai, webgpu, mcp, conference-talks]
link: "https://www.linkedin.com/pulse/web-ai-monthly-31-feel-like-moving-too-fast-check-20-coffee-mayes-merfc"
gmail_thread: "19cb45bc2e59b592"
---

## Summary

Google's Web AI lead Jason Mayes uses this edition to round up 20 short talks from the Web AI Summit instead of the usual news. They cover the client-side AI stack (Transformers.js, LiteRT.js, MediaPipe running Gemma in the browser, WebGPU, WebNN and Wasm), WebMCP as a way for sites to expose tools to browser agents, offline RAG with SQLite and EmbeddingGemma, Chrome's built-in AI APIs in production, and hardware vendors (Intel, Arm) speeding up in-browser inference. The email gives each talk a short description; the videos themselves are linked from the LinkedIn article.

## Key takeaways

- WebMCP is a W3C Web ML working group proposal that lets a site declare its capabilities as tools a browser agent can call, instead of the agent clicking through the UI; it should be faster and more reliable than screen-driving agents.
- Wasm, WebGPU and WebNN are the three compute layers for client-side AI: Wasm for portable CPU code, WebGPU for GPU compute, WebNN for dedicated neural hardware.
- A full RAG loop can run offline in the browser: embed documents with EmbeddingGemma, store and query vectors in SQLite, answer with Gemma 3.
- An AI feature doesn't have to be a chatbot: small models can remove friction in existing flows (classification, extraction, translation) as a low-risk first step.
- Production stories matter more than demos: the Mastodon client Elk added Chrome's Language Detector and Translator APIs, and the talk covers what broke first and how it was fixed.
- Twitch upscales video to 1080p or 1440p at 60 fps on user devices with a CNN on WebGPU, showing on-device inference is fast enough for real-time media.

## Links

- [Transformers.js on GitHub](https://github.com/huggingface/transformers.js) — Hugging Face's library for running models locally in the browser or Node, the subject of the first talk (Joshua Lochner). (not read: fetch limit)
- [MediaPipe LLM Inference for Web](https://ai.google.dev/edge/mediapipe/solutions/genai/llm_inference/web_js) — Google's guide to running Gemma 3 and Gemma 3n in the browser with a few lines of JavaScript, from the talk by Tyler Mullen. (not read: fetch limit)
- [Roboflow InferenceJS demo](https://roboflow.github.io/homepage-demo/) — Live in-browser computer vision demo from Max Schridde's talk on curating, training and deploying vision models to the web. (not read: fetch limit)
- [XR Blocks](https://xrblocks.github.io) — Google's cross-platform framework for prototyping AI plus WebXR interactions, presented by Ruofei Du. (not read: fetch limit)

## Packages and tools

- [@huggingface/transformers](https://www.npmjs.com/package/@huggingface/transformers) — Transformers.js, run Hugging Face models in the browser or Node with WebGPU and WebNN · area: ai-llm
- [LiteRT.js](https://github.com/google-ai-edge/LiteRT) — Google's web runtime for custom .tflite models on WebGPU · area: ai-llm
- [@mediapipe/tasks-genai](https://www.npmjs.com/package/@mediapipe/tasks-genai) — MediaPipe Web LLM inference, runs Gemma 3 and 3n in the browser · area: ai-llm
- [InferenceJS](https://roboflow.github.io/homepage-demo/) — Roboflow's in-browser computer vision inference · area: ai-llm
- [EmbeddingGemma](https://huggingface.co/google/embeddinggemma-300m) — Google's open embedding model, used for offline vector search with SQLite · area: ai-llm
- [Bangle.js](https://banglejs.com/) — Open-source smartwatch programmable in JavaScript, pairs with custom Web AI models on sensor data · area: frontend-ui
- [XR Blocks](https://xrblocks.github.io) — Framework for AI plus WebXR prototypes with Gemini Canvas · area: frontend-ui
- [Elk](https://elk.zone/) — Mastodon web client that integrated Chrome's built-in Language Detector and Translator APIs · area: frontend-ui

## Worth learning next

- Read the WebMCP proposal and compare it with server-side MCP: where tool definitions, auth and state should live.
- Prototype offline vector search (SQLite with a vector extension plus a small embedding model) to see what retrieval can move client-side.

## Source

- Issue on the web: https://www.linkedin.com/pulse/web-ai-monthly-31-feel-like-moving-too-fast-check-20-coffee-mayes-merfc
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cb45bc2e59b592)
