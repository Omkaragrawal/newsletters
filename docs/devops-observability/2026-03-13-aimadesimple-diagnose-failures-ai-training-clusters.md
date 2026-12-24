---
title: "How to Diagnose Failures in Large AI Training Clusters"
source: "Artificial Intelligence Made Simple"
date: 2026-03-13
topic: devops-observability
tags: [observability, prometheus, debugging, agent-skills, ai-infrastructure, case-study]
link: "https://www.artificialintelligencemadesimple.com/p/how-to-diagnose-failures-in-large"
gmail_thread: "19ce5d9505e36b8a"
---

## Summary

A repost of AMD research on debugging LLM training at scale with MaxText-Slurm, an open-source launcher plus observability stack that writes GPU, host, network and training metrics into one Prometheus time-series database per job. On top of that store, the repo ships agent "skills" (structured Markdown runbooks) that Claude Code or Cursor follow on their own: job-log triage, TSDB diagnosis and performance analysis, routed by a CLAUDE.md file. Five case studies show short prompts reaching root causes: four flaky RDMA nodes behind a 23% throughput drop, a heartbeat "crash" that was a false positive, a 1% slowdown from leaked communicator threads after checkpoint restore, and a decline that was the model's own MoE routing changing, not the system.

## Key takeaways

- Put every signal (GPU, host, network, I/O, CPU run queue, training metrics) in one queryable store with shared timestamps and host labels; cross-domain correlation is what found each root cause.
- A process that logs its own death notice did not crash: check the accused node's own logs and metrics before trusting a coordinator's health verdict.
- Collect odd kernel counters like runnable threads (`procs_running`); a constant +17 threads per host after restore was the only clue to a 1% throughput loss.
- Excluding four nodes with RDMA retransmits restored throughput from 2,520 to 3,287 tokens per GPU per second (+30%); phase changes in throughput lined up with retransmit events on specific hosts.
- Ruling things out is a result: when every system metric is clean, look at the workload itself (here, an MoE load-balance loss spike).
- Run the diagnosing agent in a container that can read logs and query metrics but cannot submit or cancel jobs; keep scheduler access in a separate session.
- Encode each solved incident as an update to the runbook skill, so the next diagnosis is faster.

## Links

- [Agentic Diagnosis for LLM Training at Scale](https://rocm.blogs.amd.com/software-tools-optimization/maxtext-slurm-agentic-diagnosis/README.html) — The original AMD ROCm blog post the newsletter reposts, with the setup steps and the five case studies. (not read: fetch limit)
- [MaxText-Slurm: Production-Grade LLM Training with Built-In Observability](https://rocm.blogs.amd.com/software-tools-optimization/maxtext-slurm/README.html) — The earlier post introducing the launcher and the unified, crash-safe Prometheus TSDB. (not read: fetch limit)
- [AMD-AGI/maxtext-slurm](https://github.com/AMD-AGI/maxtext-slurm) — The repo with the skills directory, CLAUDE.md routing rules and metric plugins. (not read: fetch limit)
- Heartbeat false-positive post-mortem — AMD's source-level analysis tracing the bug to JAX's coordination service, where a long-running PollForError call blocks the heartbeat on a shared gRPC channel. (not read: link not resolved)
- Orbax checkpoint restore patches — Two fixes: replace the JIT-based broadcast with a direct RCCL broadcast that frees communicators, and remove extra XLA compilations during restore; together they cut the gap to 0.15%. (not read: link not resolved)

## Packages and tools

- [MaxText-Slurm](https://github.com/AMD-AGI/maxtext-slurm) — Open-source Slurm launcher and observability stack for MaxText training on AMD Instinct GPUs, with agent diagnostic skills. · area: observability
- [MaxText](https://github.com/AI-Hypercomputer/maxtext) — JAX-based LLM training framework. · area: ai-llm
- [Prometheus](https://prometheus.io/) — Time-series database holding all per-job metrics. · area: observability
- [Orbax](https://github.com/google/orbax) — JAX checkpointing library whose restore path leaked RCCL threads. · area: ai-llm
- [Claude Code](https://code.claude.com/docs/en/quickstart) — Agent that runs the runbook skills from inside the container. · area: ai-llm
- [Cursor](https://cursor.com/) — Editor used as the alternative agent host via Remote SSH and Dev Containers. · area: ai-llm
- [TensorBoard](https://www.tensorflow.org/tensorboard) — Used to overlay throughput curves across jobs. · area: observability

## Worth learning next

- Write a runbook as an agent skill for one recurring incident in your own services (for example Kafka consumer lag), with the exact PromQL queries and decision steps.
- Heartbeat and health-check design: why a busy event loop or shared channel can make a healthy Node.js process look dead.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/how-to-diagnose-failures-in-large
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ce5d9505e36b8a)
