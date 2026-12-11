---
title: "What Is Machine Unlearning And How It Works"
source: "ByteByteGo"
date: 2026-12-07
topic: ml-fundamentals
tags: [machine-unlearning, privacy, llm-training, evals]
link: "https://blog.bytebytego.com/p/what-is-machine-unlearning-and-how"
---

## Summary

Explains why deleting training data does not make a trained model forget it, and surveys how machine unlearning tries to remove specific training influence without wrecking the model. It covers retraining-based approaches (including SISA), direct parameter edits (gradient ascent, NPO, SCRUB), why LLMs make forgetting especially hard, how to evaluate whether forgetting worked, and how to treat unlearning as part of a data lifecycle.

## Key takeaways

- Training bakes data influence into weights; deleting the source files leaves that influence in place. Motivations: user consent withdrawal, mislabelled data, poisoning, copyright.
- Split data into a forget set and a retain set; the gold standard is a model retrained only on the retain set. Exact unlearning matches that distribution; approximate unlearning gets close.
- SISA (sharded, isolated, sliced, aggregated) trains separate models per shard with checkpoints, so a deletion retrains only one shard from an earlier checkpoint; it must be designed in from the start and costs some accuracy and storage.
- Gradient ascent on the forget set can collapse the model; NPO tapers the forgetting pressure, and SCRUB uses a teacher-student setup to stay close on retained data while diverging on forgotten data.
- In LLMs knowledge appears in many forms (summaries, quotes, reviews), and a refusal is a behaviour change, not proof of removal.
- Evaluate on paraphrases and probability comparisons, retained utility, membership-inference leakage, and whether forgetting survives further fine-tuning (it often doesn't). Benchmarks: TOFU, MUSE.
- Practically, keep lineage from data sources to training runs and model versions; data used only in RAG is removed from the index, caches and saved contexts, not from weights; exclude deleted data from future training sets.

## Worth learning next

- Data lineage and deletion workflows (GDPR/DPDP "right to erasure") across RAG indexes, caches and logs in an LLM product.
- Membership inference attacks and why they matter for fine-tuned models.
