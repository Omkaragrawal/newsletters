---
title: "Define Criticality Levels for Agents' Instructions"
source: "Daily Dose of Data Science"
date: 2026-01-07
topic: ai-engineering
tags: [agent-instructions, agent-guardrails, structured-reasoning, parlant, customer-facing-agents]
link: "https://blog.dailydoseofds.com/p/define-criticality-levels-for-agents"
gmail_thread: "19b956eee9a973f2"
---

## Summary

A short post on a tension in customer-facing agents: the more strictly an instruction is enforced, the more conversational nuance is lost. Compliance disclosures or medical redirects must never be skipped, while tone matching or upsell mentions should only nudge. Most agent setups enforce every instruction equally, and emphasising words in the prompt just stacks more bias on top of the bias any instruction already adds. The post shows Parlant's per-guideline criticality setting (LOW, MEDIUM, HIGH) and explains that it is enforced through Attentive Reasoning Queries, structured checkpoints that re-check active guidelines before the reply is generated. The sponsor slot (Factory) is left out.

## Key takeaways

- Give each agent rule an explicit priority instead of one flat system prompt: non-negotiable rules (legal disclosures, safety redirects) get strict enforcement, soft preferences (tone, brevity, loyalty-program mentions) only influence the reply.
- Prompt emphasis ("IMPORTANT", capitals) is a weak lever: merely including an instruction already biases the model, so shouting adds more bias rather than precise priority.
- In Parlant a guideline is a condition plus an action plus a criticality, for example `condition="Customer asks about medicines", action="Direct to healthcare provider", criticality=Criticality.HIGH`.
- Attentive Reasoning Queries replace free-form chain-of-thought with a fixed blueprint of targeted questions that restate the key instructions; in the paper's 87 test scenarios they reached 90.2% success versus 86.1% for chain-of-thought and 81.5% for direct answers.

## Links

- [Parlant on GitHub](https://github.com/emcie-co/parlant) — Apache 2.0 Python framework (`pip install parlant`, Python 3.10-3.14) for customer-facing support agents built from policies, procedures, tools and canned responses; the current README doesn't describe criticality levels, which the post covers.
- [Attentive Reasoning Queries (arXiv 2503.03669)](http://arxiv.org/abs/2503.03669) — Paper proposing ARQs: domain-specific structured queries that keep the LLM attending to instructions across multi-turn chats; 90.2% success in 87 Parlant scenarios versus 86.1% for CoT.

## Packages and tools

- [Parlant](https://github.com/emcie-co/parlant) — Open-source framework for controllable customer-facing agents with guidelines and criticality levels. · area: ai-llm

## Worth learning next

- Split an agent's system prompt into must-have rules checked by code or a verifier step and soft style hints, and measure rule adherence on a test set.
- Compare free-form chain-of-thought with a fixed checklist of verification questions for a support or onboarding agent.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/define-criticality-levels-for-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b956eee9a973f2)
