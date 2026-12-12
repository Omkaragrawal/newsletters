---
title: "The 80/20 of AI Concepts"
source: "System Design One"
date: 2026-10-22
topic: ml-fundamentals
tags: [llm-fundamentals, mixture-of-experts, inference-serving, llm-as-judge, dpo, distillation]
link: "https://newsletter.systemdesign.one/p/advanced-ai-concepts-software-engineers"
gmail_thread: "1a163f15c409ae10"
---

## Summary

Neo Kim's continuation of a series explaining core AI concepts for software engineers (#194, concepts 35 onward). Each concept gets a plain explanation, an analogy, a common mistake and why it matters. The free part covers mixture-of-experts, LLM serving and inference engines, synthetic data and self-instruction, LLM-as-a-judge, direct preference optimization, knowledge distillation, and temperature and sampling; later concepts (gradient descent, backprop, scaling laws, alignment, guardrails) are for paid subscribers.

## Key takeaways

- Sparse MoE: a learned router sends each token to a few experts (e.g. 2 of 8). It cuts compute per token but not memory, since all expert weights must still be loaded; experts are not neat subject specialists.
- Serving is more than the inference engine: scheduling many concurrent requests within memory limits decides latency and failures, so load test with realistic volumes and output lengths, not one request.
- Synthetic data needs filtering for wrong, repetitive or unrealistic examples; volume is not quality, and generating examples does not change weights until a separate training step.
- LLM-as-a-judge: give explicit criteria, calibrate against human reviews, and swap answer order in pairwise comparisons to detect position bias; judges also favour longer answers.
- DPO trains directly on preferred vs rejected response pairs without a separate reward model; preference labels must reward accuracy and policy compliance, not just pleasant tone.
- Distillation trains a smaller student on a teacher's outputs (optionally its full probability distribution); the student inherits the teacher's errors and only the skills it was trained on.
- Temperature reshapes token probabilities and sampling draws from them; it is not a quality knob, so tune it per task (varied for naming, low for extraction).

## Links

- [The 80/20 of AI Concepts](https://newsletter.systemdesign.one/p/advanced-ai-concepts-software-engineers) — The article itself, whose free part has no outbound references: it explains mixture-of-experts, LLM serving, synthetic data, LLM-as-a-judge, DPO, distillation and temperature and sampling, each with an analogy, a common mistake and why it matters. Footnotes and the remaining concepts are for paid subscribers.

## Worth learning next

- Building a small LLM-as-judge eval harness for a backend feature, with order-swapping and a human-labelled calibration set.
- How vLLM schedules concurrent requests (continuous batching, KV cache paging).

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/advanced-ai-concepts-software-engineers
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a163f15c409ae10)
