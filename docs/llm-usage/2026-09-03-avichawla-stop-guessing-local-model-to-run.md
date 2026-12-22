---
title: "Stop Guessing Which Local Model To Run"
source: "Daily Dose of Data Science"
date: 2026-09-03
topic: llm-usage
tags: [local-llms, coding-agents, quantization, memory-bandwidth, speculative-decoding]
link: "https://blog.dailydoseofds.com/p/stop-guessing-which-local-model-to"
gmail_thread: "1a0638a3705b56e2"
---

## Summary

Explains why coding agents on local models often slow down and degrade, and what agent workloads demand from local hardware compared with chat: ever-growing context that can outgrow the weights, exact tool calls that punish lossy quantization, and slowness that compounds across 20 to 30 turns. It covers why the choice of model, quantization, runtime tuning and context size interacts with the machine's real memory bandwidth, then presents Magnitude, an open-source inference server that profiles the machine, recommends complete configurations and wires them into an existing agent harness. Partly a product walkthrough.

## Key takeaways

- Generation speed is capped by roughly memory bandwidth divided by the size of the weights read per token; compute ratings barely matter for decoding, and real bandwidth rarely matches the spec sheet.
- MoE models must keep all experts resident: Qwen3.6 35B-A3B needs about 38 GB at 8-bit and about 20 GB at 4-bit even though only about 3B parameters are active, so a 16 GB machine can't load it at any setting.
- Bit depth tells you file size, not quality loss: a quantization-aware-trained 4-bit model (Gemma 4 E2B) keeps more accuracy than one compressed after training (LFM2.5 2.6B) at the same width, which matters for exact tool calls.
- In long agent runs the KV cache for conversation, tool output and file contents can exceed the weights' memory, so plan memory for context, not just for the model.
- Setting server concurrency too high on a small machine quietly shrinks each request's context: the agent forgets earlier steps with no error, and it looks like the model is dumb.
- Speculative decoding gets several tokens per weight read when a small draft model guesses well; whether it pays off depends on the model pairing and your bandwidth.
- Local inference is often required, not a preference: client data agreements, regulated work, air-gapped setups and high-volume mechanical jobs where per-token pricing dominates.

## Links

- [Stop Guessing Which Local Model To Run](https://blog.dailydoseofds.com/p/stop-guessing-which-local-model-to) — The article on the web. Its link to the Magnitude GitHub repo is a tracking redirect that could not be resolved (not read: from issue text).

## Packages and tools

- [@magnitudedev/cli](https://www.npmjs.com/package/@magnitudedev/cli) — CLI for Magnitude, an open-source local inference server that profiles hardware, picks model, quantization and context, and configures agent harnesses (`magnitude setup`) · area: ai-llm
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) — One of the agent harnesses Magnitude can point at a local model · area: ai-llm
- [OpenCode](https://opencode.ai) — Open-source coding agent harness supported by Magnitude · area: ai-llm
- [Cline](https://github.com/cline/cline) — VS Code coding agent supported by Magnitude · area: ai-llm

## Worth learning next

- Estimate tokens per second for a model on your laptop from measured memory bandwidth, then check it with a real benchmark.
- KV cache sizing per token for a given model, to budget context for long agent sessions.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/stop-guessing-which-local-model-to
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0638a3705b56e2)
