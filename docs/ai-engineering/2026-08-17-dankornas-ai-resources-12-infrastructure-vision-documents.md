---
title: "AI Resources of the Week #12: AI infrastructure, vision, and document workflows"
source: "Dan's AI Notes"
date: 2026-08-17
topic: ai-engineering
tags: [open-source-tools, llm-routing, inference-serving, threat-intelligence, pdf-parsing, computer-vision]
link: "https://dankornas.substack.com/p/ai-resources-of-the-week-12-ai-infrastructure"
gmail_thread: "1a00f6ad5e330615"
---

## Summary

A shortlist of five open-source repos for AI builders plus one book. The repos cover a compact monocular depth decoder, an LLM-assisted threat-intelligence platform, a zero-dependency LLM inference engine, a PDF translation tool for scientific papers, and a self-hosted LLM router. The book pick is Manning's AI Agents in Action, 2nd edition.

## Key takeaways

- A self-hosted router can keep one OpenAI-compatible endpoint while picking the cheapest configured model that meets a request's needs (tools, vision, JSON mode); OrcaRouter Lite does this with `model="auto"` and balanced, cheapest, fastest or quality strategies.
- LLM serving doesn't have to mean a multi-gigabyte PyTorch stack: ZSE serves pre-quantized models on CUDA, ROCm and Metal with pure Python, ctypes and its own kernel compiler, though it admits it trails vLLM on concurrent INT4 throughput.
- Security teams can merge CVE, ransomware, CERT, certificate-transparency, paste-site and look-alike-domain feeds into one place and have an LLM (via LiteLLM) write summaries and weekly briefs (Watcher).
- A small decoder can match a heavy one: AnyDepth's SDT claims DPT-level depth accuracy with 85-89% fewer decoder parameters.
- Read each repo with one concrete question: does it help you design, debug, evaluate or learn something you can use this week?

## Links

- [AIGeeksGroup/AnyDepth](https://github.com/AIGeeksGroup/AnyDepth) — Training framework built around the Simple Depth Transformer, a compact decoder on ViT features for zero-shot monocular depth; claims DPT-level accuracy with about 5-13M decoder parameters, 369K training samples, and about 93 ms vs 100 ms at 1024×1024 on an H100.
- [thalesgroup-cert/Watcher](https://github.com/thalesgroup-cert/Watcher) — AGPL-3.0 threat-intelligence platform (Django, React, MySQL in Docker) that tracks CVEs, ransomware victims, CERT advisories, certificate-transparency logs, leaks on paste sites and code registries, and suspicious domains, with LLM-written summaries and reports through LiteLLM and a local fallback model.
- [Zyora-Dev/zse](https://github.com/Zyora-Dev/zse) — Apache-2.0 LLM inference engine with no PyTorch, Triton or transformers, using pure Python, ctypes, a custom kernel compiler and an mmap-friendly pre-quantized `.zse` format; tested on T4, A100, H100, MI300X and M1.
- [funstory-ai/BabelDOC](https://github.com/funstory-ai/BabelDOC) — AGPL-3.0 Python CLI that translates scientific PDFs with an OpenAI-compatible model and produces bilingual comparison PDFs (`uv tool install BabelDOC`, then `babeldoc --files paper.pdf`); its Python API is internal, so pdf2zh-next is suggested for programmatic use.
- [Continuum-AI-Corp/OrcaRouter-Lite](https://github.com/Continuum-AI-Corp/OrcaRouter-Lite) — MIT-licensed, self-hosted LLM router on FastAPI with your own provider keys, streaming, OpenAI-compatible plus native Anthropic and Gemini endpoints, SQLite by default (Postgres and Redis optional) and an optional fallback to the hosted service.
- [AI Agents in Action, 2nd ed. (Manning)](https://www.manning.com/books/ai-agents-in-action-second-edition) — Micheal Lanham's hands-on book that goes from a simple agent to tool-using, multi-agent and production systems, covering MCP, RAG, memory, ReAct-style reasoning, evaluation and observability.

## Packages and tools

- [AnyDepth](https://github.com/AIGeeksGroup/AnyDepth) — Compact zero-shot monocular depth estimation framework (SDT decoder) · area: ai-llm
- [Watcher](https://github.com/thalesgroup-cert/Watcher) — Open-source threat-intelligence monitoring platform with LLM summaries · area: security
- [ZSE](https://github.com/Zyora-Dev/zse) — Zero-dependency LLM inference engine for NVIDIA, AMD and Apple GPUs · area: ai-llm
- [BabelDOC](https://github.com/funstory-ai/BabelDOC) — CLI for translating scientific PDFs into bilingual documents · area: ai-llm
- [OrcaRouter Lite](https://github.com/Continuum-AI-Corp/OrcaRouter-Lite) — Self-hosted OpenAI-compatible LLM router by capability and cost · area: ai-llm
- [LiteLLM](https://github.com/BerriAI/litellm) — Unified client and proxy for many LLM providers, used by Watcher and OrcaRouter's model catalog · area: ai-llm

## Worth learning next

- Put an OpenAI-compatible router or gateway in front of model calls from a Node.js backend, and measure cost per session (watch prompt-cache effects).
- Basics of LLM serving: quantization formats, kernels and why vLLM leads on concurrent throughput.
- Aggregating security feeds (CVEs, certificate transparency) for your own domains and dependencies.

## Source

- Issue on the web: https://dankornas.substack.com/p/ai-resources-of-the-week-12-ai-infrastructure
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a00f6ad5e330615)
