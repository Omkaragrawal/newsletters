---
title: "How to Achieve 2.8x Faster Automatic Speech Recognition"
source: "Daily Dose of Data Science"
date: 2026-07-03
topic: ai-engineering
tags: [speech-recognition, voice-agents, inference-optimization, agent-deployment, llmops]
link: "https://blog.dailydoseofds.com/p/how-to-achieve-28x-faster-automatic"
gmail_thread: "19f24496b039ec24"
---

## Summary

Two pieces. The main one explains why streaming speech recognition spends most of its decoder work on silence: the dominant RNN-Transducer decoder steps through audio one frame at a time and must confirm "blank" again and again, in strictly sequential calls. The Token-and-Duration Transducer (TDT) fixes this by adding a second output head that predicts how many frames to skip, which is behind NVIDIA's Parakeet TDT models and Speechmatics' production API. The second piece lists four ways to deploy AI agents (batch, stream, real-time and edge) and what each optimises for.

## Key takeaways

- Decoder step count, not model size, drives ASR latency: a 10-second clip takes about 125 sequential RNN-T decoder calls, most of them on silence or held sounds, and those calls can't be parallelised because each depends on the last output.
- TDT keeps the encoder and prediction network unchanged and adds a duration head (commonly 0 to 4 frames) next to the token head, so the decoder can jump over predictable blank stretches in one step.
- Blanks must advance at least one frame or decoding stalls; tokens may have duration 0, so several tokens can come from one frame during fast speech.
- Keep the token and duration heads independent: a joint head would need vocabulary × durations outputs (1,000 × 8 = 8,000 classes instead of 1,008), which is harder to train for little gain.
- Results: TDT matches or beats RNN-T word error rate while decoding up to 2.82x faster, and adds 1.26 BLEU at 2.27x speed on speech translation; gains are biggest on long, silence-heavy audio.
- Optimise real-time systems for throughput metrics like RTFx as well as WER: a slightly more accurate model that is too slow is useless for a voice agent.
- Agent deployment patterns: batch for maximum throughput on scheduled bulk jobs, stream for continuous processing inside data pipelines, real-time behind a REST or gRPC API with load balancing for sub-second answers, and edge on the device for privacy and offline use.

## Links

- [Token-Duration Transducer (TDT) explained](https://www.speechmatics.com/company/articles-and-news/token-duration-transducer-tdt-explained) — Speechmatics' technical breakdown of TDT decoding and how it runs in their real-time speech-to-text API. (not read: fetch limit)
- [Efficient Sequence Transduction by Jointly Predicting Tokens and Durations](https://arxiv.org/abs/2304.06795) — The original TDT paper with the speed and accuracy benchmarks on ASR and speech translation. (not read: fetch limit)

### LLMOps crash course (Daily Dose of Data Science)

- [Part 1: fundamentals of LLMOps](https://www.dailydoseofds.com/llmops-crash-course-part-1/) — Course opener on what LLMOps covers. (not read: fetch limit)
- [Part 2: core building blocks of LLMs](https://www.dailydoseofds.com/llmops-crash-course-part-2/) — Tokens, embeddings and the pieces of an LLM. (not read: fetch limit)
- [Part 3: attention, transformers, mixture-of-experts, pretraining and fine-tuning](https://www.dailydoseofds.com/llmops-crash-course-part-3/) — Key model components. (not read: fetch limit)
- [Part 4: decoding strategies and generation parameters](https://www.dailydoseofds.com/llmops-crash-course-part-4/) — Sampling settings and the LLM app lifecycle. (not read: fetch limit)
- [Part 5: context and prompt engineering](https://www.dailydoseofds.com/llmops-crash-course-part-5/) — In-context learning and prompting techniques from a systems view. (not read: fetch limit)
- [Part 6: prompt versioning and defensive prompting](https://www.dailydoseofds.com/llmops-crash-course-part-6/) — Versioning prompts, verbalized sampling and role prompting. (not read: fetch limit)
- [Part 7: context engineering](https://www.dailydoseofds.com/llmops-crash-course-part-7/) — Context types, construction principles and retrieval-centric techniques. (not read: fetch limit)
- [Part 8: memory and temporal context](https://www.dailydoseofds.com/llmops-crash-course-part-8/) — Short and long-term memory, dynamic context injection and failure modes in agents. (not read: fetch limit)
- [Part 9: evaluation fundamentals](https://www.dailydoseofds.com/llmops-crash-course-part-9/) — Evaluation methods for LLM apps. (not read: fetch limit)
- [Part 10: evaluation benchmarks and tooling](https://www.dailydoseofds.com/llmops-crash-course-part-10/) — Task-specific benchmarks and eval tools. (not read: fetch limit)
- [Part 11: multi-turn, tool-use evals, tracing and red teaming](https://www.dailydoseofds.com/llmops-crash-course-part-11/) — Evaluating agents and conversations. (not read: fetch limit)
- [Part 12: fine-tuning, LoRA/QLoRA, RLHF, DPO, GRPO](https://www.dailydoseofds.com/llmops-crash-course-part-12/) — Parameter-efficient tuning and alignment methods. (not read: fetch limit)
- [Part 13: inference optimization](https://www.dailydoseofds.com/llmops-crash-course-part-13/) — KV caching, PagedAttention, FlashAttention, speculative decoding and model parallelism. (not read: fetch limit)
- [Part 14: LLM serving fundamentals](https://www.dailydoseofds.com/llmops-crash-course-part-14/) — API access, vLLM inference and practical serving decisions. (not read: fetch limit)

## Packages and tools

- [Speechmatics](https://www.speechmatics.com/) — Real-time speech-to-text API using TDT decoding in production · area: ai-llm
- [NVIDIA Parakeet TDT](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2) — Open ASR models using the Token-and-Duration Transducer, top of the Open ASR Leaderboard on throughput · area: ai-llm
- [Open ASR Leaderboard](https://huggingface.co/spaces/hf-audio/open_asr_leaderboard) — Hugging Face leaderboard ranking ASR models by WER and RTFx · area: ai-llm
- [Pipecat](https://github.com/pipecat-ai/pipecat) — Open-source voice-agent framework whose benchmark is cited for Speechmatics' 1.07% WER · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — LLM inference and serving engine covered in the course's serving part · area: ai-llm

## Worth learning next

- Latency budgets for voice agents end to end (ASR, LLM, TTS) and where streaming helps most.
- Choosing an agent deployment pattern for a Node.js backend: real-time API versus queue-driven stream or batch workers.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-to-achieve-28x-faster-automatic
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f24496b039ec24)
