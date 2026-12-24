---
title: "EP214: Claude Code vs. OpenClaw: 5 Design Dimensions"
source: "ByteByteGo"
date: 2026-05-09
topic: ai-engineering
tags: [agent-architecture, claude-code, openclaw, llm-evals, diffusion-models, git]
link: "https://blog.bytebytego.com/p/ep214-claude-code-vs-openclaw-5-design"
gmail_thread: "19e0d618f9b2c99b"
---

## Summary

This weekly ByteByteGo refresher compares Claude Code and OpenClaw across five design dimensions: process lifetime, agent runtime, extension model, memory and multi-agent routing. It then explains the five-stage pipeline behind deepfake videos, gives a three-step recipe for evaluating AI apps, and shows why `git revert` can hit conflicts.

## Key takeaways

- Claude Code is a short-lived process with one async loop (think, call a tool, observe, repeat); OpenClaw is a long-running daemon whose Gateway keeps WebSocket connections to Discord, Slack and WhatsApp and routes RPCs into per-session queues.
- Extensions: Claude Code wires MCP servers, plugins, skills and hooks straight into the agent; OpenClaw uses a manifest-first plugin system that passes through a central registry.
- Memory: Claude Code uses `CLAUDE.md`; OpenClaw splits `MEMORY.md` from daily notes and adds hybrid vector plus keyword search. Multi-agent: lead-to-subagent versus route-and-delegate, where each inbound channel gets its own agent.
- Every eval is pick a task, collect inputs with expected answers, then build a grader: code-based for clear right answers, LLM-as-judge for scale on subjective tasks, humans for nuanced edge cases. Production evals usually mix all three.
- Deepfake pipeline: prompt refinement with a negative prompt, a VAE-encoded reference selfie, diffusion denoising conditioned on prompt, image and audio, post-processing (upscale, colour, NSFW filter, watermark), then phoneme-based lip sync.
- `git revert` adds a new undo commit rather than rewriting history, and it conflicts when a later commit touched the same lines; fix the file, stage it, then `git revert --continue`.

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent, a short-lived per-task process. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source always-on personal agent daemon with a messaging Gateway and plugin registry. · area: ai-llm
- [Git](https://git-scm.com/) — Version control; `git revert` and conflict resolution covered. · area: cli-terminal

## Worth learning next

- Pick an agent runtime shape for your own services: per-request loop versus long-lived daemon with session queues.
- Build a small eval set for a RAG or agent feature with a code grader plus an LLM-as-judge.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep214-claude-code-vs-openclaw-5-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e0d618f9b2c99b)
