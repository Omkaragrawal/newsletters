---
title: "AI is Hitting a Measurement Wall"
source: "Artificial Intelligence Made Simple"
date: 2026-01-17
topic: ml-fundamentals
tags: [evaluation, benchmarks, quantization, hardware, research-papers, agent-memory]
link: "https://www.artificialintelligencemadesimple.com/p/ai-is-hitting-a-measurement-wall"
gmail_thread: "19bcbc3a5473038c"
---

## Summary

Devansh reads Ian Todd's BioSystems paper "The Limits of Falsifiability" with AI in mind and argues that our evaluation stack (benchmarks, RLHF on rated outputs, circuit-style interpretability) collapses high-dimensional systems into yes/no measurements that throw most of the information away. Biology, working near the Landauer limit of energy per bit erased, computes with sub-threshold signals that ride on noise (stochastic resonance) instead of snapping clean bits like GPUs. He maps this onto LLMs: token sampling is a "measurement collapse" of the model's internal state, which he uses to explain why heavy quantization works, why dropout helps, why "emergent" abilities may be a metric artefact and why polysemantic neurons exist. The proposed directions are thermodynamic hardware (analog, neuromorphic, photonic), multi-dimensional and process-based evaluation, and memory as state change rather than retrieval. It is an opinion and synthesis piece, not new experimental results.

## Key takeaways

- A single benchmark score is a lossy projection: 100 components with 10 states each need about 332 bits to specify, and one yes/no test captures 1 bit (about 0.3%); two models with the same score can have very different capability structure.
- Prefer capability profiles over leaderboard numbers: multi-dimensional evals, process-based checks (how it got there), behavioural fingerprinting and probing where a skill breaks under perturbation.
- The Landauer limit is about 3×10⁻²¹ J per erased bit at body temperature, and ATP releases only about 17× that, so biology cannot afford GPU-style bit flipping; an H100 draws ~700 W against the brain's ~20 W.
- Evidence that precision is overpaid: 4-bit (and often 2-bit) quantization keeps most capability and ternary-weight models (BitNet) perform comparably, so the metric to watch shifts from FLOPS to joules per operation.
- Current "memory" (RAG, stuffed history, agent notes) is lookup, not state change; long-horizon agent failures may come from forcing explicit retrieval where persistent internal state would be needed.
- Forcing step-by-step externalisation can hurt some answers; chain of thought helps linear logic but may corrupt intuitive leaps.

## Links

- [The Limits of Falsifiability (BioSystems)](https://www.sciencedirect.com/science/article/pii/S0303264725002187) — Ian Todd's paper arguing that binary yes/no measurement destroys the structure of sufficiently complex systems, and that biology computes with signals too weak to measure individually. (not read: from issue text)
- [Spooky action potentials at a distance: ephaptic coupling](https://brain.harvard.edu/hbi_news/spooky-action-potentials-at-a-distance-ephaptic-coupling/) — Harvard Brain Science piece on weak electric fields that shift spike timing across neurons without synapses, near-instantly. (not read: from issue text)
- [How to teach LLMs to reason for cheap](https://www.artificialintelligencemadesimple.com/p/how-to-teach-llms-to-reason-for-50) — The author's earlier post on building a legal-reasoning system cheaply, cited for working with internal representations. (not read: from issue text)
- [How did Google researchers beat ImageNet with 12x fewer resources](https://www.artificialintelligencemadesimple.com/p/how-did-google-researchers-beat-imagenet) — Earlier breakdown of a noise-plus-dropout self-training approach that needed no labels, used here as a stochastic-resonance example. (not read: from issue text)
- [Are Emergent Abilities of Large Language Models a Mirage?](https://www.artificialintelligencemadesimple.com/p/are-emergent-abilities-of-large-language) — Breakdown of the paper showing that "sudden" emergence often disappears under continuous metrics. (not read: from issue text)
- [How AI will change in 2026](https://www.artificialintelligencemadesimple.com/p/how-ai-will-change-in-2026) — The author's piece on the cost of current AI hardware. (not read: from issue text)
- [The GPU monopoly is over](https://www.artificialintelligencemadesimple.com/p/the-gpu-monopoly-is-over-the-new) — Earlier post on alternative hardware such as photonics. (not read: from issue text)
- [The low-tech revolution](https://www.artificialintelligencemadesimple.com/p/the-low-tech-revolution-why-ai-will) — On models shifting from peak intelligence to intelligence per dollar. (not read: from issue text)
- [Why AI hate is your next billion](https://www.artificialintelligencemadesimple.com/p/why-ai-hate-is-your-next-billion) — The author's contrarian investing framework, linked from the memory section. (not read: from issue text)
- [Latent-Space-Reasoning](https://github.com/dl1683/Latent-Space-Reasoning/tree/main) — The author's open research repo on reasoning in models' latent geometry. (not read: from issue text)

## Packages and tools

- [Latent-Space-Reasoning](https://github.com/dl1683/Latent-Space-Reasoning) — Research code for probing and steering models through latent-space geometry. · area: ai-llm
- [BitNet](https://github.com/microsoft/BitNet) — Ternary-weight (1.58-bit) LLM approach cited as evidence that full precision is unnecessary. · area: ai-llm

## Worth learning next

- Designing evals for your own LLM features: rubric-based, multi-dimensional scoring instead of a single pass rate.
- Quantization formats (4-bit, GGUF, ternary) and their real accuracy/latency trade-offs when serving models.
- Agent memory designs beyond RAG: summaries, state stores and fine-tuned adapters.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/ai-is-hitting-a-measurement-wall
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bcbc3a5473038c)
