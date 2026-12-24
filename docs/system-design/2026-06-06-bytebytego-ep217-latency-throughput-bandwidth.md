---
title: "EP217: Latency vs Throughput vs Bandwidth"
source: "ByteByteGo"
date: 2026-06-06
topic: system-design
tags: [performance, networking, latency, claude-code, ai-hardware]
link: "https://blog.bytebytego.com/p/ep217-latency-vs-throughput-vs-bandwidth"
gmail_thread: "19e9d936f10220e7"
---

## Summary

A weekly system design refresher. The lead explains the difference between latency (how long one packet takes), throughput (how much data actually arrives per second) and bandwidth (the link's ceiling), and why an app can feel slow on a fat pipe. It also covers Google's TPUs, whose eighth generation splits into a training chip (TPU 8t) and an inference chip (TPU 8i); the seven permission modes in Claude Code; and five AI trends for 2026. A CPU vs GPU vs TPU video and a ByteByteGo instructor job ad round it out.

## Key takeaways

- Latency, throughput and bandwidth answer different questions: a 40 ms round trip is latency, a measured 62 Mbps download is throughput, and the 100 Mbps plan is bandwidth; think highway width (bandwidth), traffic flow (throughput) and travel time for one car (latency).
- Throughput is always below bandwidth because of congestion, packet loss and protocol overhead, and low latency does not imply high throughput: small payloads, a single connection and small TCP windows all cap it.
- Google's TPU 8 comes in two flavours with a shared stack (Axion CPUs, liquid cooling, same software): 8t tuned for raw training throughput, 8i for inference where latency and chip-to-chip links matter.
- Claude Code permission modes: `plan` (nothing runs until you approve the plan), `default` (most tool calls prompt), `acceptEdits` (working-directory edits auto-approved, shell still prompts), `auto` (a classifier decides off the fast path), `dontAsk` (no prompts, deny rules still apply), `bypassPermissions` (most prompts skipped, safety guards remain) and internal `bubble` (a subagent escalates to its parent); only five are user-selectable.
- The 2026 trends to watch: efficient reasoning (RLVR, adaptive thinking, sparse MoE), persistent always-on agents, repo-scale coding agents that open security-aware PRs, strong open-weight models (GLM-5, Kimi K2.5), and world models for physical AI.

## Links

- [EP217 on the web](https://blog.bytebytego.com/p/ep217-latency-vs-throughput-vs-bandwidth) — The full issue with the diagrams for each section. (not read: fetch limit)
- The CPU vs GPU vs TPU explainer video is on YouTube, linked only through a tracking redirect. (not read: failed)

## Packages and tools

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview) — Anthropic's coding agent; the issue lists its seven permission modes. · area: ai-llm
- [Cloud TPU](https://cloud.google.com/tpu) — Google's custom AI accelerators, now in an eighth generation split into training (8t) and inference (8i) chips. · area: devops-infra

## Worth learning next

- Measuring p50/p99 latency and sustained throughput separately in load tests of your Node.js APIs, and how TCP window size and connection reuse affect each.
- Choosing a Claude Code permission mode per task (plan for risky refactors, acceptEdits for routine edits).

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep217-latency-vs-throughput-vs-bandwidth
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e9d936f10220e7)
