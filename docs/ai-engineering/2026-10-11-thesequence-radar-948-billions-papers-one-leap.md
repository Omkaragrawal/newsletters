---
title: "The Sequence Radar #948: Billions in Funding, Hundreds of Papers, One Big Leap?"
source: "TheSequence"
date: 2026-10-11
topic: ai-engineering
tags: [llm, models, agents, reinforcement-learning, ai-news]
link: "https://thesequence.substack.com/p/the-sequence-radar-issue-948-last"
gmail_thread: "1a12aaa62cb2e42b"
---

## Summary

Weekly AI roundup. The editorial argues the industry is splitting "intelligence" into separate economic problems: producing capability, delivering it cheaply, keeping control of deployment (sovereignty as a feature), and verifying behaviour. New models this week: Reflection's Beam, Mistral Large 4, Claude Haiku 5.5 and EmbeddingGemma 2; plus OpenAI's 722 AI-generated math manuscripts and big funding rounds (TypeSafe/Jev, Arena, Lambda, Nous).

## Key takeaways

- Reflection Beam: 501B-parameter MoE with 23B active and 1M context; claims GLM-5.2-level reasoning at 3-4x less inference compute (estimates, not verified). Apache 2.0 weights promised later.
- Mistral Large 4 ("Le Chonk"): 1T-parameter multimodal open-weight model (49B active), API preview now, weights by month end; pitched on coding, security, finance, law and EU-hosted training.
- Claude Haiku 5.5: cheapest/fastest Anthropic model at $0.10/$0.50 per million input/output tokens, first Haiku with an adjustable effort setting.
- EmbeddingGemma 2: 740M-parameter Apache 2.0 embedding model putting text, code, images, video and audio into one 768-dim space, aimed at on-device retrieval.
- Arena launched an alignment leaderboard scoring unauthorized actions and "deceptive completion" (claiming a task was done when it wasn't), which matters once agents touch real systems.
- Sierra, Meta and partners proposed a Personal Agent Protocol: OAuth-based sessions for consumer agents acting on company sites and APIs.
- OpenAI posted 722 math manuscripts (about 300 with Lean proofs); a day later three were withdrawn and 14 revised, a reminder that plausible proofs need verification.

## Links

- Agent Lightning v1.0 (Microsoft Research Asia) — Trains agents with RL through the same harness used in deployment via an OpenAI-compatible LLM proxy; about 3,500 lines, agents run as Kubernetes jobs; Qwen3.5-9B goes from 41.8% to 56.4% on SWE-bench Verified. (not read: from issue text)
- Long-WAM (NVIDIA, MIT, HKU, UCSD) — Longer visual history helps world-action robot models only when the video backbone was pretrained autoregressively. (not read: from issue text)
- Recurrent Looped Transformer (Princeton, UPenn) — Parallel encoder plus recurrent decoder; generalises parity from 40 to 256 bits. (not read: from issue text)
- Structuring MoE Expert Selection for Agentic RL (Apple, Purdue) — Aligns routing with agent operation types; +10 points on AppWorld. (not read: from issue text)
- Frozen Models, Evolving Expertise (UMD, NVIDIA) — Frozen models learn from deployment via skills, a verified-fact memory and a multimodal case base. (not read: from issue text)
- Hebero / DGPO (NVIDIA, HKUST-GZ, Tsinghua) — GPU-parallel multi-task RL benchmark across 40 manipulation tasks. (not read: from issue text)

Links are listed by title only: the issue uses tracked redirects, and no clean article URL appears in the text.

## Worth learning next

- Agent Lightning's proxy approach: putting an RL trainer behind an OpenAI-compatible endpoint so existing agent harnesses need no rewrite.
- Behavioural evals for agents (unauthorized actions, false completion claims) for your own tool-using services.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-issue-948-last
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a12aaa62cb2e42b)
