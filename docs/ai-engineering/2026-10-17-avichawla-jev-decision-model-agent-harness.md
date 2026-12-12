---
title: "Run Jev Inside an Open Agent Harness"
source: "Daily Dose of Data Science"
date: 2026-10-17
topic: ai-engineering
tags: [agents, agent-harness, fine-tuning, lora, ai-cost]
link: "https://blog.dailydoseofds.com/p/run-jev-inside-an-open-agent-harness"
gmail_thread: "1a146d0588867d78"
---

## Summary

Many agent steps are really "pick one option from a short list", such as matching a client request to the right GitHub issue, yet they are usually paid for with full LLM generation. The issue shows a follow-up agent built on an open-source harness (TrueForge) that hands those picks to a decision model (Jev), which scores the choices and returns a calibrated confidence instead of generating text. On 40 test requests it matched the accuracy of letting Opus decide everything, at about 150x lower decision cost, with low-confidence picks escalated to Opus. The second half explains how to turn an LLM into such a decision model with a frozen backbone, LoRA and a new decision head.

## Key takeaways

- Route classification-style decisions to a scoring model and reserve the large LLM for low-confidence cases: in the test, that escalation caught 5 wrong matches.
- Recipe: freeze the backbone weights, add LoRA adapters, replace the language-model head with a decision head that scores each choice, apply softmax per question, and train with cross-entropy on the correct labels.
- One forward pass scores all choices for several questions at once (for example "which team" and "refund yes/no" for a support ticket).
- Calibrate on held-out examples after training so the predicted probabilities match observed accuracy; otherwise confidence-based routing is meaningless.
- A small local run on a 0.8B Qwen model went from 37% to 65% accuracy in 60 steps (about 10 minutes on 4 GB of VRAM).
- Harness tricks that keep context small: load tool definitions only when needed, write large tool outputs to files, process data in scripts rather than in the conversation, keep credentials out of the sandbox and hold writes for approval.

## Links

- [Detailed write-up of the follow-up agent build](https://x.com/akshay_pachaar/status/2109678653974155459) — The issue points to this longer post for the full integration details of the TrueForge plus Jev client follow-up agent and how it was tested on 40 requests. (not read: failed)
- [Jev, clearly explained](https://www.dailydoseofds.com/p/jev-clearly-explained/) — Introduces Jev as a narrow decision engine that returns typed answers with probabilities for bounded judgments such as request routing, tool-risk checks and retrieval relevance. It shows how to branch on the confidence score, where the model fits in an agent system, what it cannot do, and a step-by-step rollout plan.

## Packages and tools

- [TrueForge](https://github.com/truefoundry/trueforge) — TrueFoundry's open-source (MIT) agent harness that runs locally with one command; it loads tool definitions on demand, writes large tool outputs to files, keeps credentials outside the sandbox and holds writes for approval. · area: ai-llm
- [Jev](https://vercel.com/ai-gateway/models/typesafe-ai/jev) — TypeSafe AI's decision model that scores a fixed set of options and returns a structured choice with a calibrated confidence instead of generated text. · area: ai-llm
- [Daytona](https://github.com/daytonaio/daytona) — Sandbox runtime used here for the agent's code execution. · area: devops-infra
- [Claude Opus](https://www.anthropic.com/claude/opus) — Frontier model used as the baseline decider and as the reviewer for low-confidence matches. · area: ai-llm
- [Qwen3.5](https://huggingface.co/Qwen) — Open model family; the 0.8B model was the backbone for the local Jev-style decision model trained with LoRA. · area: ai-llm

## Worth learning next

- Probability calibration (temperature scaling, reliability diagrams) for confidence-based routing
- LoRA fine-tuning of small open models for classification tasks
- Designing escalation paths between cheap and expensive models in an agent pipeline

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/run-jev-inside-an-open-agent-harness
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a146d0588867d78)
