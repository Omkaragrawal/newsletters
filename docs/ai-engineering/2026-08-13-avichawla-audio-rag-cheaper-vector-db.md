---
title: "[Hands-on] Audio RAG with 200x Cheaper Vector DB Costs"
source: "Daily Dose of Data Science"
date: 2026-08-13
topic: ai-engineering
tags: [rag, embeddings, speech-to-text, agent-observability, prompt-engineering]
link: "https://blog.dailydoseofds.com/p/hands-on-audio-rag-with-200x-cheaper-4f0"
gmail_thread: "19ff7bb201b17e3c"
---

## Summary

Three parts. First, a pointer to Comet's write-up on how Opik's Diagnostics feature finds agent failures that never raise an error, such as an agent retrying the same failing tool or burning reasoning turns for a worse answer. Second, a hands-on audio RAG build: transcribe audio with Speechmatics, embed the transcript with MongoDB's voyage-context-3 contextualized chunk embeddings, store and search in MongoDB Atlas Vector Search, orchestrate with LlamaIndex and answer with DeepSeek V3.2 through OpenRouter, wrapped in a Streamlit UI. Third, a guide to eight prompting techniques and which failure mode each fixes.

## Key takeaways

- To find silent agent failures at scale, let an agent run aggregate SQL over the trace store instead of reading traces one by one: every finding then comes with how often it happens. Opik dropped outlier-trace reading and per-trace pre-summaries because both were too slow and costly at volume.
- Contextualized chunk embeddings (voyage-context-3) embed each chunk with the whole document as context, unlike standard models that embed chunks in isolation; the issue claims about 200x lower vector DB cost for this setup.
- In audio RAG, retrieval quality starts at transcription: speaker-attributed transcripts that survive accents, noise and overlapping speech matter as much as the embedding model.
- Match the prompting technique to the failure: inconsistent format, use JSON prompting; shallow reasoning, chain of thought or ARQ; low diversity, verbalized sampling; unwanted content, negative prompting; missing expertise, a role prompt.
- Numbers quoted: "think step by step" lifted PaLM 540B on GSM8K from 17.7% to 78.7%; ARQ reached 90.2% instruction adherence vs 86.1% for CoT and 81.5% for direct prompting across 87 scenarios; verbalized sampling raised output diversity 1.6 to 2.1x and is independent of temperature.
- Put immutable rules in the system prompt; when system, developer and user instructions conflict, the model favours the higher level.
- JSON prompting works with any model because the schema lives in the prompt (about 90%+ compliance on capable models), unlike API-level structured outputs.

## Links

- [Debugging AI agents: how Opik Diagnostics finds silent failures](https://www.comet.com/site/blog/debugging-ai-agents/) — Comet explains that investigating outlier traces and splitting theory generation from confirmation across a cheap model both failed on cost and speed; what worked was a read-only ClickHouse sub-agent that turns questions into SQL over traces, spans and feedback scores, with limits of 180 s, 8 GB memory and 100,000 rows per query, reporting only issues that affect a meaningful share of traces.
- [Speechmatics](https://www.speechmatics.com/) — Speech-to-text APIs for recorded and live audio in 55+ languages, with speaker diarization, custom vocabulary and cloud, on-prem or on-device deployment.
- [LLMOps crash course, part 1](https://www.dailydoseofds.com/llmops-crash-course-part-1/) — Introduces AI engineering and LLMOps (keeping LLM apps reliable, secure and cost-effective in production), the three-layer AI app stack and how LLMs work.
- [3 prompting techniques for reasoning in LLMs](https://www.dailydoseofds.com/p/3-prompting-techniques-for-reasoning-in-llms/) — Chain of thought (simple, unchecked reasoning), self-consistency (sample several paths and vote, more compute) and tree of thoughts (explore and score branches, most compute).
- [JSON prompting for LLMs](https://www.dailydoseofds.com/p/json-prompting-for-llms/) — Writing prompts as structured fields makes outputs more consistent and easier to feed into code; the structure matters more than the syntax, so XML or Markdown can work too.
- [ARQ: a new structured reasoning approach for LLMs](https://www.dailydoseofds.com/p/arq-a-new-structured-reasoning-approach-for-llms/) — Attentive Reasoning Queries swap free-form reasoning for targeted questions answered as JSON fields (active guideline, tool needed, next step); 90.2% success vs 86.1% for CoT; used in the open-source Parlant framework.
- [Verbalized sampling in LLMs](https://www.dailydoseofds.com/p/verbalized-sampling-in-llms/) — Asking for several candidates with probabilities counters mode collapse from alignment, raising diversity 1.6 to 2.1x with no retraining, with bigger gains on larger models.

## Packages and tools

- [Opik](https://github.com/comet-ml/opik) — Open-source LLM and agent tracing and evaluation platform from Comet; adds Diagnostics for silent agent failures · area: observability
- [Speechmatics](https://www.speechmatics.com/) — Speech-to-text API with diarization for messy real-world audio · area: ai-llm
- [voyage-context-3](https://docs.voyageai.com/docs/contextualized-chunk-embeddings) — MongoDB/Voyage AI contextualized chunk embedding model · area: ai-llm
- [MongoDB Atlas Vector Search](https://www.mongodb.com/products/platform/atlas-vector-search) — Vector search inside MongoDB Atlas, used as the vector store · area: databases-orms
- [LlamaIndex](https://github.com/run-llama/llama_index) — Framework for building RAG and agent pipelines · area: ai-llm
- [OpenRouter](https://openrouter.ai/) — Single API across many LLM providers; used to serve DeepSeek V3.2 · area: ai-llm
- [Streamlit](https://github.com/streamlit/streamlit) — Python framework for quick data and chat UIs · area: frontend-ui
- [Parlant](https://github.com/emcie-co/parlant) — Open-source framework for customer-facing agents that uses ARQ reasoning · area: ai-llm

## Worth learning next

- Build agent observability that answers "how often" questions: export traces to ClickHouse or Postgres and query failure patterns (repeated tool calls, turn counts) in SQL.
- Compare contextualized chunk embeddings with plain chunk embeddings on your own documents for retrieval quality and index size.
- Add ARQ-style structured reasoning checklists to a Node.js agent that must follow business rules.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/hands-on-audio-rag-with-200x-cheaper-4f0
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ff7bb201b17e3c)
