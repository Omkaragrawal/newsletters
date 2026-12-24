---
title: "How NVIDIA Builds Open Models for the Age of AI"
source: "ByteByteGo"
date: 2026-07-27
topic: ml-fundamentals
tags: [open-models, mamba, mixture-of-experts, quantization, reinforcement-learning, nvidia]
link: "https://blog.bytebytego.com/p/how-nvidia-builds-open-models-for"
gmail_thread: "19fa4203712f81bc"
---

## Summary

Based on a conversation with Bryan Catanzaro (VP of Applied Deep Learning Research at NVIDIA), this piece explains how NVIDIA became one of the largest publishers of open AI models and why a GPU company gives them away. It tours the lineup (Nemotron reasoning models, Cosmos world models, Isaac GR00T robot policies, Alpamayo for self-driving, BioNeMo, Earth-2), then covers the design choices that make the models fast and capable: hybrid Mamba-plus-attention layers with mixture-of-experts, 4-bit NVFP4 pretraining co-designed with Blackwell GPUs, and heavily scaled reinforcement learning. It ends with NVIDIA's view of "open" (data, recipes and RL environments, not just weights) and lessons from shipping in public.

## Key takeaways

- "The fastest model is the smartest model": a cheaper model can be trained on more data, post-trained across more RL environments, and allowed to think longer at the same serving cost, so speed compounds into capability.
- Hybrid architecture: most layers are Mamba (state space, linear cost, constant memory, which makes 1M-token context practical) with a few full-attention layers kept to restore exact recall of facts far back in the context.
- Mixture-of-experts layers route each token to a few small experts, giving large total capacity at low per-token compute.
- NVFP4: larger Nemotron models are pretrained in 4-bit from the first step (not quantized afterwards), which only works because the model and the Blackwell hardware were designed together.
- Post-training follows the now-common recipe (supervised fine-tuning, then reinforcement learning on outcomes); NVIDIA says the real bottleneck is the diversity of RL environments, not data or compute.
- Reuse one foundation everywhere ("the U in CUDA is Unified"): the same backbone scales across Nemotron Nano/Super/Ultra, and Cosmos Reason is reused as the reasoning core of GR00T and Alpamayo.
- "Open" means publishing pretraining and post-training datasets, RL environments and recipes so others can reproduce and retrain, not only downloadable weights; NVIDIA moved to the Linux Foundation's OpenMDW licence to reduce friction.
- Lessons from shipping open: a steady model programme earns more trust than any single release, and the first-run developer experience (licence, docs, runnable examples) decides adoption.

## Links

- [Open models (NVIDIA glossary)](https://www.nvidia.com/en-us/glossary/open-models/) — Defines open models as releasing some or all of weights, training data, recipes and evaluation material so teams can inspect, customise and self-host them, and warns to check licences and the difference between open-weight and fully open releases.
- [Omni-model (NVIDIA glossary)](https://www.nvidia.com/en-us/glossary/omni-model/) — Explains a single architecture that reasons across text, images, audio, video and physical signals such as actions and 3D data, and where Cosmos and Nemotron fit.
- [World action model (NVIDIA glossary)](https://www.nvidia.com/en-us/glossary/world-action-model/) — Describes robotics models that learn both how a scene will change and which robot movements cause that change, learned from large-scale video, with slow inference and imperfect depth as open problems.

## Packages and tools

- [Nemotron](https://www.nvidia.com/en-us/ai-data-science/foundation-models/nemotron/) — NVIDIA's open reasoning model family (Nemotron 3 in Nano, Super and Ultra sizes), hybrid Mamba-attention with MoE. · area: ai-llm
- [Cosmos](https://www.nvidia.com/en-us/ai/cosmos/) — NVIDIA's open world-model platform for physical AI; Cosmos 3 unifies generation, reasoning and prediction. · area: ai-llm
- [Isaac GR00T](https://developer.nvidia.com/isaac/gr00t) — Open foundation models for humanoid robots, built on Cosmos as reasoning backbone. · area: ai-llm
- [BioNeMo](https://www.nvidia.com/en-us/clara/bionemo/) — Open models and an agent toolkit for biology and drug discovery. · area: ai-llm
- [Hugging Face](https://huggingface.co/) — Hub where NVIDIA's models and datasets are distributed. · area: ai-llm

## Worth learning next

- State space models (Mamba) versus attention, and why hybrids are taking over long-context models.
- Low-precision training and inference formats (FP8, FP4) and what they mean for serving cost.
- Mixture-of-experts routing and its effect on inference infrastructure.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-nvidia-builds-open-models-for
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fa4203712f81bc)
