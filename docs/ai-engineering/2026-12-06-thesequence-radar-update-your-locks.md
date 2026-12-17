---
title: "The Sequence Radar: AI Is Getting Useful. Please Update Your Locks."
source: "TheSequence"
date: 2026-12-06
topic: ai-engineering
tags: [ai-news, post-quantum, cryptography, open-models, mixture-of-experts]
link: "https://thesequence.substack.com/p/the-sequence-radar-ai-is-getting"
gmail_thread: "1a24b3c1d0bef856"
---

## Summary

The weekly radar argues that cheaper exploration of hard problems cuts both ways: the same capability that helps find cancer treatments also finds security weaknesses. It covers AI-found weaknesses in lattice cryptography and the NSA's push to speed up post-quantum migration, Google's CellGemma and MedGemma 2, Amazon's open-weights Ergo model on its own Trainium3 chips, and Cognition's $78B round, where about a fifth of Devin sessions are now security work. Research picks include the Hugging Face open-source report, an agent protein-folding benchmark and simulated environments for deep-research agents.

## Key takeaways

- The editorial's thesis for builders: the next valuable layer is what makes AI output dependable (testing, evidence, permissions, accountability), because models now generate more proposals than teams can safely act on.
- The lattice findings (a quantum quasi-polynomial attack on some module-lattice problems) are judged far too costly to threaten ML-KEM and ML-DSA; the advice is to keep migrating to post-quantum cryptography, not to pause.
- Open models trail the proprietary frontier by roughly two to five months at about a tenth of the cost; Chinese labs (Qwen, Kimi, DeepSeek) produce most of the most-liked models.
- Amazon Ergo: 1.1T-parameter MoE with 55B active and a 1M-token context, on Bedrock at over 400 output tokens/s for $1 / $3 per million input / output tokens — model, chips and serving designed together to win on cost per task.
- DR Tulu 2 shows local simulated search cuts per-rollout search wait 233-fold for RL training of research agents, letting a 4B model beat agents about 10 times its size.
- In Dream-Folding-Bench the best coding agent reaches a GDT_TS of 56.9 with databases versus 85.4 for AlphaFold 3, and falls below half of AlphaFold's score when no close template exists.

## Links

### AI research

- [Four Papers on Lattices: A Lean 4 Formalization](https://github.com/anthropics/formal-math/tree/main/lattices) — Machine-checked Lean 4 proofs (132 main theorems) for lattice-cryptography results found by an internal research model, including a quantum attack on Ring- and Module-LWE. (not read: from issue text)
- [Cryptography Incident Review Group initial assessment](https://cirg.org/statements/1/) — Says the attack is far too costly to threaten ML-KEM and ML-DSA, and its asymptotic effect only grows with ring degree, which those standards fix; recommends continuing the post-quantum transition.
- [State of Open Source on Hugging Face: Fall 2026](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026) — Open models lag proprietary ones by a few months at much lower cost (one open model resolves 69% of tasks at about $4 each versus 70% at about $13 for a frontier model); the Hub has passed three million public models and scientific datasets rose more than fourfold.
- [Dream-Folding-Bench](https://huggingface.co/papers/2612.05675) — Asks 12 frontier coding agents to predict protein structures for CASP16 targets without helper neural networks; agents approach AlphaFold 3 only when close templates exist. (not read: from issue text)
- [DR Tulu 2](https://huggingface.co/papers/2612.02821) — DR-Anything builds simulated search environments with grounded questions and verifiers for long-horizon RL on deep-research agents. (not read: from issue text)
- [Toward Agentic Robotics: harness design for robot-use agents](https://huggingface.co/papers/2611.34778) — 470,000 rollouts show the harness pairing VLM reasoning with VLA control can swing success by tens of points; X-Harness lifts base policies by up to 42.8 points without retraining. (not read: from issue text)

### Releases

- [CellGemma](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/) — Open Gemma 4 E4B model trained on over 564M cell states that predicts cell responses to drugs and edits on one workstation GPU. (not read: from issue text)
- [Amazon Ergo](https://www.aboutamazon.com/amazon-ergo) — Amazon's first open-weights model, a coding and agent MoE served on Bedrock on Trainium3. (not read: from issue text)
- [MiniMax M4](https://github.com/MiniMax-AI/MiniMax-M4) — Multimodal MoE with 2.74T total and 66B active parameters and 1M context, built for Chinese accelerators. (not read: from issue text)
- [MedGemma 2](https://blog.google/innovation-and-ai/technology/health/medgemma-2/) — Open health model with tool calling and cited answers that can query FHIR records; a small version runs offline. (not read: from issue text)

### News

- [We must pace the frontier, part 2](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) — Anthropic delays its next pretraining run by at least six weeks to harden weight security and alignment, and proposes independent testing and waiting periods in law. (not read: from issue text)
- [Eon raises $250M](https://www.eon.io/blog/eon-raises-250m-to-expand-the-autonomous-data-foundation-for-the-ai-era) — Data-protection company that turns enterprise data into context for agents, with a pre-production agent test environment. (not read: from issue text)
- [Discovery Loop seed round](https://www.discoveryloop.com/blog/our-seed-round/) — $1.2B seed for a lab building AI for ML, science and engineering. (not read: from issue text)
- [Accenture and Jio joint venture](https://newsroom.accenture.com/news/2026/accenture-and-jio-to-establish-a-new-business-to-bring-autonomy-to-enterprises-worldwide) — 50:50 company for autonomous enterprise operations, proven first in Reliance businesses. (not read: from issue text)
- [Baseten Series G](https://www.baseten.co/blog/announcing-our-series-g/) — Inference platform betting enterprises moving to open models want one place to serve, route and post-train them. (not read: from issue text)
- [Cognition at $78B](https://cognition.com/blog/cognition-at-78b) — Revenue run-rate above $1.4B; about 20% of Devin sessions now involve security work. (not read: from issue text)
- [OpenAI decision on Cursor after the SpaceX acquisition](https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex/) — OpenAI reverses its planned cutoff and keeps its models in the renamed editor with stronger usage protections. (not read: from issue text)
- [Aikido Series C](https://www.aikido.dev/blog/funding-series-c) — Security startup whose agents find and fix vulnerabilities from code to cloud, now moving into self-healing infrastructure. (not read: from issue text)
- [Jensen Huang Senate testimony](https://www.banking.senate.gov/imo/media/doc/huang_testimony_12-3-26.pdf) — Testimony on export-control compliance and chip smuggling, with new compliance roles at NVIDIA. (not read: from issue text)
- [Pangram Series A](https://www.pangram.com/blog/series-a) — AI-detection startup separating fully AI-written text from AI-assisted edits, expanding to images and video. (not read: from issue text)

## Packages and tools

- [Lean 4](https://lean-lang.org/) — Proof assistant used to machine-check the lattice results · area: utilities
- [Amazon Bedrock](https://aws.amazon.com/bedrock/) — Managed model service that now serves Amazon's open-weights Ergo · area: ai-llm
- [Devin](https://cognition.com/) — Cognition's autonomous coding agent, increasingly used for security work · area: ai-llm
- [Baseten](https://www.baseten.co/) — Inference platform for serving and post-training open models · area: ai-llm
- [Aikido](https://www.aikido.dev/) — AI agents that find and fix vulnerabilities across code and cloud · area: security

## Worth learning next

- Post-quantum TLS in Node.js and AWS (ML-KEM hybrid key exchange, which managed services already support).
- Cost-per-task benchmarking of open models versus frontier APIs for your own workloads.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-ai-is-getting
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a24b3c1d0bef856)
