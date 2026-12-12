---
title: "Weekly Dose #24 - Claude Duet Arrives as Google Raises the Coding Bar"
source: "Machine Learning Pills"
date: 2026-10-30
topic: ai-engineering
tags: [agents, evals, model-selection, llm-routing, digest]
link: "https://mlpills.substack.com/p/weekly-dose-24-claude-duet-arrives"
gmail_thread: "1a18da346f8c7d15"
---

## Summary

An extended AI/ML news digest (18–30 October) that filters each story by whether it changes how builders build, deploy, evaluate or buy AI. It covers five releases. Google's Gemini 4 Carbon targets coding and cybersecurity, with access limited to selected partners at first. Anthropic's Claude Duet is a proactive assistant in research preview. OpenAI's GPT-6.1 Terra cuts the price of computer use. Kimi K3.1 Pro has a 1M-token context. Mistral released Large 4 open weights. The common message: choosing an AI system now means choosing how it works, how you supervise it and where it runs.

## Key takeaways

- Vendor benchmarks (for example Carbon's SEC-bench Pro and CWE-bench scores) are published claims. Build a private set of bug-diagnosis, patch-quality and regression tasks and run new models against your current baseline when you get access.
- Longer agent runs, sometimes days, make checkpoints and verifiable progress essential. An agent is only useful if you can tell what it actually accomplished.
- For proactive assistants, the hard part is deciding what deserves an interruption. Measure useful alerts, missed issues, unnecessary interruptions and background cost, not just task completion.
- Cheaper models (Terra's standard API price is about half its predecessor's) make routing a real operating decision. Compare total cost per successful task, including retries, tool calls and human corrections.
- A large context window does not solve long-document work by itself. Test retrieval, reasoning and completion on your own long inputs, and compare quality, latency and cost across variants such as Pro and Highspeed.
- Keep "available via API", "weights promised" and "weights released" separate when planning. Self-hosting a model of about 1T parameters depends on its license (here with conditions on model-as-a-service offerings), FP8/NVFP4 checkpoints, serving stack (vLLM, llama.cpp), hardware and staffing.

## Links

- [Google on Gemini 4 Carbon](https://x.com/Google/status/2115489522603466766) — Embedded announcement of Gemini 4 Carbon, a frontier model for coding, cybersecurity and multi-day agentic work, at first limited to selected defenders and partners. (not read: failed)
- [Claude on the Claude Duet research preview](https://x.com/claudeai/status/2112984664256241837) — Embedded post introducing Claude Duet, a proactive assistant on Claude Opus 5.5 that watches connected apps, writes briefs and continues assigned work, opening by waitlist to US Pro and Max subscribers. (not read: failed)
- [OpenAI on GPT-6.1 Terra](https://x.com/OpenAI/status/2114780711664398349) — Embedded release post for GPT-6.1 Terra, aimed at visual reasoning, computer use and writing, priced at about half its predecessors. (not read: failed)
- [Kimi on K3.1 Pro](https://x.com/Kimi_Moonshot/status/2113680701770068067) — Embedded post on Moonshot's Kimi K3.1 Pro and Pro Highspeed, with a 1M-token context and weights promised for 4 November. (not read: failed)
- [Mistral on Mistral Large 4 weights](https://x.com/MistralAI/status/2115811242556137820) — Embedded post on the release of the improved Mistral Large 4 open weights (about 1T parameters, 1M context, FP8 and NVFP4 checkpoints). (not read: failed)

## Packages and tools

- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, one of the products where GPT-6.1 Terra began rolling out. · area: ai-llm
- [Vercel AI Gateway](https://vercel.com/ai-gateway) — Hosted gateway that routes requests to many model providers; one of the places Kimi K3.1 Pro became available. · area: ai-llm
- [Hugging Face Transformers](https://github.com/huggingface/transformers) — Model library listed as supporting Mistral Large 4's released checkpoints. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine with day-one support for Mistral Large 4. · area: ai-llm
- [llama.cpp](https://github.com/ggml-org/llama.cpp) — C/C++ LLM inference engine for local and quantised serving, also listed for Mistral Large 4. · area: ai-llm

## Worth learning next

- Building a small eval harness for LLM coding and agent tasks (golden tasks, pass/fail checks, cost tracking) that runs in CI.
- Model routing in an LLM gateway: sending simple steps to cheap models and hard steps to frontier models, while tracking cost per successful task.
- Serving open-weight models with vLLM on Kubernetes GPU nodes: quantised checkpoints, batching and capacity planning.

## Source

- Issue on the web: https://mlpills.substack.com/p/weekly-dose-24-claude-duet-arrives
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a18da346f8c7d15)
