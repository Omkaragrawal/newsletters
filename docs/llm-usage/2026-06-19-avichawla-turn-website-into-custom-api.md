---
title: "Turn Any Website Into a Custom API in Claude Code"
source: "Daily Dose of Data Science (Avi Chawla)"
date: 2026-06-19
topic: llm-usage
tags: [claude-code, web-scraping, agent-skills, reranking, embeddings, rag]
link: "https://blog.dailydoseofds.com/p/turn-any-website-into-a-custom-api"
gmail_thread: "19edcc8c757245eb"
---

## Summary

A sponsored walkthrough (Bright Data) on giving Claude Code real scraping ability. It explains why the built-in web_fetch (summarised by a small model, short quotes only), web_search (ranked results only) and plain curl (blocked, no JavaScript rendering) can't pull full page data, then installs Bright Data's open-source skills and CLI and has Claude Code generate a custom scraper with `brightdata scraper create`, test it, publish it as an API and wrap it in a Python trigger-and-poll script. The second half is a visual explainer comparing cross-encoders, bi-encoders and ColBERT for scoring sentence or query-document pairs.

## Key takeaways

- Claude Code's web_fetch returns a model-written summary with very short quotes, not the raw page, so it can't be used to extract full specs or thread content; you need a real scraping tool for that.
- An agent skill plus CLI lets the coding agent provision a new site-specific scraper on demand (create, verify on the same URL, publish as an API, repair when the layout changes) instead of relying on a fixed catalogue of extractors.
- Async scraping APIs follow a trigger-then-poll pattern: POST the URL list, get a response id, poll the dataset endpoint until records arrive, then write JSON.
- Cross-encoders read query and document together and are the most accurate, but need one forward pass per document, so they don't scale to large corpora (use them only for reranking a shortlist).
- Bi-encoders embed query and documents separately so document vectors can be precomputed, at the cost of losing token-level interaction.
- ColBERT keeps separate encoding (offline document embeddings) but adds late interaction: for each query token take the max dot product over document tokens and sum those maxima (MaxSim).

## Links

- [Bright Data CLI and skills](https://github.com/brightdata/cli) — Official command-line tool for scraping, search and structured extraction, installed with npm or a curl script; its `scraper create`, `run`, `heal` and `approve` commands build and maintain AI-generated scrapers backed by Scraper Studio.
- [Bright Data Scraper Studio](https://brightdata.com/products/web-scraper/studio) — Dashboard where you describe a site and fields in plain language to generate, publish and repair a custom scraper API. (not read: fetch limit)
- [Bi-encoders and Cross-encoders for Sentence Pair Similarity Scoring](https://www.dailydoseofds.com/bi-encoders-and-cross-encoders-for-sentence-pair-similarity-scoring-part-1/) — Part 1 of the series with implementation, comparing the two pair-scoring architectures. (not read: fetch limit)
- [AugSBERT for Sentence Pair Similarity Scoring](https://www.dailydoseofds.com/augsbert-bi-encoders-cross-encoders-for-sentence-pair-similarity-scoring-part-2/) — Part 2: using a cross-encoder to label extra pairs that then train a better bi-encoder. (not read: fetch limit)
- [A Crash Course on Building RAG Systems, Part 1](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-1-with-implementations/) — Start of the RAG crash course that this pair-scoring discussion feeds into. (not read: fetch limit)
- [A Crash Course on Building RAG Systems, Part 8 (ColBERT and ColBERTv2)](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-8-with-implementation/) — Deep dive with code on ColBERT late interaction for improving retrieval in RAG. (not read: fetch limit)

## Packages and tools

- [@brightdata/cli](https://www.npmjs.com/package/@brightdata/cli) — Bright Data CLI (`bdata`/`brightdata`) for scraping, search and AI-generated custom scrapers. · area: cli-terminal
- [brightdata/skills](https://github.com/brightdata/skills) — Agent skills for Claude Code covering scraping, search, data feeds and MCP orchestration, added with `npx skills add brightdata/skills`. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent; its built-in web_fetch and web_search are limited for scraping. · area: ai-llm
- [ColBERT](https://github.com/stanford-futuredata/ColBERT) — Late-interaction retrieval model and library. · area: ai-llm

## Worth learning next

- Two-stage retrieval in a Node.js RAG service: bi-encoder recall, then cross-encoder or ColBERT rerank.
- Trigger-and-poll async job APIs and how to add backoff and timeouts to the polling loop.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/turn-any-website-into-a-custom-api
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19edcc8c757245eb)
