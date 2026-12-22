---
title: "How To Make A Stronger Model By Stitching Together Multiple Models"
source: "ByteByteGo"
date: 2026-12-22
topic: ml-fundamentals
tags: [model-merging, fine-tuning, open-weight-models, llm-fundamentals]
link: "https://blog.bytebytego.com/p/how-to-make-a-stronger-model-by-stitching"
gmail_thread: "1a29e9a13eec07f1"
---

## Summary

An explainer on model merging: building a new LLM by combining the weights or layers of existing checkpoints without another training run. It explains why merges work best between models fine-tuned from the same base (their changes can be expressed as task vectors), then walks through linear averaging and why it cancels or dilutes updates, SLERP's curved interpolation, TIES (trim, elect sign, merge), DARE (drop and rescale deltas), and frankenmerging, which stacks whole blocks from different checkpoints. The constant message is that merge percentages don't map to abilities and only evaluation tells you if a merge worked.

## Key takeaways

- Merge models that share a base checkpoint and architecture: then each model is base plus a task vector (fine-tuning delta), and merging becomes a decision about how to combine deltas; independently trained networks with matching shapes can still arrange features differently, so position-wise averaging mixes unrelated parts.
- A merged model costs the same to serve as one source model (two 7B models still give about 7B parameters), unlike an ensemble that runs several models; you need the weights, so API-only models can't be merged.
- Linear averaging cancels opposing updates (+0.04 and −0.04 become 0) and halves one-sided ones; a 70-30 merge does not mean 70% of one model's skill.
- TIES keeps only the largest deltas per model, picks a sign per parameter by total magnitude, and averages only agreeing updates: +0.06, +0.04, −0.08 gives +0.05 instead of about +0.007.
- DARE randomly drops most deltas (even 90 to 99%) and rescales survivors, preserving the expected value; it doesn't shrink the model or its inference cost, and results should be checked across random seeds.
- Frankenmerging copies whole transformer blocks from different checkpoints; matching dimensions don't guarantee the incoming representations are what a transplanted block expects, and embeddings, tokenizer and output layers must still be coherent.

## Links

- [How To Make A Stronger Model By Stitching Together Multiple Models](https://blog.bytebytego.com/p/how-to-make-a-stronger-model-by-stitching) — The post itself, read in full from the email.
- [Model soups: averaging weights of multiple fine-tuned models improves accuracy without increasing inference time](https://arxiv.org/abs/2203.05482) — The paper showing that averaging fine-tuned models in a shared low-loss region can beat the individual models. (not read: from issue text)
- [Evolutionary optimization of model merging recipes](https://arxiv.org/abs/2403.13187) — Research on searching merge configurations automatically with evolutionary methods. (not read: from issue text)
- [Editing models with task arithmetic](https://arxiv.org/abs/2212.04089) — The paper that introduced task vectors (fine-tuned minus base weights) that can be added or subtracted. (not read: from issue text)
- [Language models are Super Mario: absorbing abilities from homologous models as a free lunch](https://arxiv.org/abs/2311.03099) — The DARE paper: most fine-tuning deltas can be dropped and the rest rescaled with little loss. (not read: from issue text)

## Worth learning next

- Try a small merge of two open-weight fine-tunes with a merging toolkit and evaluate both source models and the merge on the same task set
- LoRA adapters vs full fine-tunes, and how task vectors relate to adapter weights

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-to-make-a-stronger-model-by-stitching
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29e9a13eec07f1)
