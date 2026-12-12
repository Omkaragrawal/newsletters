---
title: "TDS Daily: 40 translation systems, one hard test (plus DuckDB vs Athena on 316 GB)"
source: "Towards Data Science"
date: 2026-12-12
topic: ai-engineering
tags: [agents, context-engineering, local-llms, duckdb, evaluation]
link: "https://towardsdatascience.com/i-tested-40-translation-systems-local-llms-kept-up-until-the-hard-cases/"
gmail_thread: "1a26757affd0e998"
---

## Summary

A Towards Data Science daily digest. The headline pieces test 40 translation systems (local LLMs keep up until the hard cases), benchmark DuckDB against Athena v3 on 316 GB of TPC-DS Parquet, and list eight silent bugs in AI agent harnesses. A featured New Stack piece explains why giving agents more data can make them less reliable.

## Key takeaways

- More context isn't always better: in Chroma's 2025 "Context Rot" report every one of 18 models got worse as input grew. Agents feel it most, because one task can make a dozen retrieval calls and an early mistake carries forward.
- The suggested fixes: combine keyword and vector search, rank in phases and select passages rather than whole documents, and measure relevance and sufficiency separately.
- Local LLMs can match hosted translation systems on easy text; the gap shows on hard cases, so evaluate on the hard tail, not the average.
- DuckDB Scales, a distributed preview of DuckDB on AWS, beat provisioned Athena v3 on 316 GB of TPC-DS Parquet, most clearly at the larger scale; it is still a preview, so test before relying on it in production.
- Agent harnesses fail silently; the featured article catalogues eight such bugs with fixes (worth reading in full).

## Links

- [I Tested 40 Translation Systems. Local LLMs Kept Up Until the Hard Cases](https://towardsdatascience.com/i-tested-40-translation-systems-local-llms-kept-up-until-the-hard-cases/) — Scores 27 local models and 13 cloud services with several quality metrics; Gemma 4 31B led the local models and held up on ordinary text, but cloud models pulled ahead on nuanced, hard passages, so the choice depends on privacy, hardware and how hard your text is.
- [DuckDB Scales vs. Athena v3 on 316 GB of Parquet, Tested](https://towardsdatascience.com/duckdb-scales-vs-athena-v3-on-316-gb-of-tpc-ds-parquet-tested/) — Sets up both engines on AWS and runs TPC-DS at small and large scale; DuckDB Scales, which distributes queries, beat provisioned Athena v3, especially on the bigger data, though it is still a preview.
- [Code, Not Prompts, Fixed 8 Silent Failures in My AI Agent Harness](https://towardsdatascience.com/ai-agent-harness-failures-8-silent-bugs-and-the-code-that-fixed-them/) — Lists eight quiet bugs in the author's open-source qikly test-automation harness, with symptoms, causes and fixes such as call timeouts, classifying errors before retrying and keeping acceptance criteria away from the coding agent; most were plumbing, not model, problems.
- [Mumbai Built on 150 Hectares of Sea Since 1988. Mangroves Spread Over 830.](https://towardsdatascience.com/i-measured-mumbais-reclaimed-land-from-space-mangroves-grew-55-more/) — Uses Sentinel-2 and Landsat imagery to measure land reclaimed from the sea around Mumbai, much of it for the Coastal Road, and finds mangrove cover grew far more.
- [Why an AI Agent's First Fix Failed Its Test (PipelineSleuth)](https://towardsdatascience.com/why-an-ai-agents-first-fix-failed-its-test-pipelinesleuth/) — An agent that diagnoses data pipeline failures with ten tools, proposes a patch for human approval and tests it with pytest in Docker; its first fix renamed a column in one function while the test called another, so the same error came back.
- [Why giving AI agents more data can actually make them less reliable](https://thenewstack.io/ai-agent-data-reliability/) — The New Stack argues relevance beats volume: longer contexts make the right facts harder to find, so combine retrieval methods, constrain and rank results more carefully, and measure relevance and sufficiency.
- [I Ran 319 Million Words of Hansard Through Python. The Turning Point Didn't Hold Up.](https://towardsdatascience.com/hansard-text-analysis-shows-how-representation-changed-18301928/) — Text analysis of British parliamentary debates from 1830 to 1928 tracks how talk of representation moved from property qualifications to women and class, and warns that gaps in the archive can fake a turning point.
- [AI wrote the code. Can your test data tell you if it works?](https://thenewstack.io/protecting-enterprise-ai-data/) — The New Stack on why teams struggle to get realistic, privacy-safe test data, and why keeping referential integrity across masked data matters for testing AI-written code.
- [Parse Long PDFs Without Breaking Tables Using Unlimited-OCR-2](https://codecut.insightmediagroup.io/unlimited-ocr-2-long-pdf-tables-quick) — CodeCut tries Baidu's open-source Unlimited-OCR-2, which reads several pages per request so tables split across pages are merged, and runs on an ordinary laptop.

## Packages and tools

- [DuckDB](https://duckdb.org/) — In-process analytical SQL database; DuckDB Scales is its distributed preview on AWS. · area: databases-orms
- [Amazon Athena](https://aws.amazon.com/athena/) — AWS serverless SQL query service over S3, the comparison engine. · area: databases-orms
- [qikly](https://github.com/gal-a/qikly) — Open-source Python tool for spec-driven test automation with coding agents. · area: testing
- [pytest](https://pytest.org/) — Python test framework PipelineSleuth uses to check its patches. · area: testing
- [Docker](https://www.docker.com/) — Containers that isolate the copy of the project where patches are tested. · area: devops-infra
- [Chroma](https://www.trychroma.com/) — Vector database company whose Context Rot report shows models degrade as input grows. · area: databases-orms
- [Unlimited-OCR-2](https://codecut.insightmediagroup.io/unlimited-ocr-2-long-pdf-tables-quick) — Baidu's open-source multi-page document parsing model. · area: ai-llm

## Worth learning next

- Hybrid search (BM25 plus vectors) with reranking for a RAG feature, and separate metrics for relevance and sufficiency.
- Try DuckDB on S3 Parquet exports as a cheap analytics path next to Athena.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a26757affd0e998)
