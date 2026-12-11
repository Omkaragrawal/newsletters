---
title: "Weekly Dose #24 - Claude Duet Arrives as Google Raises the Coding Bar"
source: "Machine Learning Pills"
date: 2026-10-30
topic: ai-engineering
tags: [agents, evals, model-selection, llm-routing, digest]
link: "https://mlpills.substack.com/p/weekly-dose-24-claude-duet-arrives"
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

## Worth learning next

- Building a small eval harness for LLM coding and agent tasks (golden tasks, pass/fail checks, cost tracking) that runs in CI.
- Model routing in an LLM gateway: sending simple steps to cheap models and hard steps to frontier models, while tracking cost per successful task.
- Serving open-weight models with vLLM on Kubernetes GPU nodes: quantised checkpoints, batching and capacity planning.
