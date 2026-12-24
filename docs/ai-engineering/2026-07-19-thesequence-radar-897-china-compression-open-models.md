---
title: "The Sequence Radar #897: Last Week in AI: China, Compression and the Open-Model Race"
source: "TheSequence"
date: 2026-07-19
topic: ai-engineering
tags: [open-models, quantization, red-teaming, prompt-injection, ai-news]
link: "https://thesequence.substack.com/p/the-sequence-radar-897-last-week"
gmail_thread: "19f7a0cf01f741c8"
---

## Summary

The weekly radar argues that the week's news was less about who has the smartest model and more about who gets to own and adapt AI. Thinking Machines released Inkling, an open-weights MoE model; Moonshot announced the 2.8T-parameter Kimi K3; PrismML squeezed a 27B model into phone memory; and OpenAI described GPT-Red, a self-play red-teaming model. It also lists research papers (contrastive learning theory, diffusion score smoothing, video models as vision learners, LLM metacognition, an advanced math proof benchmark) and ten news items, including Apple Intelligence's China approval via Qwen and Hassabis's proposal for a frontier-model standards body.

## Key takeaways

- Inkling: 975B-parameter MoE with 41B active, text/image/audio input, 1M-token context, Apache 2.0, pitched on calibration, controllable reasoning effort and customisation.
- Kimi K3: 2.8T parameters, 16 of 896 experts active per token, vision and 1M context, aimed at long-horizon coding; weights due later in July.
- Bonsai 27B: ternary version 5.9 GB and 1-bit version 3.9 GB, claimed to keep most full-precision quality; "intelligence density" (quality per GB) changes latency, privacy and cost.
- GPT-Red, trained by self-play to invent prompt injections, broke GPT-5.1 in 84% of unfamiliar scenarios versus 13% for human red-teamers, and its attacks were used to harden GPT-5.6: automated red-teaming can scale with model capability.
- The common thread: open weights, sparse architectures and extreme quantization each remove a bottleneck that kept advanced AI concentrated.

## Links

### AI research

- [GPT-Red: Unlocking self-improvement for robustness (OpenAI)](https://openai.com/index/unlocking-self-improvement-gpt-red) — OpenAI's write-up of the self-play red-teaming model and how its attacks were folded into training; found by search because the email link is a redirect. (not read: fetch limit)
- A Theory of Contrastive Learning with Natural Images (MIT CSAIL, Hebrew University) — Derives that simple augmentations lead to partial whitening by a CNN with sinusoidal filters, which trained CNNs are shown to learn. (not read: fetch limit)
- On the Interpolation Effect of Score Smoothing in Diffusion Models (Google Research) — Argues diffusion networks learn a smoothed score function, which makes them generate new samples that interpolate between training points. (not read: fetch limit)
- Video Generation Models are General-Purpose Vision Learners (Google DeepMind) — GenCeption reuses a text-to-video diffusion backbone as a feed-forward generalist vision model across many perception tasks. (not read: fetch limit)
- Metacognition in LLMs: Foundations, Progress, and Opportunities (Yale, UC Irvine) — Survey of how models' self-monitoring (confidence calibration, introspection, knowing what they don't know) is measured and improved. (not read: fetch limit)
- Advanced MathBench (Shanghai AI Laboratory) — Benchmark for generating and verifying university- and PhD-level proofs; frontier models still miss subtle logical errors. (not read: fetch limit)

### Releases

- [Ternary Bonsai 27B on Hugging Face](https://huggingface.co/prism-ml/Ternary-Bonsai-27B-gguf) — PrismML's ternary GGUF build of the phone-sized 27B model; found by search. (not read: fetch limit)
- Inkling, Kimi K3 and Mistral's Robostral Navigate (its first embodied-AI model) are linked through redirects only. (not read: fetch limit)

### News

- Xi Jinping at the World AI Conference, Apple Intelligence approved in China with Alibaba's Qwen, Emergent's $130M Series C, Hassabis's FINRA-style frontier review body, Reflection AI's Nebius compute deal, Gemini 3.5 Pro delays, Greylock 18, TSMC's June revenue (+67.9% year over year), Walden Robotics and SK Hynix's record US listing are linked through redirects only. (not read: fetch limit)

## Packages and tools

- [Bonsai 27B](https://huggingface.co/prism-ml/Ternary-Bonsai-27B-gguf) — Ternary and 1-bit quantized 27B model meant to run on a phone. · area: ai-llm

## Worth learning next

- Test a heavily quantized local model on your own backend tasks to see where quality drops.
- Add automated prompt-injection testing to any agent that reads untrusted text (emails, web pages, webhooks).

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-897-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f7a0cf01f741c8)
