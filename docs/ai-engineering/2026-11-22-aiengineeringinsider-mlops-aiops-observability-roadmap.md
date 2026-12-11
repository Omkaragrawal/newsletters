---
title: "MLOps, AIOps & AI Observability Roadmap, System Design & Insider"
source: "AI Engineering Insider"
date: 2026-11-22
topic: ai-engineering
tags: [mlops, llm-inference, observability, interview-prep, kubernetes]
link: "https://aiengineeringinsider.substack.com/p/mlops-aiops-and-ai-observability"
---

## Summary

A roadmap and interview-question bank for MLOps, ML platform and AI infrastructure roles, built from public job postings and reported interview questions. The free part shares lessons from hands-on labs (Kubernetes, vLLM), a six-month study plan outline, and about 60 real design and troubleshooting questions with hints, many of which are classic backend/distributed-systems problems in an LLM setting.

## Key takeaways

- Mocks hide real failures: an LLM gateway passed unit tests but crashed on a refused connection to a downed vLLM replica instead of falling back. Test against live servers.
- Static alert thresholds are noisy: a fixed 110 ms threshold fired 33 times on data with one real incident; a rolling median with a robust z-score fired once.
- LLM latency math: total time is roughly TTFT plus time-per-output-token times output tokens; concurrency is usually capped by memory (KV cache), not compute.
- Recurring question themes: request batching on a GPU (write the latency formula first), AI gateway across providers without a single point of failure, token/billing rate limiters, idempotency keys for duplicate requests, prompt-injection and PII defenses.
- Know numbers cold: KV cache bytes per token, weight memory for a 70B model, and SLO burn-rate math (burn rate 14.4 = 2% of a monthly error budget in one hour).
- Lead a resume with measured outcomes (latency cut, GPUs freed, incidents avoided), not tool lists.

## Worth learning next

- Designing an LLM gateway in Node.js with provider fallback, retries, rate limits and per-tenant budgets.
- SLOs, error budgets and multi-window burn-rate alerting.
- vLLM serving on Kubernetes and how continuous batching works.
