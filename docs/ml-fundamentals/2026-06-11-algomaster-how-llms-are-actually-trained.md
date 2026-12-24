---
title: "How LLMs are Actually Trained"
source: "AlgoMaster"
date: 2026-06-11
topic: ml-fundamentals
tags: [llm-training, pretraining, post-training, rlhf, dpo, reinforcement-learning]
link: "https://blog.algomaster.io/p/how-llms-are-actually-trained"
gmail_thread: "19eb504d74c8c1c7"
---

## Summary

A lesson in AlgoMaster's LLM series on the stages that turn a raw Transformer into an assistant. The stages are pretraining on trillions of filtered web tokens, mid-training on high-quality domain data, and post-training with SFT, preference alignment and RL for reasoning. It uses the Dolma 3 pipeline behind AllenAI's Olmo 3 as a worked example of building a pretraining set. It ends with how teams fine-tune released models with full SFT, LoRA or QLoRA.

## Key takeaways

- Each stage uses less data, cleaner and more domain-specific data, and more sophisticated algorithms. Base, Instruct and Think models are the checkpoints after pretraining, SFT and RL.
- A pretraining set is built by heuristic filtering (URL, length, symbol ratio, repetition, PII, language), then deduplication, then topic and quality classification. Quality-aware upsampling picks the data mix by training small proxy models on different mixes.
- SFT uses the next-token loss, but only on response tokens. Too much SFT causes memorisation, loss of general ability and less room to improve under later RL.
- RLHF with PPO needs four models (policy, reference, reward, value). DPO drops the RL loop and trains directly on preference pairs, which is why it is now the default for alignment.
- RLVR rewards 1 or 0 from a rule-based checker (math, code, logic) and updates with PPO or GRPO. Process reward models grade each reasoning step so answers aren't right for the wrong reasons.
- "-Zero" models skip SFT and do RL straight from the base model. DeepSeek-R1-Zero went from 15.6% to 77.9% pass@1 on AIME 2024.
- Anthropic's Model Spec Midtraining trains on synthetic documents that explain the model's spec, so later alignment generalises better.

## Links

- [Common Crawl](https://commoncrawl.org/) — Open archive of raw web crawls that most pretraining datasets are filtered from. (not read: fetch limit)
- [RefinedWeb (arXiv)](https://arxiv.org/abs/2306.01116) — Falcon team's paper showing that well-filtered and deduplicated Common Crawl alone can train strong models. (not read: fetch limit)
- [C4 and T5 (arXiv)](https://arxiv.org/abs/1910.10683) — Google's T5 paper, which introduced the Colossal Clean Crawled Corpus. (not read: fetch limit)
- [FineWeb (Hugging Face)](https://huggingface.co/datasets/HuggingFaceFW/fineweb) — Hugging Face's 15-trillion-token cleaned Common Crawl dataset. (not read: fetch limit)
- [The Pile (arXiv)](https://arxiv.org/abs/2101.00027) — EleutherAI's dataset combining 22 smaller high-quality sources. (not read: fetch limit)
- [Dolma (Hugging Face)](https://huggingface.co/datasets/allenai/dolma) — AllenAI's open pretraining corpus of 3T+ tokens, used for Olmo. (not read: fetch limit)
- [Model Spec Midtraining (Anthropic Alignment Science)](https://alignment.anthropic.com/2026/msm/) — Anthropic's work on mid-training with synthetic documents about a model's spec, which made later alignment generalise better and reduced misalignment. (not read: fetch limit)
- [Claude's constitution (Anthropic)](https://www.anthropic.com/constitution) — The document describing Claude's values and priorities, an example of a model spec. (not read: fetch limit)
- [Training language models to follow instructions with human feedback (arXiv)](https://arxiv.org/abs/2203.02155) — OpenAI's InstructGPT paper, which made SFT plus RLHF the standard recipe. (not read: fetch limit)
- [Proximal Policy Optimization (arXiv)](https://arxiv.org/abs/1707.06347) — The PPO algorithm used in RLHF and RLVR. (not read: fetch limit)
- [Direct Preference Optimization (arXiv)](https://arxiv.org/abs/2305.18290) — DPO, which optimises preferences directly with a supervised loss instead of a reward model and RL. (not read: fetch limit)
- [Tülu 3 (arXiv)](https://arxiv.org/abs/2411.15124) — AllenAI's open post-training recipe, which introduced reinforcement learning with verifiable rewards. (not read: fetch limit)
- [DeepSeekMath and GRPO (arXiv)](https://arxiv.org/abs/2402.03300) — The paper that introduced Group Relative Policy Optimization. (not read: fetch limit)
- [Stanford Alpaca](https://github.com/tatsu-lab/stanford_alpaca) — Instruction-following SFT dataset and recipe from Stanford. (not read: fetch limit)
- [HH-RLHF (Hugging Face)](https://huggingface.co/datasets/Anthropic/hh-rlhf) — Anthropic's helpful and harmless human preference dataset. (not read: fetch limit)
- [UltraFeedback (Hugging Face)](https://huggingface.co/datasets/openbmb/UltraFeedback) — Large AI-annotated preference dataset used for DPO. (not read: fetch limit)
- [MathInstruct (Hugging Face)](https://huggingface.co/datasets/TIGER-Lab/MathInstruct) — Math instruction-tuning dataset of problems with reasoning. (not read: fetch limit)

## Packages and tools

- [Olmo](https://allenai.org/olmo) — AllenAI's fully open LLM family. Its Dolma 3 data pipeline is the article's worked example. · area: ai-llm

## Worth learning next

- Fine-tune a small open model with LoRA or QLoRA on a narrow task and compare it with prompting.
- GRPO with a code-based reward (JSON schema validity, tests passing) as a practical next step after SFT.

## Source

- Issue on the web: https://blog.algomaster.io/p/how-llms-are-actually-trained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eb504d74c8c1c7)
