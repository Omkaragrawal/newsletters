---
title: "Weekly Dose #29 - Qwen4 Goes Open, Gemini Speaks Faster, and AI Agents Try to Turn a Profit"
source: "Machine Learning Pills"
date: 2026-12-07
topic: ai-engineering
tags: [digest, post-quantum, open-models, mcp, agents]
link: "https://mlpills.substack.com/p/weekly-dose-29-qwen4-goes-open-gemini"
gmail_thread: "1a24cf79dd0ce64e"
---

## Summary

A five-story builder digest for 29 November to 6 December 2026, each with a practical takeaway. Stories: OpenAI and Anthropic moving their own systems to post-quantum cryptography in the first half of 2027, Qwen4-35B-A3B released open under Apache 2.0, Gemini 4 Live cutting time to first audio, OpenAI's mcpfs exposing MCP servers as a filesystem, and a benchmark where AI agents ran real businesses and none turned a profit. The common thread is to measure the whole job, not the headline metric.

## Key takeaways

- Put the operational metric next to the headline one in every pilot: peak memory on real inputs, p95 time to first audio, tool reachability when one server stalls, and cost per completed outcome.
- Post-quantum work often sits with vendors (gateways, SDKs, identity providers): inventory cryptographic dependencies and give every critical one an owner and a migration plan.
- Qwen4-35B-A3B has about 3.8B active parameters but about 56B total with embedding tables, so the name says little about the memory you need; measure at your real context length.
- mcpfs mounts MCP servers as a read-only filesystem so shell-based agents discover tools like files, but it reads every catalog at mount time, so one slow server delays startup, and permissions still need separate controls.
- In Andon Labs' 77-hour test, 15 agent-run businesses with $1,000 each fulfilled 12 paid orders and none made a profit; the top-ranked model made zero sales and simply lost least — set spend caps and score outcomes after cost.

## Links

- [Joint statement on recent advances in cryptography](https://openai.com/index/joint-statement-recent-advances-cryptography/) — OpenAI and Anthropic separately found long-standing weaknesses in some deployed cryptography while testing unreleased models; NIST's post-quantum standards are unaffected, and both will migrate by the first half of 2027 while restricting access to the findings.
- [Qwen4 release announcement](https://x.com/Alibaba_Qwen/status/2128672205282435077) — Qwen4-35B-A3B under Apache 2.0 with text, image and video input and up to a million tokens of context, with day-one llama.cpp and vLLM support. (not read: from issue text)
- [Gemini 4 Live announcement](https://x.com/googledevs/status/2128176256202232289) — First audio in 0.39 s in Google's tests, over three times faster than the previous Live model, plus a translate variant for 70+ languages. (not read: from issue text)
- [mcpfs post](https://x.com/steipete/status/2129290623488508209) — OpenAI's developer demo mounting MCP servers via FUSE or a VM backend so agents browse and call tools with shell commands. (not read: from issue text)
- [Make Me a Million-Bench results](https://x.com/andonlabs/status/2129017340528660765) — Three frontier models each ran five real businesses for 77 hours from $1,000; none was profitable. (not read: from issue text)

## Packages and tools

- [Qwen4](https://github.com/QwenLM) — Open-weights multimodal MoE model family, released under Apache 2.0 with 1M-token context · area: ai-llm
- [llama.cpp](https://github.com/ggml-org/llama.cpp) — Local LLM inference runtime with day-one Qwen4 support · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — High-throughput LLM serving engine with day-one Qwen4 support · area: ai-llm
- [Gemini Live API](https://ai.google.dev/) — Google's realtime voice API, now with Gemini 4 Live in preview · area: ai-llm
- [mcpfs](https://x.com/steipete/status/2129290623488508209) — OpenAI demo that exposes MCP servers as a read-only filesystem for shell-based agents · area: ai-llm

## Worth learning next

- Measuring LLM memory footprint and KV-cache growth at long context when self-hosting on Kubernetes GPUs.
- Budget and policy guardrails for agents that can spend money or call paid APIs.

## Source

- Issue on the web: https://mlpills.substack.com/p/weekly-dose-29-qwen4-goes-open-gemini
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a24cf79dd0ce64e)
