---
title: "Build a Jev-powered Agentic RAG"
source: "Daily Dose of Data Science"
date: 2026-10-23
topic: ai-engineering
tags: [agentic-rag, reranking, multimodal, human-in-the-loop, pgvector]
link: "https://blog.dailydoseofds.com/p/build-a-jev-powered-agentic-rag"
gmail_thread: "1a165dae2bb7ac16"
---

## Summary

The issue walks through a support-desk RAG system that checks whether retrieved evidence is enough before it answers, and opens a ticket for a human when it is not. Text chunks and rendered page images are embedded into the same vector space with a multimodal embedding model, so a text question can retrieve a page whose answer sits in a diagram or screenshot. An open-weight decision model (d1-3B, in the same family of ideas as Jev) reranks candidates and scores answerability; only candidates that clear a threshold reach the generation model. Rep replies to escalated tickets are saved back into the knowledge base. The backend runs on a sponsor's Postgres-plus-pgvector platform, but the gate-then-generate-or-escalate pattern is the main lesson.

## Key takeaways

- Decision models return structured judgments (a choice, a score on a scale, or a yes/no probability) instead of free text, which suits relevance and answerability checks.
- Pipeline: embed question and any screenshot, search text chunks and page images separately, merge per page, rerank, then apply the answerability gate.
- If nothing passes, retry once with a wider search; if it still fails, open a ticket instead of calling the LLM, and log every decision.
- Keep text and image thresholds in a database table so they can be tuned without code changes.
- Index whole page images rather than extracted figures, because vector diagrams lose captions and context when pulled out.
- On 75 labelled questions, the decision gate had the best accuracy and was the only pipeline that held up on image-only questions; a BGE text reranker avoided wrong answers but escalated most image questions.

## Links

- [Why small models alone don't reduce inference costs](https://www.dailydoseofds.com/p/why-small-models-alone-dont-reduce-inference-costs/) — Argues that moving to small models does not lower cost by itself, because each model still occupies a GPU that is billed whether it is busy or idle. It explains why common servers such as vLLM and TEI make GPU sharing awkward, and walks through a retrieval pipeline that runs several small models on one GPU with the Superlinked Inference Engine.

## Packages and tools

- [SIE](https://github.com/superlinked/sie) — Superlinked's inference server that runs several models (embedder, reranker, extractor, OCR, generator) on one GPU, loading them on demand and evicting them when memory is needed; the issue reports 2,700 requests with 32 in flight and no failures. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine; the issue notes each instance still serves one model and one task. · area: ai-llm
- [InsForge](https://github.com/InsForge/InsForge) — Open-source backend platform bundling Postgres with pgvector, auth, storage, edge functions, real-time updates, email and a model gateway; the sponsor backend for the support desk. · area: databases-orms
- [insforge-skills](https://github.com/InsForge/insforge-skills) — Agent skills for Claude Code (insforge, insforge-cli, insforge-debug, insforge-integrations), installed with npx skills add. · area: ai-llm
- [@insforge/cli](https://www.npmjs.com/package/@insforge/cli) — InsForge's CLI for login, project linking and deploying the frontend. · area: cli-terminal
- [skills](https://www.npmjs.com/package/skills) — CLI used to add agent skill packages to a coding agent. · area: cli-terminal
- [pgvector](https://github.com/pgvector/pgvector) — Postgres extension storing the 768-dimension text and page-image vectors. · area: databases-orms
- [PostgreSQL](https://www.postgresql.org) — Database under InsForge, with row-level security scoping data per company. · area: databases-orms
- [Lightning AI Studio](https://lightning.ai) — Hosted GPU workspace used to serve the embedding and decision models on one NVIDIA L4. · area: devops-infra
- [FastAPI](https://fastapi.tiangolo.com) — Python web framework for the model server's embed, rerank and index endpoints. · area: web-frameworks
- [EmbeddingGemma](https://ai.google.dev/gemma) — Google's embedding model; version 2 maps text and images into one 768-dimension space for cross-modal search. · area: ai-llm
- [Liquid AI d1](https://www.liquid.ai) — Open-weight decision model family; d1-3B reranks text and page images and scores answerability. · area: ai-llm
- [Jev](https://vercel.com/ai-gateway/models/typesafe-ai/jev) — TypeSafe AI's decision model with Choice, Score and Noul (yes/no probability) question types. · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Coding agent that built the whole app from prompts. · area: ai-llm
- [Claude Haiku](https://www.anthropic.com/claude/haiku) — Vision model behind the InsForge model gateway that writes cited answers. · area: ai-llm
- [BGE reranker](https://github.com/FlagOpen/FlagEmbedding) — Reranker baseline that avoided wrong answers but escalated most image-only questions. · area: ai-llm

## Worth learning next

- Answerability or "insufficient evidence" gates as a guard against hallucinated RAG answers
- Multimodal embeddings and page-image indexing in pgvector
- Designing the human-review loop (ticket queue, real-time updates, feedback into retrieval) in a Node.js backend

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/build-a-jev-powered-agentic-rag
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a165dae2bb7ac16)
