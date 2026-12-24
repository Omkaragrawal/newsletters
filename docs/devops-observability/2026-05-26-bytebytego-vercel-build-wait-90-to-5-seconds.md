---
title: "How Vercel Cut Build Wait Times From 90 Seconds To 5"
source: "ByteByteGo"
date: 2026-05-26
topic: devops-observability
tags: [ci-cd, firecracker, microvms, multi-tenancy, case-study, cold-start]
link: "https://blog.bytebytego.com/p/how-vercel-cut-build-wait-times-from"
gmail_thread: "19e64ee62bc6210e"
---

## Summary

A case study of Hive, the internal platform Vercel has used since late 2023 to run customer builds. Because every build is untrusted code on shared machines, Vercel runs each build in its own Firecracker microVM instead of a plain container, then makes that harder foundation fast with image caching, disk snapshots and a warm pool. Provisioning dropped from 90 seconds to 5 on the cold path and close to zero on the warm path.

## Key takeaways

- Threat model drives architecture: containers share one kernel, so a single kernel exploit in hostile multi-tenant builds could reach every tenant; microVMs give each build its own kernel behind a CPU-enforced boundary.
- Firecracker microVMs boot in about 125 ms with a few MB of memory, which is what makes VM-level isolation affordable for 2-minute, throwaway workloads (it already runs AWS Lambda).
- Layout: a Hive is a regional cluster (several per region for failure isolation), a Box is a physical machine, a Cell is one microVM running one build inside a container; a box daemon and an in-VM cell daemon talk over a socket.
- CPU and memory are dedicated per cell; disk and network are shared with rate limits, because slicing them cleanly would waste capacity.
- Cells are destroyed after every build, never reused, so no files, processes or memory can leak between customers.
- The speedup stacks three things: a local cache of the build image (about 45 s saved) plus block-device snapshots for faster cold boots (~5 s), a warm pool of pre-booted cells for the common case, and Firecracker's fast baseline. Overall builds got 30% faster; cold-path builds about 40%.
- Trade-off: a warm pool burns money on idle compute, and its size is a constant balance between waste and tail latency during spikes. For your own trusted builds, containers are fine; microVMs would be over-engineering.

## Links

- [A deep dive into Hive: Vercel's builds infrastructure](https://vercel.com/blog/a-deep-dive-into-hive-vercels-builds-infrastructure) — Vercel's own write-up of Hive, the source for the case study: cells, boxes, the control plane and the startup optimisations (not read: fetch limit).
- [What is Firecracker](https://vercel.com/i/what-is-firecracker) — Vercel's explainer on the Firecracker microVM monitor and why it suits short-lived isolated workloads (not read: fetch limit).

## Packages and tools

- [Firecracker](https://github.com/firecracker-microvm/firecracker) — AWS's open-source microVM monitor; ~125 ms boots with VM-level isolation, used by Lambda and Vercel Hive · area: devops-infra
- [Docker](https://www.docker.com/) — Containers still package the build tools inside each microVM cell · area: devops-infra

## Worth learning next

- Sandboxing options for running untrusted code (gVisor, Firecracker, Kata Containers) and when containers are enough.
- Warm-pool sizing: how to trade idle cost against p99 wait time, the same problem as Lambda provisioned concurrency.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-vercel-cut-build-wait-times-from
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e64ee62bc6210e)
