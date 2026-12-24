---
title: "EP205: CPU vs GPU vs TPU"
source: "ByteByteGo"
date: 2026-03-07
topic: backend-apis
tags: [gpu, tpu, oauth, distributed-tracing, api-gateway, hardware]
link: "https://blog.bytebytego.com/p/ep205-cpu-vs-gpu-vs-tpu"
gmail_thread: "19cc92750de0662e"
---

## Summary

A weekly ByteByteGo refresher with five short explainers: how CPUs, GPUs and TPUs differ by design, the OAuth 2 authorization code flow with PKCE and the client credentials flow, a high-level distributed tracing pipeline built on the OpenTelemetry Collector, what is inside a GPU (streaming multiprocessors, warps, caches, memory controllers), and four practical uses of an API gateway.

## Key takeaways

- CPUs are built for low latency and branchy control flow (OS, databases, most apps); GPUs run the same instruction over huge data across thousands of cores (SIMT); TPUs are built around systolic arrays for matrix multiply with compiler-controlled dataflow, fast only when the workload fits.
- GPUs hide high global-memory latency with massive parallelism: a warp scheduler switches to other thread groups while some wait on memory; L1 is per streaming multiprocessor, L2 is shared before going to global memory.
- OAuth 2 for user login is the authorization code flow plus PKCE: the client sends a code_challenge up front and the code_verifier when exchanging the code, so an intercepted code can't be reused. Service-to-service calls use the client credentials flow with no user involved.
- Distributed tracing: services emit traces, logs and metrics to an OpenTelemetry Collector, which splits them into streams, processes them, stores them and feeds dashboards.
- An API gateway earns its place by rate limiting per user, IP or tier (429 before traffic reaches backends), centralising token validation and access checks, aggregating several service calls into one response (one `GET /dashboard` fanning out to user, order and payment services), and serving different versions and payload shapes to web and mobile.

## Packages and tools

- [OpenTelemetry Collector](https://opentelemetry.io/docs/collector/) — Vendor-neutral agent that receives, processes and exports traces, logs and metrics. · area: observability
- [CUDA](https://developer.nvidia.com/cuda-toolkit) — NVIDIA's GPU programming platform; CUDA cores execute warp instructions inside each streaming multiprocessor. · area: ai-llm

## Worth learning next

- Add PKCE and client-credentials flows correctly in a Node.js service (for example with an OAuth library) and test token validation at the gateway.
- Instrument a Node.js API with OpenTelemetry and trace a request across a queue hop.
- Request aggregation (backend-for-frontend) vs. GraphQL for dashboard-style endpoints.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep205-cpu-vs-gpu-vs-tpu
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cc92750de0662e)
