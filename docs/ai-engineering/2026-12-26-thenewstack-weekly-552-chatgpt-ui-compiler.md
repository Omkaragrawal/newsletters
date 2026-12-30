---
title: "The New Stack Weekly #552: ChatGPT outgrew Markdown. So OpenAI built a compiler."
source: "The New Stack"
date: 2026-12-26
topic: ai-engineering
tags: [generative-ui, ai-security, formal-verification, hybrid-search, digest]
link: ""
gmail_thread: "1a2b2f155b880a97"
---

## Summary

The New Stack's weekly update. The lead story explains how OpenAI built a compiler so ChatGPT can render interactive interfaces mid-answer, because Markdown was too limited and raw HTML too slow. Other essential reads: Google's Gemini Titanium security model finding 100+ zero-days in 48 hours, Anthropic's Rust-like verified language Rattle, Microsoft's agent-governance pitch at Ignite 2026, agent observability at OpenSearchCon, Elastic's case for one-request hybrid search, SAP on agent context, and a podcast on the CNCF Tech Radar.

## Key takeaways

- Generative UI needs its own intermediate format: OpenAI found Markdown too weak and HTML too slow to stream, so it compiles a more structured UI description that ChatGPT can emit mid-answer (bike assembly guides, interactive charts).
- AI is now a real force in vulnerability discovery: researchers with 48 hours of Gemini Titanium access found more than 100 zero-days, and Microsoft says agents can exploit a flaw in under 15 minutes, which pushes defenders toward observability at every layer.
- Formal verification is moving into the build: Anthropic's Rattle aims to prove AI-generated code correct down to machine code, with a catch the article discusses.
- Stitched-together search stacks (separate keyword and vector systems) work for pilots, not production; Elastic argues for keyword and vector retrieval in a single request.
- Enterprise agents depend on business context that often lives outside any one vendor's system, as SAP's own executives concede.

## Links

### TNS essential reads

- [ChatGPT outgrew Markdown, and HTML was too slow. So OpenAI built a compiler for a more intelligent UI](https://thenewstack.io/chatgpt-intelligent-ui-compiler/) — OpenAI engineers explain how ChatGPT builds interfaces in the middle of an answer. (not read: from issue text)
- [Google gave researchers 48 hours with Gemini Titanium — they found more than 100 zero-days](https://thenewstack.io/gemini-titanium-cybersecurity-model/) — Scores, cost and access terms for Google's cybersecurity model. (not read: from issue text)
- [Anthropic built a programming language to verify AI-generated code — but there's a catch](https://thenewstack.io/anthropic-rattle-verified-language/) — Rattle, a Rust-like language that folds formal verification into the build. (not read: from issue text)
- [Microsoft takes on the challenge of governing AI agents at scale](https://thenewstack.io/microsoft-ignite-2026-agentic-observability/) — Microsoft's Ignite 2026 pitch for agent observability at every layer. (not read: from issue text)
- [Developers are putting AI agents to work. Can they see the full picture?](https://thenewstack.io/opensearchcon-2027-europe-speaker-proposals/) — OpenSearchCon Europe's focus on monitoring and troubleshooting agents in production. (not read: from issue text)
- [The stitched-together AI search pilot is dead. Here's what comes next.](https://thenewstack.io/elasticsearch-hybrid-vector-search/) — Elastic's case for combined keyword and vector retrieval in one Elasticsearch request. (not read: from issue text)
- ["It's never just SAP": what SAP's own executives really think about AI agent context](https://thenewstack.io/sap-agents-business-context/) — SAP executives on how much of the context agents need sits in other systems. (not read: from issue text)

### Podcast

- [Why a boring tool can be a developer's first choice](https://thenewstack.io/cncf-tech-radar-2026/) — CNCF's Bob Killen and SlashData's Liam Bollmann-Dodd on the new CNCF Tech Radar, how developers choose tools, and why cloud-native developers use AI more. (not read: from issue text)

## Packages and tools

- [Elasticsearch](https://www.elastic.co/elasticsearch) — Search engine now pitched for hybrid keyword plus vector retrieval in a single request. · area: databases-orms
- [OpenSearch](https://opensearch.org/) — Open-source search and analytics suite; its community is focusing on agent observability. · area: observability

## Worth learning next

- Hybrid search (BM25 plus vectors with reciprocal rank fusion) for a RAG backend, and when one engine beats two.
- How structured, streamable UI schemas work, as a pattern for APIs that return rich agent output to a frontend.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2b2f155b880a97)
