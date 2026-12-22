---
title: "14 Research Papers Every AI Engineer Should Read"
source: "AI Engineering Insider"
date: 2026-09-22
topic: ml-fundamentals
tags: [research-papers, transformers, fine-tuning, rag, generative-models]
link: "https://aiengineeringinsider.substack.com/p/14-research-papers-every-ai-engineer"
gmail_thread: "1a0c7e2bdf58d6fd"
---

## Summary

A reading list of foundational papers behind today's AI stack, each with the concepts to take from it: the Transformer, LoRA and adapters, ViT, GANs, BERT, DDPM, RAG, Switch Transformers (MoE), InstructGPT/RLHF, LLaMA, RoPE and the VAE. The author admits item 13 repeats InstructGPT, so there are 13 distinct papers. It groups them by the systems they enabled and suggests a five-question method for reading each one. A consulting-call promo is left out.

## Key takeaways

- Read papers by lineage: Transformer foundations (Attention, BERT, RoPE, LLaMA), efficient adaptation (adapters, LoRA), knowledge augmentation (RAG), vision (ViT), generative families (GAN, diffusion, VAE), scaling (MoE) and alignment (RLHF).
- For each paper answer: what problem it solved, what came before, the core idea, what changed, and where the idea shows up in today's systems.
- LoRA learns low-rank updates to selected weight matrices, giving small adapters and lower GPU memory than full fine-tuning; adapters (Houlsby) freeze the base model and insert small trainable modules.
- The original RAG paper combined parametric memory (the model) with non-parametric memory (a dense vector index and neural retriever).
- Pick one paper a week, read abstract, architecture, experiments and limitations, then implement the core idea yourself.

## Links

- [Attention Is All You Need (Vaswani et al., 2017)](https://arxiv.org/abs/1706.03762) — Introduced the Transformer, replacing recurrence with self-attention (not read: from issue text).
- [LoRA (Hu et al., 2021)](https://arxiv.org/abs/2106.09685) — Low-rank adaptation for parameter-efficient fine-tuning (not read: from issue text).
- [Parameter-Efficient Transfer Learning for NLP (Houlsby et al., 2019)](https://arxiv.org/abs/1902.00751) — Adapter modules on a frozen pretrained model (not read: from issue text).
- [An Image Is Worth 16x16 Words (Dosovitskiy et al., 2020)](https://arxiv.org/abs/2010.11929) — Vision Transformer treating image patches as tokens (not read: from issue text).
- [Generative Adversarial Nets (Goodfellow et al., 2014)](https://arxiv.org/abs/1406.2661) — Generator vs discriminator trained adversarially (not read: from issue text).
- [BERT (Devlin et al., 2018)](https://arxiv.org/abs/1810.04805) — Bidirectional encoder pretraining with masked language modelling (not read: from issue text).
- [Denoising Diffusion Probabilistic Models (Ho et al., 2020)](https://arxiv.org/abs/2006.11239) — Learning to reverse a gradual noising process (not read: from issue text).
- [Retrieval-Augmented Generation (Lewis et al., 2020)](https://arxiv.org/abs/2005.11401) — Retrieval from an external index combined with a seq2seq generator (not read: from issue text).
- [Switch Transformers (Fedus et al., 2021)](https://arxiv.org/abs/2101.03961) — Sparse mixture-of-experts routing to scale parameters cheaply (not read: from issue text).
- [Training Language Models to Follow Instructions with Human Feedback (Ouyang et al., 2022)](https://arxiv.org/abs/2203.02155) — InstructGPT: SFT plus preference-based RLHF (not read: from issue text).
- [LLaMA (Touvron et al., 2023)](https://arxiv.org/abs/2302.13971) — 7B-65B foundation models trained on public data (not read: from issue text).
- [RoFormer (Su et al., 2021)](https://arxiv.org/abs/2104.09864) — Rotary position embedding for relative positions in attention (not read: from issue text).
- [Auto-Encoding Variational Bayes (Kingma and Welling, 2013)](https://arxiv.org/abs/1312.6114) — The VAE and the reparameterisation trick (not read: from issue text).

## Worth learning next

- Implement scaled dot-product attention and a LoRA layer from scratch in a notebook.
- Re-read the RAG paper alongside how your own retrieval pipeline differs from it.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/14-research-papers-every-ai-engineer
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0c7e2bdf58d6fd)
