---
title: "Scaling Stable Diffusion: Architecture for Image Generation Systems"
source: "System Design Roadmap (systemdr)"
date: 2026-11-13
topic: ai-engineering
tags: [inference-serving, gpu, batching, queues, image-generation]
link: "https://systemdr.systemdrd.com/p/scaling-stable-diffusion-architecture"
---

## Summary

Explains how to serve diffusion image models at scale and how this differs from LLM serving. Because nothing useful can be streamed, the user waits for the whole generation, so the design revolves around step count, shape-bucketed batching and queueing. It walks through the request flow from gateway to workers to object storage and calls out two early failure patterns.

## Key takeaways

- A diffusion request is three models: text encoder (once), denoiser (20 to 50 passes, the bulk of GPU time) and VAE decoder (once). Cost is roughly linear in step count, making steps the main pricing and SLO lever.
- Batching several latents in one pass costs well under N times one, but every batch item must share tensor shape and step count, so the serving layer buckets requests by (resolution, steps).
- Flow: gateway validates, snaps to a bucket and returns 429 when total queue depth is too high; jobs queue by priority tier and bucket; workers take the fullest bucket in the highest tier, wait a short 100 to 300 ms window, run the batch, write progress to a state store and push images to object storage with polling or webhooks.
- High-resolution VAE decode can exceed the denoiser's peak memory and OOM a whole batch at the last step; tiled VAE decoding fixes it at small latency cost.
- Make the batching window adaptive so light traffic doesn't pay the wait.
- Keep the bucket menu small (e.g. three sizes, two step presets); every extra option fragments batches.

## Worth learning next

- Async job APIs in Node.js: 202 Accepted, job status polling, webhooks and priority queues (BullMQ/SQS).
- GPU inference serving basics: dynamic batching and admission control.
