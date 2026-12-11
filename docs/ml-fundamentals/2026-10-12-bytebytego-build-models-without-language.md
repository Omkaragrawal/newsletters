---
title: "How to Build Models Without Language, with Logical Intelligence"
source: "ByteByteGo"
date: 2026-10-12
topic: ml-fundamentals
tags: [model-architecture, ai-research, formal-verification, reasoning]
link: "https://blog.bytebytego.com/p/how-to-build-models-without-language"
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

## Worth learning next

- Constraint solvers and formal verification tools (SAT/SMT, Lean) as checkers for LLM or agent output.
- When to pair an LLM with a deterministic verifier in a backend pipeline.
