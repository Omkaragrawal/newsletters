---
title: "Web AI Monthly #30: 2.5B downloads, WebMCP, share GPUs for LLM inference, vector search in browser for RAG, Gemma 3 270M in LiteRT.js"
source: "Web AI Monthly (Jason Mayes)"
date: 2026-02-04
topic: ai-engineering
tags: [browser-ai, webgpu, mcp, vector-search, rag, on-device-ai]
link: "https://www.linkedin.com/pulse/web-ai-monthly-30-25b-downloads-webmcp-share-gpus-llm-jason-mayes-dvnie"
gmail_thread: "19c2951bac763841"
---

## Summary

Jason Mayes' monthly round-up of client-side ("Web AI") machine learning. Downloads of the main browser ML libraries and Google's hosted models passed about 2.5 billion a year, roughly double the 2024 figure. The issue introduces WebMCP, a W3C-incubated proposal that lets a web page expose its own features as agent tools from JavaScript; AI Grid, a site that runs an LLM in your browser with WebLLM and lets other devices call it through an OpenAI-style API; Mayes' own browser-only vector database for RAG; and Gemma 3 270M, a tiny model meant to be fine-tuned and run on device.

## Key takeaways

- A browser-only RAG stack is practical: Transformers.js tokenises, LiteRT.js runs EmbeddingGemma on WebGPU (768-dim vectors), TensorFlow.js computes cosine similarity on the GPU, and IndexedDB stores the vectors.
- Search over 100K vectors took about 170 ms on an old GTX 1070, and most of that was embedding the query, so 1K and 100K vectors cost about the same; an integrated Intel GPU took about 700 ms.
- The hidden cost is warm-up: moving 100K 768-dim vectors from IndexedDB to the GPU took about 8 seconds, and bulk embedding of documents is the real bottleneck.
- WebMCP differs from server MCP: the website itself defines tools in JavaScript, so an in-browser agent reuses the page's auth, state and code with a human in the loop, instead of a separate backend server.
- AI Grid turns a browser tab into an inference node: pick a WebLLM model, run it on your GPU, and expose it to other devices through an OpenAI-compatible endpoint, keeping data on your hardware.
- Gemma 3 270M has 170M embedding parameters (256k-token vocabulary) and 100M transformer parameters; INT4 quantisation-aware checkpoints used 0.75% of a Pixel 9 Pro battery for 25 conversations, and a fine-tuned model fits in under 300 MB.

## Links

- [Web AI Monthly #30 on LinkedIn](https://www.linkedin.com/pulse/web-ai-monthly-30-25b-downloads-webmcp-share-gpus-llm-jason-mayes-dvnie) — The full issue on LinkedIn. (not read: failed)
- [WebMCP proposal on GitHub](https://github.com/webmachinelearning/webmcp) — The Web Machine Learning community group's repo for the proposal that lets sites register tools for agents through a JavaScript API; per the issue, polyfills already exist and the W3C group wants feedback. (not read: fetch limit)
- WebMCP demo video by Alex Nahas — A short video showing a site exposing its features to an agent through WebMCP; only a LinkedIn short link was given. (not read: failed)
- Microsoft's Web Model Context API proposal — Microsoft's earlier proposal for a JavaScript interface that defines site capabilities as reusable agent tools, which fed into WebMCP; only a LinkedIn short link was given. (not read: failed)
- Web ML working group meeting notes — Notes from the W3C group discussing WebMCP; only a LinkedIn short link was given. (not read: failed)
- AI Grid by Ryan S — A site that runs WebLLM models in the browser and lets others connect to your node through an OpenAI-style API; only a LinkedIn short link was given. (not read: failed)
- [Own your AI: fine-tune Gemma 3 270M for on-device](https://developers.googleblog.com/own-your-ai-fine-tune-gemma-3-270m-for-on-device/) — Google's walkthrough of fine-tuning Gemma 3 270M on a custom dataset (an emoji translator), quantising and converting it to under 300 MB, and running it in a web app with MediaPipe or Transformers.js. (not read: fetch limit)

## Packages and tools

- [@tensorflow/tfjs](https://www.npmjs.com/package/@tensorflow/tfjs) — TensorFlow.js, ML in JavaScript with a WebGPU backend; used here for tensor pre/post-processing and parallel cosine similarity. · area: ai-llm
- [@huggingface/transformers](https://www.npmjs.com/package/@huggingface/transformers) — Transformers.js, runs Hugging Face models and tokenisers in the browser or Node. · area: ai-llm
- [@mediapipe/tasks-genai](https://www.npmjs.com/package/@mediapipe/tasks-genai) — MediaPipe Web LLM inference, used to run Gemma 3n and fine-tuned Gemma models in the browser. · area: ai-llm
- [onnxruntime-web](https://www.npmjs.com/package/onnxruntime-web) — Microsoft's ONNX Runtime for the web, one of the libraries counted in the 2.5B downloads. · area: ai-llm
- [LiteRT.js](https://github.com/google-ai-edge/LiteRT) — Google's LiteRT (formerly TensorFlow Lite) runtime for the web, used to run EmbeddingGemma on WebGPU. · area: ai-llm
- [@mlc-ai/web-llm](https://www.npmjs.com/package/@mlc-ai/web-llm) — WebLLM, in-browser LLM inference on WebGPU; the engine behind AI Grid. · area: ai-llm
- [EmbeddingGemma](https://huggingface.co/google/embeddinggemma-300m) — Google's open embedding model producing 768-dim vectors. · area: ai-llm
- [Gemma 3 270M](https://huggingface.co/google/gemma-3-270m) — Compact open model for task-specific fine-tuning, with INT4 QAT checkpoints. · area: ai-llm

## Worth learning next

- MCP versus WebMCP: where tool definitions should live (backend server or the page) and what that means for auth and state.
- WebGPU basics and IndexedDB limits, to judge when retrieval can move to the client for privacy or cost.

## Source

- Issue on the web: https://www.linkedin.com/pulse/web-ai-monthly-30-25b-downloads-webmcp-share-gpus-llm-jason-mayes-dvnie
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c2951bac763841)
