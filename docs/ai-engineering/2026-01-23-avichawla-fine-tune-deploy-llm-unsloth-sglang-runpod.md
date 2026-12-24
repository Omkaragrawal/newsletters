---
title: "Fine-tuning and Deploying LLM with Unsloth, SGLang and Runpod"
source: "Daily Dose of Data Science"
date: 2026-01-23
topic: ai-engineering
tags: [fine-tuning, lora, inference-serving, gpu, open-weights]
link: "https://blog.dailydoseofds.com/p/fine-tuning-and-deploying-llm-with"
gmail_thread: "19bec18e445aa954"
---

## Summary

A RunPod-sponsored, step-by-step walkthrough of taking an open-weights model from fine-tuning to a live inference endpoint on one rented GPU. It loads gpt-oss-20B with Unsloth, attaches LoRA adapters, runs supervised fine-tuning, exports a merged 16-bit checkpoint, serves it with SGLang's OpenAI-compatible server and calls it with the standard OpenAI client. The point is the shape of the workflow: train, export in a format inference engines load directly, then serve behind a standard API.

## Key takeaways

- Merge before you serve: exporting a merged 16-bit checkpoint (base weights plus LoRA adapters combined into one artifact) lets an inference engine like SGLang load the model directly, with no adapter handling at serve time.
- LoRA makes a 20B model trainable on a single consumer-class GPU (an RTX 4090 in the demo): the base model stays frozen and only a small set of added weights is trained, which keeps memory use low and training stable.
- Unsloth's optimisations (applied at import, plus memory-efficient loading and an optimised training loop) are what make the 20B model practical on that hardware.
- Serving through an OpenAI-compatible API (SGLang on a chosen port) means application code doesn't change: point the existing OpenAI SDK at the new base URL.
- Keep training and serving on the same rented box while prototyping; per-second GPU billing lets you start on a cheaper card and move up without quota requests.

## Links

- RunPod — The sponsor's GPU cloud, used for the pod, Jupyter Lab and the web terminal in the demo; the email only carries a tracking redirect. (not read: link not resolved)

## Packages and tools

- [Unsloth](https://github.com/unslothai/unsloth) — Fine-tuning library with memory-efficient loading and an optimised training loop; used to load gpt-oss-20B, add LoRA adapters and run SFT. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — LLM serving engine; launched here with the merged checkpoint as an OpenAI-compatible server. · area: ai-llm
- [RunPod](https://www.runpod.io/) — On-demand GPU cloud billed per second, used for both training and serving. · area: devops-infra
- [gpt-oss](https://github.com/openai/gpt-oss) — OpenAI's open-weights models; the 20B variant is the one fine-tuned. · area: ai-llm
- [openai](https://www.npmjs.com/package/openai) — Official OpenAI client (the demo uses the Python one) that works against any OpenAI-compatible server by changing the base URL. · area: ai-llm
- [JupyterLab](https://github.com/jupyterlab/jupyterlab) — Notebook environment run inside the pod for the training code. · area: utilities

## Worth learning next

- LoRA versus QLoRA versus full fine-tuning: memory cost, quality trade-offs and when each is worth it.
- Running SGLang or vLLM in a container on Kubernetes or ECS with GPU nodes, and calling it from a Node.js service through the `openai` package.
- Evaluating a fine-tuned model before and after training so you know the loss curve means real improvement.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/fine-tuning-and-deploying-llm-with
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bec18e445aa954)
