---
title: "Build an automatic form-filling agent"
source: "Daily Dose of Data Science"
date: 2026-02-07
topic: ai-engineering
tags: [crewai, multi-agent, document-extraction, ocr, llm-routing, agent-infrastructure]
link: "https://blog.dailydoseofds.com/p/build-an-automatic-form-filling-agent"
gmail_thread: "19c34f452d3aaa65"
---

## Summary

The issue has two parts. The opener argues that agents need their "ONNX moment": building agents is now easy with LangGraph, CrewAI or LlamaIndex, but operating them (routing, guardrails, swapping models, feeding observability back into improvement) is hard, and frameworks that own that layer lock you in. It suggests splitting the inner loop (prompts, tools, reasoning) from the outer loop (routing, orchestration, guardrails, observability) and moving the outer loop into an infrastructure data plane such as Plano. The main tutorial builds a three-agent CrewAI flow that scans an identity document with Datalab OCR, maps the text to a YAML schema of tax-form fields, and fills the PDF form with semantic field matching, all driven by MiniMax M2.1 and shown in a Streamlit UI.

## Key takeaways

- Keep agent business logic (prompts, tools, reasoning) separate from operational plumbing (routing, guardrails, observability), so you can change models or frameworks without touching application code.
- Route between models with small purpose-built router models and plain-language preferences in config (for example "complex reasoning" to one model, "code generation" to another), instead of hand-written if/else chains.
- Define guardrails once as filter chains in the gateway and apply them to every agent, rather than re-implementing checks per framework.
- A reliable document pipeline splits the job: OCR to markdown, then an LLM that transforms the raw text into the exact field format a schema describes (value plus a semantic description per field), then a filler that matches fields semantically so you never need the PDF's internal field names.
- CrewAI Flows chain steps by having each step listen to the previous one and pass state forward (initialise, extract, prepare, fill), which keeps a multi-agent pipeline easy to follow and rerun.

## Packages and tools

- [Plano](https://github.com/katanemo/plano) — Apache-2.0 data plane (formerly Arch Gateway) between apps and agents/LLMs that handles model routing, orchestration and guardrail filter chains at the infrastructure level · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Multi-agent framework; Flows wire the scanner, transformer and filler agents together · area: ai-llm
- [Datalab](https://www.datalab.to/) — Document conversion (OCR to markdown) and AI form-filling API used as the agents' tools · area: ai-llm
- [Surya](https://github.com/datalab-to/surya) — Datalab's open-source OCR and layout model · area: ai-llm
- [MiniMax M2.1](https://www.minimax.io/) — The LLM that powers all three agents, chosen for speed and cost on structured-data tasks · area: ai-llm
- [Streamlit](https://github.com/streamlit/streamlit) — Python UI framework used for the demo front end · area: frontend-ui
- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent framework named as mature for building agents · area: ai-llm
- [LlamaIndex](https://github.com/run-llama/llama_index) — Agent and RAG framework named alongside LangGraph and CrewAI · area: ai-llm
- [ONNX](https://github.com/onnx/onnx) — Model interchange format used as the analogy for a framework-neutral agent layer · area: ai-llm

## Worth learning next

- Put an LLM gateway in front of a Node.js service's model calls (routing by task, one guardrail chain, per-route metrics) and measure how much code it removes.
- Schema-driven extraction: validate LLM output against a JSON or YAML schema before writing it into a form or database.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/build-an-automatic-form-filling-agent
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c34f452d3aaa65)
