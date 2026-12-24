---
title: "Why Your Agent Remembers Everything and Understands Nothing"
source: "Daily Dose of Data Science"
date: 2026-08-05
topic: ai-engineering
tags: [agent-memory, knowledge-graphs, llm-routing, graphs, ai-agents]
link: "https://blog.dailydoseofds.com/p/why-your-agent-remembers-everything"
gmail_thread: "19fce9f41e3a8c68"
---

## Summary

The main piece explains why fact-retrieval agent memory misses patterns that span several conversations, using a project assistant that stores three accurate blocker reports but cannot see that one delayed task causes all three. It walks through Zep's Observations feature: facts are reduced to (entity, entity, relation) signatures, conversations become nodes of an "episode graph" linked by shared signatures, connected components become clusters, and only then does one constrained LLM call write a name and summary. A short second item shows Plano, an open-source proxy that routes each prompt to a model by intent with only a `base_url` change. The issue opens with a sponsor slot.

## Key takeaways

- Better retrieval cannot surface an insight that was never stored as a unit: "unblock the auth refactor and three people move" lives in how facts connect across conversations, so tuning rerankers or top-k does not help.
- Cluster by graph topology, not embeddings: episodes that share an exact (entity, entity, relation) signature are linked, and transitive links put two conversations with no entity in common into one cluster through a bridging conversation.
- Keep the LLM out of the grouping decision: a deterministic algorithm picks the entities, episodes and time window; the model only writes prose, which keeps the result evidence-backed.
- Make derived insights read-only and regenerate them when new evidence fits, retiring them when evidence contradicts, so memory tracks the current state.
- Layered context: episodes (raw), facts (timestamped claims), entity summaries, observations (cross-cluster patterns); each answers a different kind of question.
- A rule like "flag any task three people mention" misses multi-hop causes (Clara's blocker was two hops from the root).
- Intent-based model routing at a proxy (code to a strong model, trivia to a cheap one) can be added without touching agent code; the author reports about a 2x lower bill on their own agent.

## Links

- [Graphiti](https://github.com/getzep/graphiti) — Zep's open-source Python library for time-aware knowledge graphs for agents: facts carry validity windows and are invalidated rather than deleted, with episode provenance, custom Pydantic entity types, hybrid retrieval and Neo4j, FalkorDB or Neptune backends.
- [Zep](https://www.getzep.com/) — Enterprise platform that gives agents governed access to business context and to skills learned from past runs.
- [Zep Observations docs](https://help.getzep.com/observations) — Observations are derived, evidence-backed patterns (preferences, commitments, recurring behaviour) built from clusters of related facts, listed per graph, fetched by UUID or searched via the SDK.
- [Plano](https://github.com/katanemo/plano) — AI-native proxy and data plane for agent apps that moves routing, guardrails and observability out of app code; routes by model name, alias or preference, runs via `planoai up` or Docker.
- [How to reduce LLM costs using model routing](https://www.dailydoseofds.com/p/how-to-reduce-llm-costs-by-50-60-using-model-routing/) — Walkthrough of putting Plano in front of the Hermes agent with model affinity so multi-step tasks stay on one model; the only hard number quoted is Coinbase's routing layer nearly halving spend, not a measured Plano saving.

## Packages and tools

- [Graphiti](https://github.com/getzep/graphiti) — Temporal knowledge-graph library for agent memory (Apache-2.0) · area: ai-llm
- [Zep](https://www.getzep.com/) — Managed agent memory and context platform with Observations · area: ai-llm
- [Plano](https://github.com/katanemo/plano) — Open-source LLM routing proxy with `planoai obs` live routing and cost view (Apache-2.0) · area: ai-llm

## Worth learning next

- Connected components and union-find, and how to use them over a fact graph built from Kafka or webhook events.
- Bi-temporal data modelling (valid time vs record time) for agent memory and audit logs.
- Model routing at a gateway versus in code, and how to measure the saving honestly.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/why-your-agent-remembers-everything
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fce9f41e3a8c68)
