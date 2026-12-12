---
title: "How to Build Models Without Language, with Logical Intelligence"
source: "ByteByteGo"
date: 2026-10-12
topic: ml-fundamentals
tags: [model-architecture, ai-research, formal-verification, reasoning]
link: "https://blog.bytebytego.com/p/how-to-build-models-without-language"
gmail_thread: "1a130aa4d865b503"
---

## Summary

An interview-based article with Logical Intelligence's founder on energy-based reasoning models (EBRMs) such as Kona, which solved 96.2% of Sudoku puzzles for about $4 of GPU time while a panel of frontier LLMs solved 2% for about $11,000 of API calls. It explains why LLMs struggle with constraint-satisfaction problems, how energy-based models are trained and run, how reasoning happens in a latent space, and where EBRMs fit versus language models.

## Key takeaways

- LLMs struggle on constraint problems because generation is left-to-right (early commitments can't be revised without regenerating) and outputs are discrete (no way to move an answer "slightly closer" to correct).
- An energy-based model learns E(x, y): low energy means the candidate y fits problem x. Training uses a contrastive loss to push correct answers below wrong ones by a margin; wrong answers come from corrupting correct ones or from the model's own partial search.
- Inference starts from noise and follows the energy gradient down until it stops falling, so harder inputs take more steps; Kona averaged ~313 ms per puzzle vs up to 90 s for LLMs.
- Latent reasoning scores every intermediate state (z1..zT) rather than only the final answer, then a small decoder reads out the result.
- Use the rule "can you define correctness precisely?": if yes (Sudoku, formal proofs, planning, chip layout, accounting invariants) an EBRM fits; if correctness is judgment-based (essays, recommendations) use an LLM. A likely split is EBRM for reasoning, LLM as the interface.
- Pipeline is probabilistic search plus exact machine check (e.g. Lean 4 for proofs), looping until the check passes; constraints still have to be written by humans. Models are small (tens to low hundreds of millions of parameters).

## Links

- [What Sudoku Reveals About AI Reasoning Architectures and the Future of Our Economy](https://logicalintelligence.com/blog/energy-based-model-sudoku-demo) — Logical Intelligence's benchmark write-up: its energy-based model Kona solved 96.2% of hard Sudoku puzzles in about 313 ms on average in a public demo, while frontier LLMs such as GPT-5.2 and Claude Opus 4.5 managed a combined 2%.
- [The Art of Knowing](https://logicalintelligence.com/blog/energy-based-ai-vision-the-art-of-knowing/) — The founder explains how academic work on intelligence led to energy-based models that judge whether a state makes sense instead of predicting the next output, arguing that language models are only one kind of intelligence.
- [Energy-Based Models for Reasoning, LLMs for the Interface: Scaling Reasoning with Agentic AI](https://logicalintelligence.com/blog/energy-based-models-for-reasoning) — Logical Intelligence argues that LLM reasoning is limited because token-by-token traces are discrete and scored locally, and proposes energy-based reasoning models that score partial and full traces globally in a continuous space so errors can be found and fixed, leaving LLMs to coordinate and talk to people.
- [A Tutorial on Energy-Based Learning](https://yann.lecun.com/exdb/publis/pdf/lecun-06.pdf) — The classic tutorial from LeCun's group on energy-based models, cited by the article for the idea of learning an energy score over problem-answer pairs and training it with contrastive losses that push correct answers below wrong ones. (not read: failed)
- [WTF is a "Reasoning Energy-Based Model"?! w/ Eve Bodnia of Logical Intelligence](https://www.theneurondaily.com/p/watch-wtf-is-a-reasoning-energy-based-model-w-eve-bodnia-of-logical-intelligence) — The Neuron's podcast episode page, where the founder argues next-word predictors cannot truly reason and presents Kona's Sudoku results at a fraction of the compute.
- [Everyone Is Betting on Bigger LLMs. She's Betting They're Fundamentally Wrong](https://www.generalist.com/p/everyone-is-betting-on-bigger-llms) — The Generalist podcast episode (February 2026) with the Logical Intelligence CEO on why scaling LLMs will not deliver reasoning and why energy-based models like Kona are the alternative, with timestamps and resources.
- [Lean programming language and proof assistant](https://lean-lang.org/) — Home page of Lean, an open-source functional language and proof assistant that compiles to native code and is used to formalise mathematics and verify software by checking every proof step.
- [Aleph Prover Tops Leading Formal Reasoning Benchmarks and Signals What Comes Next for AI](https://logicalintelligence.com/blog/aleph-prover-tops-leading-benchmarks) — Logical Intelligence reports its Aleph Prover leading formal reasoning benchmarks, including 99.4% on PutnamBench, 94% on VeriSoftBench and 100% on the Verina software verification benchmark.

## Packages and tools

- [Lean 4](https://lean-lang.org/) — Functional programming language and proof assistant; in the pipeline it mechanically checks proofs produced by probabilistic search. · area: testing

## Worth learning next

- Constraint solvers and formal verification tools (SAT/SMT, Lean) as checkers for LLM or agent output.
- When to pair an LLM with a deterministic verifier in a backend pipeline.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-to-build-models-without-language
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a130aa4d865b503)
