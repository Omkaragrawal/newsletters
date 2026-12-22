---
title: "EP237: Top AI Lab Model Families"
source: "ByteByteGo"
date: 2026-12-19
topic: ai-engineering
tags: [agent-skills, llm-serving, evals, ssh, model-selection, digest]
link: "https://blog.bytebytego.com/p/ep237-top-ai-lab-model-families"
gmail_thread: "1a28f276b4077873"
---

## Summary

ByteByteGo's weekly system design refresher. It maps model families from eight AI labs by modality, lays out a ten-step path for shipping agents to production, explains how SSH sets up a session and authenticates, shows how Agent Skills keep prompts small by loading playbooks on demand, and lists six techniques for making LLM serving cheaper and faster. A "12 top skills for building AI agents" item is listed but has no text in the email.

## Key takeaways

- Ship agents like code with an eval gate: domain experts define success and an eval set from real tasks, CI (GitHub Actions) runs evals on every prompt/tool/config change, passing versions go to an agent registry, then staging sandbox, expert trace review, gradual rollout, monitoring with fast rollback, and bad production traces feed new eval cases.
- Agent Skills replace one huge prompt with a small index of skill names and descriptions; the model picks a skill and the runtime loads that `SKILL.md` into context only then, keeping context small and behaviour consistent.
- Six LLM serving levers: streaming (perceived latency becomes TTFT), quantization (e.g. FP8 weights), continuous batching (fill free batch slots immediately), prefix caching, paged KV cache (fixed-size blocks allocated as the sequence grows) and speculative decoding (a small model drafts tokens, the main model verifies them in one pass).
- SSH: after version and algorithm negotiation and key exchange, the server proves its identity with its host key (checked against `known_hosts`); both sides derive the same session keys independently so they never cross the wire; the client then authenticates by signing with a private key that never leaves the machine, matched against `authorized_keys`.
- Model families now span LLMs, image/video, audio, world models and robotics/driving, so "which lab" is less useful than "which modality and model".

## Links

- [EP237: Top AI Lab Model Families](https://blog.bytebytego.com/p/ep237-top-ai-lab-model-families) — The issue itself with the diagrams for each section. (not read: from issue text)

## Packages and tools

- [GitHub Actions](https://github.com/features/actions) — CI that runs agent evals on each change in the shipping pipeline. · area: devops-infra
- [OpenSSH](https://www.openssh.com/) — The SSH implementation whose handshake and key-based auth are described. · area: security

## Worth learning next

- Add an eval suite to CI for an LLM feature in a Node.js service, with failing production traces turned into new test cases.
- vLLM serving features (continuous batching, paged attention, prefix caching, speculative decoding) and which ones a given workload benefits from.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep237-top-ai-lab-model-families
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a28f276b4077873)
