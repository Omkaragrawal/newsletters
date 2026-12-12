---
title: "12 Optimizers for Training Neural Networks, clearly explained!"
source: "Daily Dose of Data Science"
date: 2026-11-03
topic: ml-fundamentals
tags: [llm-training, gpu, benchmarking, agent-memory]
link: "https://blog.dailydoseofds.com/p/12-optimizers-for-training-neural"
gmail_thread: "1a19e2c9e8a0e71d"
---

## Summary

A walkthrough of twelve neural-network optimizers framed by the engineering decisions they change: how much gradient history they keep, how they adapt step sizes, how much memory their state costs, and whether they exploit matrix structure or curvature. It ends with a practical protocol for comparing optimizers on your own workload. A sponsored section describes an open-source memory layer that captures coding-agent traces and turns them into reusable skills across harnesses.

## Key takeaways

- Lineage: SGD+momentum (smooths direction) -> AdaGrad (per-parameter steps from accumulated squared gradients, but learning rate decays toward zero) -> RMSprop (exponential moving average instead) -> Adam (momentum + second moment; not a Hessian estimate).
- AdamW decouples weight decay from adaptive scaling, which makes regularization tunable independently; it is the sensible baseline for transformers.
- Memory: Adam keeps two parameter-sized buffers; at 1B params in FP32 that's ~8 GB of optimizer state alone. Adafactor factors second moments to n+m values per n x m matrix; Lion keeps only momentum and uses sign updates (needs a smaller learning rate than AdamW).
- Structure-aware optimizers: Shampoo uses matrix preconditioners, SOAP runs Adam in Shampoo's eigenbasis, Muon orthogonalizes momentum for hidden weight matrices (other params use another optimizer), Sophia scales by a periodically refreshed diagonal curvature estimate with clipping.
- Compare fairly: a learning-rate search per optimizer, same data/model/eval, and report both quality at fixed compute and time-to-target plus peak memory and step time. 20% fewer steps at 30% slower steps is ~4% slower overall.

## Links

- [12 Optimizers for Training Neural Networks, clearly explained!](https://blog.dailydoseofds.com/p/12-optimizers-for-training-neural) — The issue itself; besides the sponsor's launch links and the newsletter's own roadmap link it cites no outside sources. It groups SGD with momentum, AdaGrad, RMSprop, Adam, AdamW, Adafactor, Lion, AdEMAMix, Shampoo, SOAP, Muon and Sophia by the state they keep and how they reshape the gradient, then gives a fair comparison protocol.

## Packages and tools

- [Beacon](https://github.com/Asymptote-Labs/agent-beacon) — Asymptote Labs' open-source memory layer that records coding-agent traces and turns fixes and workflows into reusable skills across 20+ harnesses; Beacon Cloud adds hourly security, skill and behavior findings (sponsored). · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Coding agent Beacon captures sessions from. · area: ai-llm
- [Codex](https://www.npmjs.com/package/@openai/codex) — OpenAI's coding agent, supported by Beacon. · area: ai-llm
- [Cursor](https://cursor.com) — AI code editor, supported by Beacon. · area: ai-llm
- [OpenCode](https://opencode.ai) — Open-source terminal coding agent, supported by Beacon. · area: ai-llm
- [Cline](https://github.com/cline/cline) — Open-source coding agent for VS Code, supported by Beacon. · area: ai-llm

## Worth learning next

- Optimizer-state memory math alongside ZeRO/FSDP sharding when sizing GPU fine-tuning jobs.
- Learning-rate schedules and warmup interplay with AdamW for LoRA fine-tuning.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/12-optimizers-for-training-neural
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a19e2c9e8a0e71d)
