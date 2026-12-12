---
title: "Latent Reasoning vs. Chain-of-Thought: How Models Think and Learn New Tasks"
source: "LLMs Research"
date: 2026-10-29
topic: ml-fundamentals
tags: [chain-of-thought, looped-models, test-time-compute, reasoning-models, kv-cache]
link: "https://llmsresearch.substack.com/p/latent-reasoning-vs-chain-of-thought"
gmail_thread: "1a18790624fedf89"
---

## Summary

The article compares reasoning approaches along two axes: how a model acquires task information (in-context examples, recurrent memory, or gradient-based adaptation) and where intermediate computation happens (language tokens, learned abstract tokens, or continuous hidden states). Verbal chain-of-thought ties reasoning to generated tokens, which costs time, compute and KV-cache memory as traces grow. It walks through Coconut, Abstract-CoT, latent communication, looped/recurrent-depth models and HRM/TRM, then describes Pathway's BDH-CQ. BDH-CQ writes demonstrations into a recurrent memory and solves queries in a separate continuous workspace with fixed weights.

## Key takeaways

- Chain-of-thought gives a token scratchpad, but longer traces mean more decoding, a bigger KV cache and context used up by intermediate steps.
- Coconut feeds the last hidden state back as the next input embedding, trained with a curriculum that replaces verbal steps; it can keep several candidate paths in one state.
- Abstract-CoT compresses reasoning into learned discrete tokens (up to 11.6x fewer reasoning tokens); latent-communication methods pass embeddings or caches between agents instead of text.
- Looped/recurrent-depth models reuse one block repeatedly for more effective depth, giving a dial for inference-time compute.
- HRM/TRM refine latent states recursively, but their ARC pipelines adapt to each new task with gradient updates; BDH-CQ adapts through recurrent memory with no weight updates or task IDs.
- A 150M-parameter BDH-CQ reached 29.5% pass@2 on public ARC-AGI-1 at about $0.0007 per task, with accuracy rising as latent "effort" increases (21% to 29.5%); it is a cost-efficiency result, not an accuracy lead.

## Links

- [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) — The GPT-3 paper: a 175B-parameter autoregressive model that picks up new tasks from a few in-prompt examples, showing that scale alone strongly improves few-shot performance without fine-tuning.
- [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903) — Adding worked examples with intermediate steps to the prompt markedly improves arithmetic, commonsense and symbolic reasoning; a 540B model hit state of the art on GSM8K with eight examples.
- [BDH-CQ: In-Context Learning with Recurrent Latent Reasoning](https://arxiv.org/pdf/2608.09888) — Pathway's 150M-parameter model writes demonstrations into recurrent memory at inference time and solves queries by iterating in latent space; it reports 29.5% pass@2 on public ARC-AGI-1 at about $0.0007 per task, framed as a cost-efficiency result.
- [Coconut: Training Large Language Models to Reason in a Continuous Latent Space](https://arxiv.org/abs/2412.06769) — Feeds the model's last hidden state back as the next input instead of decoding a word, which lets it keep several candidate next steps at once and beat verbal chain-of-thought on planning-heavy logic tasks.
- [Full-bandwidth Transformer](https://arxiv.org/abs/2608.08888) — Feeds the previous step's top-layer hidden state back alongside the sampled token while keeping the standard architecture and KV cache; 1B models match standard ones trained on about 1.5x more tokens at negligible decoding cost.
- [Abstract Chain-of-Thought](https://arxiv.org/abs/2604.22709) — A post-training method that has the model reason through a short sequence of tokens from a reserved abstract vocabulary, cutting reasoning tokens by up to 11.6x with comparable accuracy across model families.
- [Latent communication in LLM multi-agent systems (survey)](https://arxiv.org/abs/2606.05711) — Surveys agents that exchange embeddings, hidden states or KV caches instead of text, and sorts 18 methods by what is shared, how layers are aligned and how the information is fused.
- [Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach](https://arxiv.org/abs/2502.05171) — A 3.5B model that runs a recurrent block repeatedly over its hidden state, adding inference compute without extra tokens and approaching the reasoning performance of much larger models.
- [Reasoning with Latent Thoughts: On the Power of Looped Transformers](https://arxiv.org/abs/2502.17416) — Shows that a small stack of layers looped many times can nearly match a much deeper model on reasoning tasks, because the loops act like implicit chain-of-thought steps.
- [Hierarchical Reasoning Model](https://arxiv.org/abs/2506.21734) — A 27M-parameter recurrent model with a slow planning module and a fast detail module that, trained on about 1,000 samples, nearly solves hard Sudoku and maze tasks and does well on ARC.
- [Less is More: Recursive Reasoning with Tiny Networks](https://arxiv.org/abs/2510.04871) — The Tiny Recursive Model simplifies HRM to one small two-layer network (about 7M parameters) and reports 45% on ARC-AGI-1 and 8% on ARC-AGI-2.
- [The Dragon Hatchling (BDH)](https://arxiv.org/abs/2509.26507) — A brain-inspired architecture of locally interacting neurons with Hebbian-style working memory that performs about like GPT-2 at equal size and data while being more interpretable; it is the base for BDH-CQ.
- [BDH-CQ paper, section 3: the two states](https://arxiv.org/html/2608.09888v1#S3) — The part of the paper describing the separate recurrent memory (filled from demonstrations) and continuous workspace (used to solve the query). (summary from the article)
- [BDH-CQ paper, section 7: latent reasoning effort](https://arxiv.org/html/2608.09888v1#S7) — The section on varying how much latent reasoning the model uses at inference, where accuracy rises with more effort. (summary from the article)
- [BDH-CQ paper, section 5: inference cost](https://arxiv.org/html/2608.09888v1#S5) — The section where the authors report the computed per-task inference cost behind the cost-efficiency claim. (summary from the article)
- [BDH interpretability and scaling explainer](https://pathway.com/research/bdh-explainer/bdh-interpretability-scaling#_36-scaling-beyond-1b-parameters) — Pathway's explainer page, cited for early BDH pretraining experiments spanning 1B to 600B parameters. (summary from the article)
- [BDH-CQ paper, section 9: future systems](https://arxiv.org/html/2608.09888v1#S9) — The paper's closing discussion of where future BDH-based systems could go. (summary from the article)

## Worth learning next

- How test-time compute scaling works in reasoning LLMs, and its effect on serving cost and latency.
- KV-cache memory growth in transformers and why long reasoning traces stress inference infrastructure.

## Source

- Issue on the web: https://llmsresearch.substack.com/p/latent-reasoning-vs-chain-of-thought
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a18790624fedf89)
