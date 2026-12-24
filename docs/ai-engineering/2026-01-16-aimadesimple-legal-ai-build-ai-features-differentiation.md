---
title: "Why I picked Legal AI, How to Build AI Features with Differentiation, and More"
source: "Artificial Intelligence Made Simple"
date: 2026-01-16
topic: ai-engineering
tags: [ai-product, llm-cost, decision-making, learning]
link: "https://www.artificialintelligencemadesimple.com/p/why-i-picked-legal-ai-how-to-build"
gmail_thread: "19bc68f6dcb189b9"
---

## Summary

A three-year anniversary AMA written up from a livestream. The useful parts for builders: how to keep up with AI (go deep, not broad), an open vs closed domain test for deciding whether a "GPT wrapper" is the right call, a build-vs-buy rule from a legal-AI startup, why NVIDIA's real moat is its ecosystem, and why technical moats don't win funding on their own. The rest covers the author's year in review, research plans (latent-space reasoning, locating knowledge inside models), activism goals and personal reflections.

## Key takeaways

- Open vs closed domains: in an open domain, intelligence is the bottleneck (frontier models get you maybe 30-60% of the way, e.g. multi-hop reasoning across 10,000+ medical records in a malpractice case); in a closed domain (sales drafts, CRM sync, templated documents) the model is good enough and value lies in integrations, workflow fit and reliability, so a wrapper is the right technical choice.
- Build vs buy: default to buy; build only the parts whose failure mode you must own, diagnose and explain. The example buys the final LLM synthesis layer and builds the reasoning pipeline so it can show where an analysis went wrong.
- To get leadership buy-in for real AI work, tie it to money: competitive defence ("we lost these deals over capability X") or revenue unlock ("this opens segment Y"), not "technical moat". Leadership may be betting that next-gen models will close the gap; change that bet with evidence or accept it.
- Keeping up with AI: aim for depth that transfers, about 80% focus on 2-3 areas tied to what you build and 20% loose exploration.
- NVIDIA's advantage compounds through ecosystem lock-in (CUDA toolchains, investments in startups), which survives even if AI startups correct.
- Technical depth closes investors who are already interested; interest comes from traction (the example went from a $60-70K bootstrap to $1M+ ARR in eight months), accelerator brands or a credentialed co-founder.

## Links

- [Latent Space Reasoning repo](https://github.com/dl1683/Latent-Space-Reasoning/tree/main) — The author's open-sourced reasoning framework. (not read: failed)
- [How to teach LLMs to reason for 50 cents](https://www.artificialintelligencemadesimple.com/p/how-to-teach-llms-to-reason-for-50) — Argues decoding forces early commitments; explores a frozen model's latent space with evolutionary search and small judges before decoding, reporting a 73.1% win rate over baseline from a ~$0.50 proof of concept.
- [Busting unions with AI: how Amazon does it](https://www.artificialintelligencemadesimple.com/p/busting-unions-with-ai-how-amazon) — Claims Amazon combines scanners, productivity tracking, cameras and social monitoring to pre-empt organising, and lists counter-strategies.
- [How to learn AI (or anything technical)](https://www.artificialintelligencemadesimple.com/p/how-to-learn-ai-or-anything-technical) — A mostly free 8-12 month self-study plan starting from neural-network basics and Raschka's "Machine Learning Q and AI"; the playbooks are paywalled. (not read: paywall)
- [Iqidis / Irys legal AI](https://iqidis.ai/) — The author's legal AI product; the address now redirects to Irys, a legal research, drafting and review platform from Iqidis, Inc.
- [An engineer went from junior to principal in 4 years](https://www.artificialintelligencemadesimple.com/p/an-engineer-went-from-junior-to-principal) — Argues engineers plateau by optimising execution when promotion past senior rewards judgment; the breakdown is paywalled. (not read: paywall)
- [The real cost of open-source LLMs](https://www.artificialintelligencemadesimple.com/p/the-real-cost-of-open-source-llms) — Open weights move cost from licences to engineering and ops: roughly $125-190K a year for a minimal internal deployment, $500-820K for a moderate customer feature, $6-12M+ at high scale.
- [How AI will change in 2026](https://www.artificialintelligencemadesimple.com/p/how-ai-will-change-in-2026) — Predictions across five layers of the AI value chain from hardware to distribution; mostly paywalled. (not read: paywall)
- [Noeon Research](https://noeon.ai/) — Tokyo lab building a new reasoning architecture on category theory and graph-based knowledge representation for interpretable, continually learning AI.
- [How a tiny AI startup is beating OpenAI](https://www.artificialintelligencemadesimple.com/p/how-a-tiny-ai-startup-is-beating) — Breakdown of VERSES AI's AXIOM architecture, which treats intelligence as active inference over a causal world model rather than pattern matching.

## Worth learning next

- Classify each LLM feature you own as open or closed domain, and check whether effort is going to model work or to integrations.
- Total cost of self-hosting an open model (GPUs, on-call, evals, upgrades) vs API pricing for a given request volume.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/why-i-picked-legal-ai-how-to-build
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bc68f6dcb189b9)
