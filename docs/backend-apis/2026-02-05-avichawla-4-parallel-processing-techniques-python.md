---
title: "4 Parallel Processing Techniques in Python"
source: "Daily Dose of Data Science"
date: 2026-02-05
topic: backend-apis
tags: [python, concurrency, parallelism, multiprocessing, reinforcement-learning]
link: "https://blog.dailydoseofds.com/p/4-parallel-processing-techniques"
gmail_thread: "19c2a80659c46302"
---

## Summary

Avi Chawla compares four ways to run work concurrently in Python on a CPU-bound task: threads, multiprocessing, coroutines and subinterpreters. Because of the Global Interpreter Lock (GIL), only multiprocessing and subinterpreters gave real parallel speedups; threads and asyncio coroutines did not. The post then explains how free-threaded Python (3.13+, GIL disabled) changes the picture and ends with a decision guide. A short opening item covers RULER from OpenPipe, which trains LLM agents with reinforcement learning without hand-written reward functions.

## Key takeaways

- The GIL lets only one thread run Python bytecode at a time, so threads give no speedup on CPU-bound work; they still help for I/O because the GIL is released while waiting.
- Multiprocessing gave nearly a 6x speedup in the example because each process has its own GIL, but process start-up cost and the lack of shared memory (pipes and queues for IPC) make it a poor fit for millisecond-scale tasks.
- Coroutines (asyncio.gather) give concurrency, not parallelism: they only switch at await, so a CPU loop that never awaits runs sequentially. They shine for thousands of concurrent I/O connections.
- Subinterpreters (InterpreterPoolExecutor) give each interpreter its own GIL inside one process, about 2x faster than threads in the test with less overhead than processes; real gains need Python 3.14, and they are still experimental.
- Free-threaded builds make threads viable for CPU work but add roughly 10-40% overhead to single-threaded code, and many C extensions still assume a GIL.
- RULER replaces per-trajectory reward functions with an LLM judge that ranks a group of trajectories against each other; since GRPO normalises scores within each group, only relative ranking matters.
- The same split applies in Node.js: the event loop is like coroutines (great for I/O), and CPU work needs worker threads or child processes.

## Links

- [OpenPipe ART](https://github.com/OpenPipe/ART) — Open-source agent reinforcement-training library that includes RULER, an LLM-judge ranking approach to rewards that works with any LiteLLM-supported model, supports custom rubrics and caches judge calls. (not read: fetch limit)

## Packages and tools

- [OpenPipe ART](https://github.com/OpenPipe/ART) — Agent reinforcement training framework with the RULER relative reward judge. · area: ai-llm
- [LiteLLM](https://github.com/BerriAI/litellm) — Unified client for many LLM providers, used to pick RULER's judge model. · area: ai-llm

## Worth learning next

- Node.js worker_threads and child_process versus the event loop, the counterpart of this Python decision guide.
- How GRPO's group-relative advantages work, and why ranking-based rewards fit it.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/4-parallel-processing-techniques
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c2a80659c46302)
