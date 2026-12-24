---
title: "How to Use Reasoning Models Properly"
source: "Artificial Intelligence Made Simple"
date: 2026-04-03
topic: llm-usage
tags: [reasoning-models, prompting, chain-of-thought, system-prompts, llm-cost]
link: "https://www.artificialintelligencemadesimple.com/p/how-to-use-reasoning-models-properly"
gmail_thread: "19d51c80790ea763"
---

## Summary

Devansh argues that 2023-era prompting habits (think step by step, few-shot examples, long persona system prompts) now waste money and often hurt answers on reasoning models. The model's "thinking" is RL-trained search over its solution space, so a prompt should define where to search, tightly and specifically, not how to search. The piece gives before/after prompts for strategy, debugging, contract review and research, a decomposition recipe, eight rules, and an appendix on why RL is "search compression" rather than new capability.

## Key takeaways

- Drop chain-of-thought on reasoning models: Wharton's test of 198 PhD-level questions found it bought only 2.9 to 3.1% accuracy for 20 to 80% more latency (and -3.3% on Gemini 2.5 Flash); reasoning mode cut pattern-recognition accuracy by up to 36.3% in "Mind Your Step".
- Constrain the search space, not the procedure: give concrete numbers, the failing case and the decision to inform ("input [1,2,3,4] should return 2.5 but returns 2"), and never prescribe "first do X, then Y".
- Quality follows an inverted U: on easy tasks reasoning models overthink past a correct early answer, medium tasks are the sweet spot, and on very hard tasks they give up with short confident wrong answers. If a sharp person would answer without scratch paper, use a non-reasoning model.
- Cascade failure is the costly bug: a misread at token 200 propagates through 12,000 tokens; front-load the key constraint, split entangled asks into sequential prompts with review, and restart the conversation rather than correcting a derailed one.
- Keep system prompts to a few non-conflicting output constraints ("Respond with specific numbers and evidence. State uncertainty. Active voice."); conflicting rules like "be concise" plus "be thorough" are paid for in thinking tokens on every query.
- Reasoning traces are for debugging interpretation, not verifying answers: models hide shortcut use 61 to 75% of the time and unfaithful traces run longer; filler words make up 27 to 51% of trace length with no accuracy loss when removed.
- Route by cost: reasoning output can make a $0.01 query cost $0.30 to $0.70; do analysis with a reasoning model and formatting (JSON, tables) with a standard one, and use deterministic code first when it can solve the task.

## Links

- [Prompting Science Report 2: The Decreasing Value of Chain of Thought in Prompting](https://gail.wharton.upenn.edu/research-and-insights/tech-report-chain-of-thought/) — Wharton Generative AI Labs' test showing chain-of-thought adds little accuracy and a lot of latency on reasoning models. (not read: fetch limit)
- [Mind Your Step (by Step): Chain-of-Thought can Reduce Performance on Tasks where Thinking Makes Humans Worse](https://arxiv.org/abs/2410.21333) — Paper showing deliberate reasoning lowers accuracy on tasks like implicit pattern learning where verbal thinking also hurts humans. (not read: fetch limit)
- [The Illusion of Thinking](https://machinelearning.apple.com/research/illusion-of-thinking) — Apple's study on controllable puzzles finding three complexity regimes and an accuracy collapse where reasoning effort drops on the hardest problems. (not read: fetch limit)
- [Reasoning models don't always say what they think](https://www.anthropic.com/research/reasoning-models-dont-say-think) — Anthropic's faithfulness study showing models often use hints without mentioning them in their chain of thought. (not read: fetch limit)
- DeepSeek-R1 (R1-Zero trained with pure RL: AIME pass@1 from 15.6% to 71.0%), the NeurIPS 2025 RL-as-search-compression work, the 1.5B distilled model trained for $42, Sea AI Lab's "no aha moment" finding, OptimalThinkingBench (about 30% better and 43% cheaper by picking less-overthought outputs), "Think Deep, Not Just Long", the DETAIL specificity study, Wei et al. and Kojima et al. on chain-of-thought, and OpenAI, Anthropic and DeepSeek prompting docs are linked only through tracking redirects. (not read: fetch limit)

## Worth learning next

- A model router in your backend: classify requests and send only medium-complexity analysis to reasoning models.
- Rewriting your production system prompts as short output constraints and measuring the token savings.
- Separating "analyse" and "format to JSON" into two calls for structured-output reliability.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/how-to-use-reasoning-models-properly
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d51c80790ea763)
