---
title: "The Hidden Geometry Behind AI Reasoning"
source: "Artificial Intelligence Made Simple"
date: 2026-07-20
topic: ml-fundamentals
tags: [chain-of-thought, reasoning-models, ai-research, representation-learning, training-data]
link: "https://www.artificialintelligencemadesimple.com/p/the-hidden-geometry-behind-ai-reasoning"
gmail_thread: "19f7ee3c1d8f3e6c"
---

## Summary

Devansh re-shares a 2023 breakdown of the paper "Why think step by step? Reasoning emerges from the locality of experience", framed by newer work on how LLMs arrange concepts internally. The paper trains models on samples from Bayesian networks where each sample only shows a local neighbourhood of variables, then tests whether generating intermediate variables helps estimate relationships between variable pairs never seen together. Chain-of-thought helps only when the training data's local groups reflect the true dependencies; with the wrong local structure, extra steps don't help and estimates collapse towards marginal probabilities. The intro links this to recent research showing prompts can reorganise internal representations and that reasoning looks like a trajectory through representation space.

## Key takeaways

- Step-by-step reasoning helps when training data comes in overlapping local neighbourhoods of strongly related variables: the model chains accurate local inferences to connect variables it never saw together. The intermediate text adds no new information; it lets the model move through what it already knows.
- With locally structured data from the wrong graph, reasoning gives no gain and predictions drift to the marginals, because co-occurring but unrelated variables carry no usable conditional signal.
- Relevant intermediate variables beat irrelevant ones ("negative scaffolds"), and longer traces did not correlate with better accuracy.
- Models trained on local data generated fewer intermediate steps than fully observed training yet did as well or better, hinting that local data can be a more efficient way to train.
- Practical echo from the author's text-to-SQL work: restructuring the data so related pieces sit together often beats a bigger model.
- The experiment design is a model to copy: control conditions (wrong graph, fully observed), variable dropout and held-out pairs isolate exactly what drives the effect.

## Links

### Recent work on LLM geometry

- [In-Context Learning of Representations](https://arxiv.org/abs/2501.00070) — Shows that examples in a prompt can reorganise a model's internal representations around a newly defined graph structure. (not read: fetch limit)
- [Fluid Representations in Reasoning Models](https://arxiv.org/abs/2602.04843) — Finds internal representations become more abstract and closer to the task's true structure as a reasoning trace goes on. (not read: fetch limit)
- [Reasoning as a trajectory through representation space](https://arxiv.org/abs/2604.05655) — Models reasoning as a path in representation space where correct and incorrect solutions travel together before separating. (not read: fetch limit)
- [Latent-Space-Reasoning](https://github.com/dl1683/Latent-Space-Reasoning/tree/main) — The author's own repo of latent-space reasoning experiments that motivated revisiting this piece. (not read: fetch limit)
- [How to Teach LLMs to Reason for 50 Cents](https://www.artificialintelligencemadesimple.com/p/how-to-teach-llms-to-reason-for-50) — Related earlier article from the same newsletter on cheap reasoning training. (not read: fetch limit)

### The breakdown

- [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903) — The original CoT paper: prompting for intermediate steps improves arithmetic, commonsense and symbolic reasoning across three large models. (not read: fetch limit)
- [Why think step by step? Reasoning emerges from the locality of experience](https://arxiv.org/abs/2304.03843) — The paper broken down here: reasoning helps when training data is locally structured around strong dependencies. (not read: fetch limit)
- [How did Google researchers beat ImageNet](https://artificialintelligencemadesimple.substack.com/p/how-did-google-researchers-beat-imagenet) — Earlier breakdown cited for the point that dropout can improve generalisation. (not read: fetch limit)
- [How to Learn and Master Skills](https://codinginterviewsmadesimple.substack.com/p/how-to-learn-and-master-skills-storytime) — The author's piece on the chess-master memory experiment: experts recall real board positions far better than novices but not random ones, so expertise is pattern matching. (not read: fetch limit)

## Worth learning next

- Bayesian networks and d-separation basics, to read reasoning papers like this one.
- How chain-of-thought and reasoning traces change cost and latency for an LLM feature in a backend.
- Structuring retrieval context so related facts sit together (a practical RAG analogue of "locality").

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/the-hidden-geometry-behind-ai-reasoning
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f7ee3c1d8f3e6c)
