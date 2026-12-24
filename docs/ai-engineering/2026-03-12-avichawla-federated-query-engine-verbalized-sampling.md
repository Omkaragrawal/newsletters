---
title: "[Hands-on] A Federated Query Engine Over Your Entire Data"
source: "Daily Dose of Data Science"
date: 2026-03-12
topic: ai-engineering
tags: [data-agents, text-to-sql, federated-query, mcp, prompting, mode-collapse]
link: "https://blog.dailydoseofds.com/p/hands-on-a-federated-query-engine"
gmail_thread: "19cdeb968e6486d8"
---

## Summary

Two parts. First, a hands-on build of a conversational analytics agent on MindsDB that joins a MongoDB product database and HubSpot CRM behind one SQL dialect, so a question like "who is our top customer?" pulls revenue from the database and adds CRM context in one answer. Second, an explainer of verbalized sampling, a training-free prompting trick that recovers output diversity lost to alignment ("mode collapse") by asking the model for several answers with their probabilities.

## Key takeaways

- Wiring each data source to an LLM as separate MCP tools gives access but not intelligence; a federated query layer that exposes all sources through one SQL interface gives the agent structured context, simpler reasoning, faster answers and fewer tokens.
- Mode collapse after RLHF comes from typicality bias: annotators prefer familiar, predictable answers, so the reward model sharpens the distribution towards what the base model already found likely.
- Verbalized sampling: prompt for a distribution ("generate 5 responses with their probabilities") instead of one instance; reported 1.6 to 2.1x more diversity with equal or better quality, and about 66.8% of base-model diversity retained across SFT, DPO and RLVR stages.
- Larger models (GPT-4.1, Gemini 2.5 Pro) gain more from verbalized sampling, and it stacks with temperature and top-p tuning.

## Links

- [MindsDB (GitHub)](https://github.com/mindsdb/mindsdb) — Open source query engine for AI analytics that federates live data sources behind SQL and builds data agents over them; the tutorial's agent is built on it. (not read: fetch limit)
- [Verbalized Sampling: How to Mitigate Mode Collapse and Unlock LLM Diversity](https://arxiv.org/abs/2510.01171) — The paper behind the second section: it traces mode collapse to typicality bias in preference data and proposes asking the model to verbalize a probability distribution over responses. (not read: fetch limit)

## Packages and tools

- [MindsDB](https://github.com/mindsdb/mindsdb) — Federated SQL query engine and data-agent framework over databases, SaaS apps and files, with a Python SDK · area: ai-llm
- [verbalized-sampling](https://github.com/CHATS-lab/verbalized-sampling) — Reference code for the verbalized sampling prompting method · area: ai-llm
- [MongoDB](https://www.mongodb.com) — Product database used as one of the agent's two sources · area: databases-orms
- [HubSpot](https://www.hubspot.com) — CRM used as the agent's second source · area: utilities

## Worth learning next

- Text-to-SQL agents over a semantic or federated layer versus many per-source tools: accuracy, token cost and permissions.
- Prompting for distributions when you need varied outputs (test data, alternatives, brainstorming) rather than raising temperature alone.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/hands-on-a-federated-query-engine
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cdeb968e6486d8)
