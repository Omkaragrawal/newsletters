---
title: "The Sequence Radar #877: Last Week in AI: Anthropic Ships, Apple Borrows, Musk Lists, Bezos Builds"
source: "TheSequence"
date: 2026-06-14
topic: ai-engineering
tags: [ai-news, claude, ai-industry, research-papers, multi-agent, computer-use-agents]
link: "https://thesequence.substack.com/p/the-sequence-radar-877-last-week"
gmail_thread: "19ec5d567145df32"
---

## Summary

The editorial frames four events as AI leaving the chat window: Anthropic's Claude Fable 5 and Mythos 5 (one base model, two access policies), Apple's Siri AI reportedly running on a custom Gemini model, SpaceX's record IPO now bundling xAI and an orbital data-centre pitch, and Bezos's Prometheus raising $12B for an "artificial general engineer". The research section covers kernel two-sample tests, composable RL environments, cheaper screenshots for computer-use agents, feedback distillation for Lean proofs and an orchestrator-free multi-agent framework. A funding and product news list closes the issue.

## Key takeaways

- Capability and access are now decoupled: Fable 5 and Mythos 5 share a base model, but Fable 5 routes high-risk cyber, bio and chem queries through safety classifiers that fall back to Opus 4.8, while Mythos 5 runs unrestricted for vetted defenders (reported 80.3% on SWE-Bench Pro).
- Computer-use agents spend most tokens on near-identical screenshots; dropping visual patches that repeat across frames lets them keep longer histories and succeed more often.
- Multi-agent systems can skip a central orchestrator: agents claim subtasks from an async queue and write compact, verified updates to a shared context (Stanford's DELM).
- RL training data for reasoning can be scaled by composing verifiable environments whose input and output types match, using sequential and parallel operators.
- Apple's bet is distribution and personal context (messages, photos, calendar on a billion devices), not owning the frontier model.

## Links

### AI research

- [Regularized f-Divergence Kernel Tests](https://arxiv.org/abs/2601.19755) — Google Research and DeepMind paper giving a single framework for kernel two-sample tests built from f-divergences; the Hockey-Stick variant suits differential-privacy auditing and checking machine unlearning. (not read: fetch limit)
- [Verifiable Environments Are LEGO Bricks: Recursive Composition for Reasoning Generalization](https://arxiv.org/abs/2606.12373) — Qwen team's RACES framework, which builds new RL tasks by chaining verifiable environments with type-matched inputs and outputs, improving generalisation to unseen benchmarks. (not read: fetch limit)
- [ReVision: Scaling Computer-Use Agents via Temporal Visual Redundancy Reduction](https://arxiv.org/abs/2605.11212) — Microsoft Research trains multimodal agents to drop screenshot patches that repeat across steps while keeping layout, cutting token growth. (not read: fetch limit)
- [Distilling LLM Feedback for Lean Theorem Proving](https://arxiv.org/abs/2605.30861) — Meta FAIR's feedback distillation: a model learns to match its own token distribution when given a stronger model's feedback, keeping more diverse proofs and better pass@k than GRPO, and serving as a good start for later RL. (not read: fetch limit)
- [Decentralized Multi-Agent Systems with Shared Context](https://arxiv.org/abs/2606.10662) — Stanford's DELM replaces the central orchestrator with a shared, verified context and an async task queue, improving cost and results on software-testing and long-context tasks. (not read: fetch limit)

### AI tech releases

- [Claude Fable 5 and Claude Mythos 5](https://www.anthropic.com/news/claude-fable-5-mythos-5) — Anthropic's launch of a generally available Mythos-class model plus a restricted Mythos 5 for selected cybersecurity and infrastructure partners. (not read: fetch limit)
- [Moonshot AI launches Kimi Work](https://www.marktechpost.com/2026/06/12/moonshot-ai-launches-kimi-work-a-local-desktop-agent-reportedly-running-on-kimi-k2-6-with-a-300-sub-agent-agent-swarm/) — Moonshot's desktop agent for work automation, reported to run locally on Kimi K2.6 with swarms of up to 300 sub-agents. (not read: fetch limit)

### AI news

- [SpaceX makes Nasdaq debut after record IPO](https://www.npr.org/2026/06/11/nx-s1-5853199/spacex-is-poised-for-blastoff-with-an-ipo-likely-to-break-records) — SpaceX priced at $135 a share and raised about $75B, the largest IPO ever, at roughly $1.75T, with xAI folded in after an earlier merger. (not read: fetch limit)
- [Bezos's Prometheus raises $12B for an "artificial general engineer"](https://techcrunch.com/2026/06/11/jeff-bezos's-prometheus-raises-12b-to-build-an-artificial-general-engineer-for-the-physical-world/) — Prometheus, led by Jeff Bezos and Vik Bajaj, raised at a $41B valuation to automate design and manufacturing of physical systems. (not read: fetch limit)
- [Mistral reportedly raising €3B at a €20B valuation](https://techcrunch.com/2026/06/12/mistral-is-rumored-to-be-raising-e3b-at-e20-valuation/) — Early talks that would nearly double Mistral's last valuation to fund its compute build-out. (not read: fetch limit)
- [Theker raises $85M for reconfigurable factory robots](https://techcrunch.com/2026/06/11/theker-just-raised-85m-to-build-the-factory-robot-that-doesnt-specialize-in-anything/) — Barcelona startup's record European robotics Series A for robots whose arms and hands swap per task. (not read: fetch limit)
- [Jedify raises $24M to give AI agents business context](https://techcrunch.com/2026/06/10/jedify-raises-24m-to-help-companies-arm-ai-agents-with-context-on-their-business/) — Norwest-led round, with Snowflake as strategic investor, for "context graphs" that feed enterprise agents business knowledge. (not read: fetch limit)
- [Sandstone raises $30M for in-house legal AI](https://www.artificiallawyer.com/2026/06/09/sandstone-raises-30m-for-ai-native-inhouse-teams/) — Lightspeed-led Series A for intake, routing, triage and task automation aimed at corporate legal teams rather than law firms. (not read: fetch limit)
- [OpenAI to acquire Ona](https://openai.com/index/openai-to-acquire-ona) — OpenAI is buying Ona to bring its secure, persistent cloud execution environments into Codex for long-running enterprise agent tasks. (not read: fetch limit)
- [xAI co-founder's River AI](https://techcrunch.com/2026/08/11/general-catalyst-leads-1-1b-round-into-2-month-old-river-ai/) — Igor Babuschkin's startup building personalised agents that users own and control; this later article covers its launch and first big round. (not read: fetch limit)
- [NEURA Robotics announces Series C of up to $1.4B](https://www.businesswire.com/news/home/20260610204575/en/) — Tether-led round, also backed by Nvidia, Amazon, Qualcomm and Bosch, to scale cognitive and humanoid robot production. (not read: fetch limit)
- [Apple unveils Siri AI](https://www.apple.com/newsroom/2026/06/apple-unveils-next-generation-of-apple-intelligence-siri-ai-and-more/) — Rebuilt Siri with personal context, onscreen awareness, world knowledge, a standalone app and wider Visual Intelligence; developer testing now, user beta later. (not read: fetch limit)

## Packages and tools

- [Kimi Work](https://www.kimi.com/en/help/agent/agent-overview) — Moonshot AI's desktop work-automation agent with local execution and sub-agent swarms · area: ai-llm

## Worth learning next

- Read the DELM paper and compare its shared-context queue with an orchestrator-worker design you would build on Kafka or a job queue.
- Look at how screenshot token cost shapes computer-use agent design (diffing frames, cropping, accessibility trees instead of pixels).

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-877-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ec5d567145df32)
