---
title: "How Rubric-Based Rewards Could Push AI Beyond Math and Code [Guest]"
source: "Artificial Intelligence Made Simple"
date: 2026-07-22
topic: ml-fundamentals
tags: [reward-models, evaluation-rubrics, reinforcement-learning, llm-as-judge, reward-hacking, post-training]
link: "https://www.artificialintelligencemadesimple.com/p/how-rubric-based-rewards-could-push"
gmail_thread: "19f87b916ab23447"
---

## Summary

A guest survey by Cameron R. Wolfe on "rubrics as rewards": using detailed, per-prompt checklists scored by an LLM judge as the reward signal for reinforcement learning, so RL can work in non-verifiable domains like medicine, science, writing and deep research. It starts from LLM-as-a-judge (scoring setups and biases), contrasts RLHF reward models with RL from verifiable rewards, then walks through five papers: Rubrics as Rewards, Rubric Anchors (Rubicon), OpenRubrics (Rubric-RM), DR Tulu (evolving, search-grounded rubrics) and Rubric-ARM (jointly trained rubric generator and judge), with shorter notes on checklist feedback, rule-based rewards and others.

## Key takeaways

- RLVR works because deterministic checks (unit tests, exact answers) are hard to game, which also confines it to math and code; rubrics decompose "good" into self-contained, weighted criteria an LLM judge can check, a middle ground between binary verifiers and one coarse preference label.
- LLM judges have known biases: position, verbosity, self-enhancement, capability (can't judge what it can't solve) and score distribution (lots of 3s on a 1-5 scale). Mitigate with position swapping and multiple samples, reference answers, juries of judges and calibration against human labels; ask for a step-by-step explanation before the score.
- In Rubrics as Rewards, 7 to 20 prompt-specific criteria generated from an expert reference answer beat generic Likert judging, and implicit aggregation (the judge weighs all criteria at once) slightly beat a weighted sum; rubrics without references or generic rubrics did poorly. Category weights used: essential 1.0, pitfall 0.9, important 0.7, optional 0.3.
- Simple weighted averages miss interactions; Rubicon adds vetoes (failing a critical criterion zeroes the reward), saturation (diminishing returns on one dimension) and targeted shaping. Training all rubric types together caused a "seesaw" (instruction-following up, creativity down), so it trains in stages; about 5K samples lifted a 30B MoE model 5.2% on writing and EQ benchmarks.
- Reward hacking is the main risk: Rubicon inspects abnormally high-reward rollouts, builds a taxonomy of hacks and adds anti-hack rubrics; DR Tulu adds "negative rubrics" generated from the current policy's bad habits.
- DR Tulu's evolving rubrics are grounded in web search, kept in a per-prompt buffer, and pruned when they show zero reward variance across a GRPO group (no discriminative value); the 8B agent cost $0.0019 per query versus $1.80 for OpenAI deep research on ScholarQA.
- Systems tricks for agentic RL rollouts: one-step asynchronous training, sending tool calls immediately and parking the request while other generations continue, and sample packing for highly variable output lengths.
- Rubric-ARM alternates RL between judge and rubric generator; training the judge first matters (the reverse order lost 2.4% accuracy), and a format reward for the judge added 2.2%.

## Links

- [Rubrics as Rewards: Reinforcement Learning Beyond Verifiable Domains (arXiv 2507.17746)](https://arxiv.org/abs/2507.17746) — Instance-specific, reference-grounded rubrics as on-policy RL rewards in medicine and science, released with RaR-Medicine and RaR-Science datasets. (not read: fetch limit)
- [Reinforcement Learning with Rubric Anchors (arXiv 2508.12790)](https://arxiv.org/abs/2508.12790) — The Rubicon framework: ~10K curated rubrics, advanced aggregation, staged curriculum and anti-reward-hacking rubrics. (not read: fetch limit)
- [OpenRubrics (arXiv 2510.07743)](https://arxiv.org/abs/2510.07743) — Contrastive rubric generation from preference pairs plus filtering by label consistency, used to train a rubric generator and the Rubric-RM reward model. (not read: fetch limit)
- [DR Tulu: Reinforcement Learning with Evolving Rubrics for Deep Research (arXiv 2511.19399)](https://arxiv.org/abs/2511.19399) — Ai2's fully open 8B deep research agent trained with search-grounded rubrics that evolve with the policy. (not read: fetch limit)
- [Alternating RL for Rubric-Based Reward Modeling (arXiv 2602.01511)](https://arxiv.org/abs/2602.01511) — Rubric-ARM, jointly optimising a rubric generator and judge from preference feedback with alternating updates. (not read: fetch limit)
- [A Unified Pairwise Framework for RLHF (arXiv 2504.04950)](https://arxiv.org/abs/2504.04950) — Pairwise RL approach used to turn judge comparisons against a greedy baseline into online rewards. (not read: fetch limit)
- [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena (arXiv 2306.05685)](https://arxiv.org/abs/2306.05685) — The study establishing LLM judges and cataloguing their biases. (not read: fetch limit)
- [Checklists Are Better Than Reward Models (arXiv 2507.18624)](https://arxiv.org/abs/2507.18624) — RL from checklist feedback with instruction-specific yes/no items. (not read: fetch limit)
- [Rule Based Rewards for Language Model Safety (arXiv 2411.01111)](https://arxiv.org/abs/2411.01111) — An LLM grades responses against explicit safety rules instead of collecting preference data. (not read: fetch limit)
- [RLAC: RL with Adversarial Critic (arXiv 2511.01758)](https://arxiv.org/abs/2511.01758) — A critic proposes failure criteria and a validator checks them, producing preference pairs for DPO. (not read: fetch limit)
- [Auto-Rubric (arXiv 2510.17314)](https://arxiv.org/abs/2510.17314) — Training-free extraction of general rubrics from a small amount of preference data. (not read: fetch limit)
- [Constitutional AI (arXiv 2212.08073)](https://arxiv.org/abs/2212.08073) — Deriving supervision directly from a written set of principles. (not read: fetch limit)
- [Deliberative Alignment (arXiv 2412.16339)](https://arxiv.org/abs/2412.16339) — Reasoning models trained to reason over safety specifications. (not read: fetch limit)
- [G-Eval (arXiv 2303.16634)](https://arxiv.org/abs/2303.16634) — Per-criterion, step-by-step LLM evaluation with better human alignment. (not read: fetch limit)
- [HealthBench (arXiv 2505.08775)](https://arxiv.org/abs/2505.08775) — Medical benchmark scored against physician-written, conversation-specific rubrics. (not read: fetch limit)

## Packages and tools

- [GRPO](https://arxiv.org/abs/2402.03300) — Group-relative policy optimisation, the RL optimiser used across these papers. · area: ai-llm
- [Qwen3](https://github.com/QwenLM/Qwen3) — Open base models (4B, 8B, 30B-A3B) used for Rubric-RM, DR Tulu, Rubicon and Rubric-ARM. · area: ai-llm

## Worth learning next

- Write a weighted, per-prompt rubric for one LLM feature you'd ship and use it as an eval with an LLM judge, swapping response order to check position bias.
- GRPO and DPO mechanics, and why neural reward models are easier to hack than verifiers.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/how-rubric-based-rewards-could-push
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f87b916ab23447)
