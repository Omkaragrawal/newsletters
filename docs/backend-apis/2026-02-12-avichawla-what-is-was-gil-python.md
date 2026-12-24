---
title: "What is (was?) GIL in Python?"
source: "Daily Dose of Data Science"
date: 2026-02-12
topic: backend-apis
tags: [python, concurrency, multithreading, agent-memory, agent-skills, knowledge-graphs]
link: "https://blog.dailydoseofds.com/p/what-is-was-gil-in-python-457"
gmail_thread: "19c4f5078cdbba4c"
---

## Summary

The main piece explains Python's global interpreter lock: why two CPU-bound threads run no faster than one, why multiprocessing does speed things up, why the GIL existed (thread safety of shared objects) and that Python 3.14 can now run without it. Two shorter items cover Cognee's knowledge-graph memory plugin for OpenClaw agents and SkillRL, a paper where agents distil their past runs into a growing library of reusable skills instead of storing raw logs.

## Key takeaways

- The GIL lets only one thread of a process execute Python bytecode at a time, so CPU-bound work split over two threads took about the same time as running it serially (0.428 s vs 0.432 s in the demo); separate processes did run faster.
- It mainly hurts CPU-bound code; I/O-bound threads still help because the lock is released while waiting, which is the same reason Node.js gets far with one thread plus async I/O.
- Multiprocessing is the classic workaround but processes don't share memory, so data has to move through pipes, queues or shared memory, which adds complexity and copying cost.
- The lock existed for thread safety: without it, two threads mutating the same list can interleave and give different results (race conditions). Python 3.14's free-threaded build removes it so one process can use every core, which puts that burden back on your code.
- SkillRL: store compact skills, not raw trajectories. Successes become strategy patterns, failures become short "what went wrong and what to do instead" lessons, organised into general and task-specific skills that grow (55 to 100) during RL training; a 7B model beat GPT-4o by 41.9% using 10-20x less context.
- Cognee's OpenClaw plugin indexes an agent's memory files into a knowledge graph on start and after each run, recalls related context before each prompt, syncs only changed files via hashes, and runs locally in Docker.

## Links

- [Cognee OpenClaw integration](https://docs.cognee.ai/integrations/openclaw-integration) — Docs for the plugin that gives OpenClaw agents knowledge-graph memory with automatic indexing and recall. (not read: fetch limit)
- [cognee on GitHub](https://github.com/topoteretes/cognee) — The open-source framework that turns documents and data into a knowledge graph for agent memory and retrieval. (not read: fetch limit)
- [SkillRL paper (arXiv 2602.08234)](https://arxiv.org/abs/2602.08234) — Paper proposing that agents distil successful and failed trajectories into a hierarchical, self-growing skill library co-trained with RL. (not read: fetch limit)
- [SkillRL code](https://github.com/aiming-lab/SkillRL) — Reference implementation of the paper. (not read: fetch limit)
- [Implementing (Massively) Parallelized CUDA Programs From Scratch](https://www.dailydoseofds.com/implementing-massively-parallelized-cuda-programs-from-scratch-using-cuda-programming/) — The newsletter's longer guide to how CUDA organises GPU threads, blocks and grids, with hands-on kernels. (not read: fetch limit)

## Packages and tools

- [cognee](https://github.com/topoteretes/cognee) — Open-source knowledge-graph memory layer for LLM apps and agents; new OpenClaw plugin with auto-indexing and recall. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal AI agent that the Cognee plugin adds memory to. · area: ai-llm
- [CPython 3.14](https://www.python.org/downloads/) — Python release whose free-threaded build can run without the GIL. · area: runtime

## Worth learning next

- Compare concurrency models: Python's GIL and free-threading, Node.js's event loop plus worker_threads, and when CPU-bound work should move to workers or separate services.
- Agent memory design: raw logs versus distilled lessons versus a knowledge graph, and how each affects context size and cost.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/what-is-was-gil-in-python-457
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c4f5078cdbba4c)
