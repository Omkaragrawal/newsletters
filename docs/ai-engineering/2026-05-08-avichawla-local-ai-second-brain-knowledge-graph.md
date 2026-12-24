---
title: "Build Your Own 100% Local AI Second Brain"
source: "Daily Dose of Data Science"
date: 2026-05-08
topic: ai-engineering
tags: [rag, knowledge-graphs, retrieval, agent-memory, local-llm, benchmarks]
link: "https://blog.dailydoseofds.com/p/build-your-own-100-local-ai-second"
gmail_thread: "19e0471b815b02d4"
---

## Summary

Two parts. First, an interview-style puzzle: why a RAG system at 90% retrieval accuracy on 5k company docs drops to about 50% at 500k docs with the same retriever. The answer is embedding-space density: enterprise work produces clusters of related documents (Slack, Jira, Confluence, email about one decision), and as the corpus grows the one doc with the specific fact is crowded out of top-k by topically similar neighbours. Onyx's EnterpriseRAG-Bench measured vector search falling from 90.7% to 50.6% while BM25 fell only from 85.8% to 68.4%. Second, a walkthrough of Rowboat, an open-source local desktop app that turns Gmail, Calendar and meeting transcripts into an Obsidian-compatible Markdown knowledge graph of people, projects, decisions and deadlines, contrasted with Karpathy's compile-once "LLM wiki" pattern.

## Key takeaways

- Retrieval accuracy on a small test corpus says little about production: at 100x the documents, dense retrieval lost about 40 points while BM25 lost about 17, and recall fell monotonically with neighbourhood density. Test at realistic volume and measure density.
- Enterprise corpora cluster: one decision spawns many near-duplicate-topic docs that each hold a different fact (decision, deadline, spec, request), so semantic similarity alone ranks the wrong one; hybrid lexical plus dense retrieval holds up better.
- A wiki of summaries suits stable concepts (research); work context needs a graph of typed entities (people, decisions, commitments, deadlines) with backlinks, because facts change across threads.
- Rowboat reads a single `Today.md` first and then only the entity files a query touches, so query cost stays flat as the vault grows; entities are created only after enough evidence to avoid polluting the graph with spam senders.
- Everything is plain Markdown in `~/.rowboat/`; models are bring-your-own (Ollama for fully local, or a hosted key), and Google access uses your own OAuth client.

## Links

- [EnterpriseRAG-Bench: A RAG Benchmark for Company Internal Knowledge](https://arxiv.org/abs/2605.05253) — Onyx's paper and open dataset of 500k+ synthetic enterprise docs across Slack, Gmail, Jira, GitHub, Confluence and more, with noise such as misfiled docs and conflicting versions; runs retrievers from 5k to 500k docs. (not read: fetch limit)
- [EnterpriseRAG-Bench (Onyx)](https://onyx.app/enterpriserag-bench) — Benchmark page with the dataset and evaluation harness. (not read: fetch limit)
- [rowboatlabs/rowboat](https://github.com/rowboatlabs/rowboat) — Apache-2.0 local AI coworker that builds a Markdown knowledge graph from mail, calendar and meetings, with live notes and scheduled agents. (not read: fetch limit)
- [Rowboat downloads](https://rowboatlabs.com/downloads) — Desktop builds for macOS, Windows and Linux. (not read: fetch limit)

## Packages and tools

- [Rowboat](https://github.com/rowboatlabs/rowboat) — Local desktop app turning email, calendar and meeting notes into an Obsidian-compatible knowledge graph. · area: ai-llm
- [Obsidian](https://obsidian.md/) — Markdown notes app used to browse Rowboat's vault. · area: utilities
- [Ollama](https://github.com/ollama/ollama) — Runs open models locally; Rowboat's fully local option. · area: ai-llm
- [LM Studio](https://lmstudio.ai/) — Desktop app for running local models behind an OpenAI-style API. · area: ai-llm
- [Fireflies](https://fireflies.ai/) — Meeting transcription service Rowboat can ingest. · area: ai-llm
- [Granola](https://www.granola.ai/) — Meeting notes app Rowboat can ingest. · area: ai-llm
- [ElevenLabs](https://elevenlabs.io/) — Text-to-speech API used for Rowboat's voice summaries. · area: ai-llm
- [Deepgram](https://deepgram.com/) — Speech-to-text API for voice input. · area: ai-llm
- [Exa](https://exa.ai/) — Web search API for agent research. · area: ai-llm
- [Composio](https://github.com/ComposioHQ/composio) — Tool integration layer for agents. · area: ai-llm

## Worth learning next

- Hybrid retrieval (BM25 plus dense, with reranking) and how to measure recall as a corpus grows.
- Entity and relation extraction for building a knowledge graph from your own team's tickets and docs.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/build-your-own-100-local-ai-second
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e0471b815b02d4)
