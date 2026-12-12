---
title: "What Is Machine Unlearning And How It Works"
source: "ByteByteGo"
date: 2026-12-07
topic: ml-fundamentals
tags: [machine-unlearning, privacy, llm-training, evals]
link: "https://blog.bytebytego.com/p/what-is-machine-unlearning-and-how"
gmail_thread: "1a2515ae6b61c6f6"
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

## Links

- [Neural networks: Training using backpropagation](https://developers.google.com/machine-learning/crash-course/neural-networks/backpropagation) — Google's ML Crash Course lesson on how backpropagation adjusts weights to reduce loss, plus common training problems such as vanishing or exploding gradients, dead ReLU units, and dropout as a regulariser.
- [Extracting Training Data from Large Language Models](https://arxiv.org/abs/2012.07805) — Carlini and co-authors show that querying GPT-2 can recover hundreds of verbatim training passages, including contact details, code and unique identifiers, and that bigger models leak more.
- [MUSE: Machine Unlearning Six-Way Evaluation for Language Models](https://research.google/pubs/muse-machine-unlearning-six-way-evaluation-for-language-models) — An ICLR 2025 benchmark that scores unlearning methods on six criteria (verbatim and knowledge memorisation, privacy leakage, retained utility, scale and sequential removals); of eight methods tested on 7B models, most reduce memorisation but only one avoids serious privacy leakage and many hurt utility.
- [Machine Unlearning: Solutions and Challenges](https://arxiv.org/pdf/2308.07061) — A survey that sorts unlearning into exact methods such as SISA and approximate methods such as influence functions, re-optimisation and gradient updates, and discusses privacy, the right to be forgotten and open problems.
- [Towards Making Systems Forget with Machine Unlearning](https://www.ieee-security.org/TC/SP2015/papers-archived/6949a463.pdf) — The 2015 IEEE S&P paper by Cao and Yang that coined the idea: rewrite learning algorithms as a small number of summations so deleting a sample only updates those sums instead of retraining.
- [Who's Harry Potter? Approximate Unlearning in LLMs](https://arxiv.org/html/2310.02238v2) — Microsoft researchers fine-tune Llama2-7b on alternative next-token labels built from a reinforced model and generic substitutes for Harry Potter terms; in about an hour of fine-tuning the model largely stops recalling the books while benchmark scores stay close to the original.

## Worth learning next

- Data lineage and deletion workflows (GDPR/DPDP "right to erasure") across RAG indexes, caches and logs in an LLM product.
- Membership inference attacks and why they matter for fine-tuned models.

## Source

- Issue on the web: https://blog.bytebytego.com/p/what-is-machine-unlearning-and-how
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2515ae6b61c6f6)
