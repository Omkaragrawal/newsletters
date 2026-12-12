---
title: "DoorDash Dispatch: Building a Lightning-Fast Delivery System"
source: "ByteByteGo"
date: 2026-11-23
topic: system-design
tags: [case-study, scalability, grpc, sharding, migration]
link: "https://blog.bytebytego.com/p/doordash-dispatch-building-a-lightning"
gmail_thread: "1a20941d287339bb"
---

## Summary

How DoorDash replaced a monolithic dispatch engine, whose roughly quadratic algorithms could not keep up with peak demand, with a coordinator tier and a stateless compute tier. The optimisation problem is split geographically, solved in parallel, and stitched back together by a global reconciliation layer. The rollout used shadow testing followed by switchback experiments, and the result was 10x processing scale with 99.96% of runs finishing under 20 seconds.

## Key takeaways

- Adding servers does not help when work units depend on each other (shared Dashers, batchable orders); you have to change both the architecture and how the problem is decomposed.
- Separate coordination (state, business rules, orchestration) from heavy computation so each tier scales independently.
- Localised payload sharding: the coordinator sends each worker a self-contained slice of state over gRPC per dispatch tick, which keeps workers stateless.
- Hierarchical decomposition: fast pre-clustering, then centroid-based refinement, then global reconciliation and scoring to handle cross-boundary opportunities.
- Safe replacement of a critical system: shadow mode on duplicated production traffic for behavioural regression analysis, then switchback experiments with limited exposure and fallbacks.
- Two-tier model serving: frequent, cheap inference runs in-process (ONNX Runtime in workers); heavy, rarer models run on a remote serving cluster.

## Links

- [How DoorDash built a next-generation real-time dispatch platform](https://careersatdoordash.com/blog/how-doordash-built-a-next-generation-real-time-dispatch-platform/) — DoorDash Engineering's source post (cited in the body and the references) on splitting the monolithic dispatch engine into a coordinator and a distributed compute tier with ML and RL model serving. It reports about 10x throughput, runs finishing under 20 seconds (the post says 99.9%), better on-time delivery, more than 99.99% availability at Super Bowl peak, and large yearly fulfilment savings.

## Packages and tools

- [gRPC](https://grpc.io) — RPC framework the coordinator uses to send each compute worker its self-contained slice of dispatch state. · area: http-networking
- [ONNX Runtime](https://onnxruntime.ai) — Engine for running trained ML models, embedded in each compute worker for frequent, cheap inference. · area: ai-llm

## Worth learning next

- Coordinator/worker patterns over gRPC in Node.js and how to keep workers stateless.
- Shadow traffic and switchback experiments as migration techniques for critical backends.

## Source

- Issue on the web: https://blog.bytebytego.com/p/doordash-dispatch-building-a-lightning
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a20941d287339bb)
