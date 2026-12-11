---
title: "AWS built a fake cloud to test real code"
source: "Hungry Minds"
date: 2026-11-16
topic: devops-observability
tags: [testing, aws, simulation, coding-agents, postgres, nodejs]
link: "https://hungrymindsdev.substack.com/p/aws-built-a-fake-cloud-to-test-real"
---

## Summary

A weekly digest led by AWS's account of building AWS Emulator, a local offline emulator of 200+ services written and tested by agents. It traces the idea back to Amazon simulating its Alf lock service with fault injection and TLA+, and argues that agent feedback loops are only as good as the behaviour tests they can observe. Shorter items cover vector index updates, a Next.js SSR memory leak, Shopify replacing Redis with MySQL for inventory reservations, Postgres migrations that lock production, and the new GraphQL over HTTP spec.

## Key takeaways

- AWS Emulator starts from public service API models; agents write fidelity tests from customer scenarios, validate them against real AWS, then build the emulator to pass them (e.g. SQS visibility timeout behaviour).
- Simulation finds ordering and concurrency bugs that real-cluster tests cannot reproduce on demand, but the model must still be checked against the real system.
- Updating vectors in an HNSW index adds graph maintenance and write-performance costs that static benchmarks hide.
- A Next.js SSR leak came from react-query timers retaining requests via AsyncLocalStorage; fixing server-side cache config cut pod memory from about 4.8 to 1.2 GiB.
- Promise.allSettled keeps partial results from independent calls; still check HTTP status on fulfilled fetches.
- The first GraphQL over HTTP specification defines transport behaviour and a response media type.

## Worth learning next

- Local AWS emulation for Node.js integration tests (and how it compares with LocalStack).
- Heap snapshot analysis in Node.js to find leaks tied to timers and AsyncLocalStorage.
- Safe Postgres migrations: lock queues, CONCURRENTLY, and lock_timeout.
