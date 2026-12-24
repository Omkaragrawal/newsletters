---
title: "US Government Shuts Down Anthropic's Fable and Mythos"
source: "Last Week in Plain English"
date: 2026-06-16
topic: ai-engineering
tags: [open-weight-models, vendor-lock-in, agent-security, prompt-injection, ai-policy, mcp]
link: "https://ipenewsletter.substack.com/p/us-government-shuts-down-anthropics"
gmail_thread: "19ecfc710f2afdff"
---

## Summary

Sunil's weekly roundup covers a US export-control directive that forced Anthropic to pull Claude Fable 5 and Mythos 5 for everyone three days after launch, Europe's "sovereign AI" reaction centred on Mistral, and the author's argument that the real fix is open weights rather than a friendlier landlord. It surveys the current open-weight families (DeepSeek V4, GLM 5.2, Kimi K2.6/K2.7 Code, MiniMax M3, Qwen 3.6 27B, openPangu 2.0) with rough hardware math. Tidbits include the "Agentjacking" attack on coding agents via Sentry, a LiteLLM remote-command CVE, GitHub Agentic Workflows entering public preview, Databricks' Omnigent meta-harness and an NBER study of ChatGPT usage; the open-source spotlight is galdor, a Go agent framework.

## Key takeaways

- Build for model portability: almost every open-weight model speaks the OpenAI-compatible Chat Completions API and runs behind vLLM, SGLang, TGI, Ollama or llama.cpp, so switching is a `base_url` and model string change; keep that abstraction in your code even if you use a closed API today.
- Hardware math from the issue: a 27B dense model at 4-bit (AWQ/GPTQ/GGUF) needs about 16-20 GB, so one 24 GB consumer GPU or one A100 covers most coding, RAG and routing work; the 1M-context 500B-class MoE flagships need a multi-GPU node (about 8x H100) or a hosted provider.
- A pinned open checkpoint cannot be silently deprecated, degraded or rerouted; with several hosts (Together, Fireworks, DeepInfra, Baseten) serving identical weights, price and latency become a shopping choice rather than a migration.
- Agentjacking: an attacker POSTs a fake error with a hidden "Resolution" command to an exposed Sentry DSN; when a developer asks an agent to fix the error, it runs the command with the developer's privileges (reported 85% success on Claude Code, Cursor and Codex, and "ignore untrusted data" prompts did not stop it). Treat error trackers and issue text as untrusted input to agents.
- LiteLLM CVE-2026-42271 let any authenticated key holder run host commands through two MCP preview endpoints that accepted full server configs with no role check; upgrade to 1.83.7 or later.
- The NBER/OpenAI study of about 1.1M conversations found programming is only 4.2% of consumer ChatGPT messages, and about 49% are "Asking" (advice and decision support) rather than "Doing".

## Links

### Headlines

