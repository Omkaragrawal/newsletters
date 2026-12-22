---
title: "One Company Is About to Control How You Run Every AI Model"
source: "Last Week in Plain English"
date: 2026-09-01
topic: ai-engineering
tags: [llm-routing, open-models, local-llms, ai-news, inference]
link: "https://ipenewsletter.substack.com/p/nvidia-is-about-to-control-how-you-run-ai"
gmail_thread: "1a05c503ca12ef22"
---

## Summary

A weekly AI-for-developers roundup framed as an "infrastructure war": labs and chip makers are consolidating models, inference, chips and distribution. The three headlines are OpenAI ending its model contract with Cursor after Cursor's acquisition (cut-off on November 12, 2026), Nvidia reportedly buying Hugging Face (and with it ggml.ai, the company behind llama.cpp) for about $12.9B, and OpenAI's first custom inference chip, Jalapeño, shown at Hot Chips 2026. A recurring "AI Trust Audit" asks five assistants which tools route between model APIs, and a short TidBits list covers agents, AI-generated fake researchers, the arrest behind the Shai-Hulud npm worm and AI-speed exploit discovery.

## Key takeaways

- Treat any single model provider as a dependency that can be cut off overnight: an acquisition or change of control can trigger a contract termination clause, so keep a gateway or routing layer (LiteLLM, OpenRouter, a cloud aggregator) and a tested fallback model.
- "OpenAI-compatible" APIs are only compatible at the HTTP level; tool calling, structured output, vision and streaming behave differently across models, so a provider swap needs its own tests for those features.
- Model swaps in coding agents hurt most in tool-calling reliability and in context and caching behaviour across multi-step tasks, not in plain completions.
- Routing everything through one cloud aggregator (Bedrock, Azure, Vertex) just moves the cut-off risk to that cloud.
- llama.cpp is the C/C++ engine under Ollama, LM Studio and most local-model tools, with Metal, HIP, Vulkan and SYCL backends; Nvidia owning its steward raises a long-term question about non-CUDA backends, though the MIT licence allows a fork.
- Inference chips matter more than training chips for cost because inference is billed on every request forever; Jalapeño's spatial design needs software (here AI models) to place data and compute explicitly, unlike CUDA.
- AI assistants still recommend acquired or folded vendors as if they were standalone (the audit's Portkey and Helicone misses), so check vendor status yourself.
- A public fix PR for a path-traversal bug drew exploit probes within about ten minutes, and an agent rebuilt the exploit in under a minute: patch and release before or together with the public fix.

## Links

- [One Company Is About to Control How You Run Every AI Model](https://ipenewsletter.substack.com/p/nvidia-is-about-to-control-how-you-run-ai) — The issue itself. Its other links (the OpenAI and Cursor news, the Hugging Face deal, Jalapeño at Hot Chips and the SemiAnalysis InferenceX numbers, the TidBits articles on agents reinventing browsers, AI-enabled engineering, the TeamPCP arrest, hallucinated researchers on Zenodo, ChatGPT default-model changes, the Anthropic ruling and the cohttp exploit experiment) are Substack tracking redirects that could not be resolved here, so they are summarised above from the issue text (not read: from issue text).

## Packages and tools

- [llama.cpp](https://github.com/ggml-org/llama.cpp) — C/C++ LLM inference engine behind Ollama and LM Studio; its company ggml.ai joined Hugging Face, which Nvidia is reportedly buying · area: ai-llm
- [Ollama](https://ollama.com) — Local model runner built on llama.cpp · area: ai-llm
- [LM Studio](https://lmstudio.ai) — Desktop app for running local models · area: ai-llm
- [LiteLLM](https://github.com/BerriAI/litellm) — Self-hosted proxy and SDK that routes between model providers with fallbacks · area: ai-llm
- [OpenRouter](https://openrouter.ai) — Managed API aggregator across model providers · area: ai-llm
- [Portkey](https://portkey.ai) — AI gateway, now part of Palo Alto Networks' Prisma AIRS according to the issue · area: ai-llm
- [Vercel AI SDK](https://www.npmjs.com/package/ai) — TypeScript SDK for calling many model providers through one interface · area: ai-llm
- [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/) — Edge-hosted gateway for model API calls with caching and fallbacks · area: ai-llm
- [Bifrost](https://github.com/maximhq/bifrost) — Open-source LLM gateway from Maxim AI · area: ai-llm
- [aisuite](https://github.com/andrewyng/aisuite) — Simple unified Python interface to multiple LLM providers · area: ai-llm
- [any-llm](https://github.com/mozilla-ai/any-llm) — Mozilla's library for calling any LLM provider through one API · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — High-throughput inference server, suggested as a self-hosted last fallback · area: ai-llm
- [Helicone](https://www.helicone.ai) — LLM observability and gateway, acquired according to the issue · area: observability
- [Playwright](https://playwright.dev) — Browser automation that coding agents turn repeated web steps into · area: testing
- [Cursor](https://cursor.com) — AI code editor losing OpenAI model access after its acquisition · area: ai-llm

## Worth learning next

- Put a provider-agnostic LLM gateway in front of a Node.js service (LiteLLM or the Vercel AI SDK) and write contract tests for tool calling and structured output per model.
- How inference cost scales with traffic (tokens, batching, hardware) and why custom inference silicon changes API pricing.
- Fast patch-and-release practice for open-source dependencies now that exploits follow public fixes within minutes.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/nvidia-is-about-to-control-how-you-run-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a05c503ca12ef22)
