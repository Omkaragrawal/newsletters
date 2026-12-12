---
title: "The Sequence Radar - Issue #953: Last Week in AI: The Future Has Payment Terms"
source: "TheSequence"
date: 2026-10-18
topic: ai-engineering
tags: [digest, agent-harness, ai-code-review, open-models, ai-research]
link: "https://thesequence.substack.com/p/the-sequence-radar-issue-953-last"
gmail_thread: "1a14eba47506ace3"
---

## Summary

TheSequence's weekly radar pairs a business editorial (AI revenue models, CoreWeave's financing scare, Character.AI's Chapter 11) with a research and releases section that is the useful part for engineers. Several papers treat the agent harness as the thing to optimise: Google's Harness^2 refines harnesses recursively without ground-truth verifiers, Cortex keeps a coding-agent skill or rule only after measured gains, and Microsoft's ActiveSaddler co-evolves the training curriculum. A new secure-code benchmark finds that agents asked only for functionality rarely produce secure code. Releases include Meta's Muse Wonder and open-weight Muse Spark Open, and two "decision models" (Jev 1.14 and Liquid's d1-ultra) that return calibrated probabilities instead of generating tokens.

## Key takeaways

- Secure-code benchmark (450 tasks from 150 real vulnerabilities, 7 languages, 24 CWEs): agents passed 73.6 to 91.3% of tasks functionally, but the best was both functional and secure on only 25.1%. Ask for security explicitly and review for it.
- Cortex's approach to agent skills and rules: harvest replayable tasks from real sessions, add one candidate at a time, keep it only if multi-run sweeps show a net gain with no regression on protected tasks, and prune with the same test. It rejected all 20 placebo and 5 harmful candidates.
- Curriculum matters for harness optimisation: revisiting recurring failure patterns raised Pass@1 by 4.4 points on GAIA2 and 7.5 on Terminal-Bench 2.0 over a fixed scenario order.
- Decision models are becoming a product category: d1-ultra scores yes/no, multiple-choice and scale questions over text and images in one forward pass at $0.042 per million input tokens.
- Muse Wonder is priced at $4/$20 per million input/output tokens with a 1M context; Muse Spark Open (816B total, 42B active) runs on two Mac Studios via MLX and on several hosted providers under a limited-commercial licence.
- Training GUI agents with RL in mocked apps transferred to the real app (28.8% to 48.1% success in one ticketing case).

## Links

### AI research

- [Harness^2: Recursive Agent Harnessing for an Open World](https://arxiv.org/abs/2610.14224) — Google's plug-and-play method that keeps rewriting an agent's execution harness for new open-world tasks without a ground-truth checker, using a Propose-Probe-Compose loop per task and distilling the edits for later tasks. One step lifts GLM-5 and Gemini 3.5 Flash by up to 11.5 points on WorkBuddy-Bench and 11.8 on LAB.
- [Last Secure Code Benchmark: Is the Code You Vibe Secure?](https://arxiv.org/abs/2610.14766) — A 450-task benchmark built from 150 real vulnerabilities that asks coding agents only for working features. Agents pass 73.6% to 91.3% of tasks functionally, but at best about a quarter of the code is both working and secure.
- [Cortex: Measurement-Gated Evolution and Pruning of Coding-Agent Skills and Rules](https://arxiv.org/abs/2610.14216) — Turns developer corrections into replayable tasks and keeps a new skill or rule for a coding agent only if repeated runs show a net gain. Big wins with Claude Haiku 4.5, but small gains with a stronger model and on a real open-source project.
- [ActiveSaddler: Automated Curriculum Learning for Agent Harness Optimization](https://arxiv.org/abs/2610.00906) — Microsoft treats the order of training scenarios for harness optimisation as a curriculum problem, modelling recurring failures as bandit arms. It adds 4.4 points on GAIA2 and 7.5 on Terminal-Bench 2.0 over a fixed order.
- [MAI-Gym: An Open All-in-One Platform for GUI Agent Evaluation and RL Training](https://arxiv.org/abs/2610.20939) — Alibaba's open platform for evaluating and RL-training GUI agents on mobile, desktop and web, with synthesised mock apps. Its 9B model scores 78.4% on MobileWorld, and training on a mock ticketing app lifted success on the real app from 28.8% to 48.1%.
- [3DCodeVerse: Exploring 3D Worlds as Code](https://arxiv.org/abs/2610.22341) — A 2M-program dataset plus a self-checking multi-agent harness that lets coding agents build editable 3D scenes as code instead of using diffusion models. The harness won 90% of human comparisons against Claude Design.

### AI tech releases

- [Muse Wonder](https://research.meta.ai/blog/muse-wonder) — Meta's new frontier models (Muse Wonder and Wonder Full) for agents, coding and long tasks, built around "Active Memory" and "Active Focus" to track what matters and keep going toward a goal.
- [Muse Spark Open](https://research.meta.ai/blog/muse-spark-open) — Meta's open-weight multimodal model, 816B parameters with 42B active and a 1M-token context, aimed at coding and agent work and able to run on two Mac Studios.
- [Jev 1.14](https://typesafe.ai/blog/jev-1-14) — TypeSafe AI's decision-model update with broad small gains (mostly multilingual), plus experimental "danger zone" flags for image inputs, a bounding-box output and longer context that it says are not production-ready.
- [d1-ultra](https://www.liquid.ai/blog/d1-ultra) — Liquid AI's multimodal decision model that returns calibrated probabilities for yes/no, multiple-choice and scale questions in one forward pass. It beats Jev 1.14 and leads the Artificial Analysis Decision Index by 8+ points at $0.042 per million input tokens.

### AI news

- [Saudi national arrested for installing recording device at OpenAI](https://www.justice.gov/opa/pr/saudi-national-arrested-installing-surreptitious-audio-recording-device-openai) — US Justice Department release: an OpenAI engineer is charged with hiding a recording device in an executive conference room TV, with a second device found in his bag.
- [An update on Character.AI](https://blog.character.ai/an-update-on-character-ai/) — Character.AI announces a voluntary Chapter 11 process to sell the company under court supervision, keeping the service running meanwhile and winding it down if no buyer appears.
- [Modal: $1B annualized run rate and Series D](https://modal.com/blog/1-billion-annualized-run-rate-series-d) — Modal passes a $1B run rate and raises $750M at a $15.75B valuation, crediting demand for AI infrastructure such as its Sandboxes product.
- [Prime Intellect acquires Moondream](https://www.primeintellect.ai/blog/moondream) — Moondream's founders join Prime Intellect to lead inference and vision work, and its models and Photon inference engine move into Prime's platform.
- [Albert raises $55M Series B](https://www.albertinvent.com/press-release-post/albert-raises-55m-series-b-to-scale-the-first-chemistry-native-ai) — Albert Invent raises a TCV-led round for its AI operating system for chemistry and materials R&D and claims its chemistry model beats general-purpose AI on scientific queries.
- [Pluto Security raises $42M](https://techcrunch.com/2026/10/13/pluto-security-raises-42m-as-ai-gives-enterprise-security-teams-a-new-headache/) — TechCrunch on a startup that gives security teams visibility into AI tools and agents that employees build; most risks it finds come from non-developers.
- [Cohere and AISLE sign letter of intent](https://cohere.com/blog/cohere-and-aisle-sign-letter-of-intent-to-advance-cyber-resilient-sovereign-ai) — Cohere plans to buy AISLE, which builds autonomous systems that find and fix unknown software vulnerabilities, to start a Cohere Cyber division.
- [Ramp reaches $60 billion valuation](https://www.prnewswire.com/news-releases/ramp-reaches-60-billion-valuation-as-annualized-revenue-tops-2-billion-302909315.html) — Ramp raises $1.85B, reports over $2B annualized revenue and positive cash flow, and highlights new AI products.
- [CoreWeave CEO notes strong backlog in memo](https://www.investing.com/news/stock-market-news/coreweave-ceo-notes-strong-backlog-in-memo-to-reassure-staff-over-market-scrutiny-4949998) — Reuters report on an internal memo saying CoreWeave's backlog covers its debt several times over, as its shares and bonds slid.
- [Anthropic revenue jumps to $16.8 billion in quarter before IPO](https://www.bloomberg.com/news/articles/2026-10-14/anthropic-revenue-jumps-to-16-8-billion-in-quarter-before-ipo) — Per the newsletter, Bloomberg reports Anthropic told IPO investors its Q3 revenue grew 45% to $16.8B and was profitable on an adjusted basis. (not read: paywall)

## Packages and tools

- [Muse Spark Open](https://research.meta.ai/blog/muse-spark-open) — Meta's open-weight 816B (42B active) multimodal model with 1M context, served by several inference providers and on Hugging Face. · area: ai-llm
- [Muse Wonder](https://research.meta.ai/blog/muse-wonder) — Meta's agent-focused frontier models available through the Meta Model API and Muse Code. · area: ai-llm
- [Jev](https://typesafe.ai/blog/jev-1-14) — TypeSafe AI's decision model; 1.14.0 preview improves multilingual support and adds a box output type. · area: ai-llm
- [d1-ultra](https://www.liquid.ai/blog/d1-ultra) — Liquid AI's multimodal decision model returning calibrated probabilities instead of tokens. · area: ai-llm
- [MLX](https://github.com/ml-explore/mlx) — Apple's array framework for machine learning on Apple silicon, used to run Muse Spark Open on Mac Studios. · area: ai-llm
- [Cortex](https://arxiv.org/abs/2610.14216) — Measurement-gated tool that evolves and prunes coding-agent skills and rules. · area: ai-llm
- [MAI-Gym](https://arxiv.org/abs/2610.20939) — Open platform for GUI agent evaluation and online RL across mobile and computer environments. · area: ai-llm
- [Photon](https://www.primeintellect.ai/blog/moondream) — Moondream's inference engine, now part of Prime Intellect's stack. · area: ai-llm

## Worth learning next

- Measuring whether a CLAUDE.md rule or agent skill actually helps, using replayable tasks
- Prompting and review practices for secure code from coding agents (CWE-focused checks)

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-issue-953-last
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a14eba47506ace3)