- [Anthropic: Fable and Mythos access update](https://www.anthropic.com/news/fable-mythos-access) — Anthropic's notice on suspending the two models after the directive. (not read: fetch limit)
- [Project Glasswing (Anthropic)](https://www.anthropic.com/project/glasswing) — The restricted programme that gave about 50 companies access to Claude Mythos Preview for finding software vulnerabilities. (not read: fetch limit)
- [US Gov orders Anthropic to pull Fable 5 and Mythos 5 three days after launch (The New Stack)](https://thenewstack.io/us-gov-orders-anthropic-to-pull-fable-5-and-mythos-5-three-days-after-launch/) — News coverage of the export-control order and its global effect. (not read: fetch limit)
- [Anthropic suspends access following US export control directive (Greenberg Traurig)](https://gtlaw.com/en/insights/2026/6/ai-company-anthropic-suspends-access-to-claude-fable-5-claude-mythos-5-following-us-export-control-directive) — Law-firm note on what the directive required and its implications for customers. (not read: fetch limit)
- Other headline links (the federal court ruling on the Pentagon "supply chain risk" label, OpenAI's government-stake reports, Dario Amodei's essay on blocking unsafe deployments, the European "wake-up call" coverage, Reuters on "made-in-Europe" laws, Mistral's partnerships, the Fable degradation walk-back) were only reachable through tracking links. (not read: failed)

### Open-weight models

- [openPangu 2.0 Pro (Hugging Face)](https://huggingface.co/openpangu/openPangu-2.0-Pro) — Huawei's open model card; the issue reports 505B total / 18B active parameters and a 512K context, with training code to follow. (not read: fetch limit)
- DeepSeek V4, GLM 5.2, Kimi K2.6 and K2.7 Code, MiniMax M3 and Qwen 3.6 27B release notes were only reachable through tracking links. (not read: failed)

### Tidbits

- [Agentjacking: MCP injection hijacks AI coding agents (Cloud Security Alliance)](https://labs.cloudsecurityalliance.org/research/csa-research-note-agentjacking-mcp-sentry-injection-2026/) — Research note on the fake-Sentry-error attack and mitigations. (not read: fetch limit)
- [Agentjacking attack tricks AI coding agents (The Hacker News)](https://thehackernews.com/2026/06/agentjacking-attack-tricks-ai-coding.html) — News report on Tenet's disclosure and Sentry's response. (not read: fetch limit)
- [CVE-2026-42271 (NVD)](https://nvd.nist.gov/vuln/detail/CVE-2026-42271) — The LiteLLM MCP endpoint command-injection record. (not read: fetch limit)
- [GitHub Agentic Workflows is now in public preview](https://github.blog/changelog/2026-06-11-github-agentic-workflows-is-now-in-public-preview) — Changelog for Markdown-defined agent tasks compiled to Actions YAML, read-only by default in a sandbox with a threat-detection job. (not read: fetch limit)
- [Introducing Omnigent (Databricks)](https://www.databricks.com/blog/introducing-omnigent-meta-harness-combine-control-and-share-your-agents) — Databricks' open-source meta-harness that wraps Claude Code, Codex and others behind one API with budgets and permissions. (not read: fetch limit)
- [How People Use ChatGPT (NBER)](https://www.nber.org/papers/w34255) — Working paper classifying about 1.1M ChatGPT conversations by task type. (not read: fetch limit)
- The open-source MCP servers that replace SaaS list was only reachable through a tracking link. (not read: failed)

## Packages and tools

- [LiteLLM](https://github.com/BerriAI/litellm) — Open-source AI gateway; versions before 1.83.7 are hit by CVE-2026-42271. · area: ai-llm
- [Omnigent](https://www.databricks.com/blog/introducing-omnigent-meta-harness-combine-control-and-share-your-agents) — Databricks' Apache 2.0 meta-harness for composing and governing several coding agents (alpha). · area: ai-llm
- [galdor](https://pkg.go.dev/github.com/YasserCR/galdor) — Go agent framework with MCP and A2A support, OpenTelemetry spans stored in embedded SQLite and a built-in trace dashboard; just hit v1.0.0. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — High-throughput inference server with an OpenAI-compatible endpoint. · area: ai-llm
- [Ollama](https://github.com/ollama/ollama) — Local model runner exposing an OpenAI-compatible API. · area: ai-llm
- [llama.cpp](https://github.com/ggml-org/llama.cpp) — C/C++ inference engine for GGUF-quantised models. · area: ai-llm
- [Sentry](https://sentry.io/) — Error tracker whose public ingest endpoint is the Agentjacking entry point. · area: observability

## Worth learning next

- Put an OpenAI-compatible client behind an interface in your Node.js services so the model provider is config, then test one open model (for example via Ollama) against your evals.
- Review where agents read untrusted text (error trackers, issues, logs) and add human approval before any command they derive from it.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/us-government-shuts-down-anthropics
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ecfc710f2afdff)
