---
title: "How Uber Built a Genie to Answer Questions Correctly"
source: "ByteByteGo"
date: 2026-10-19
topic: ai-engineering
tags: [rag, embeddings, vector-search, llm-as-judge, case-study, kafka]
link: "https://blog.bytebytego.com/p/how-uber-built-a-genie-to-answer-051"
---

## Summary

Genie is Uber's internal Slack assistant for the roughly 45,000 platform-support questions engineers ask each month. Uber chose RAG over fine-tuning because it could launch from existing documentation and pick up doc changes without retraining. A Spark ETL pipeline pulls content from the internal wiki and Stack Overflow, chunks it with LangChain, embeds it and loads it into Uber's vector database. A Knowledge Service then retrieves passages and has the LLM answer with cited sources. Feedback flows through Kafka into Hive, and LLM-as-judge pipelines score both answers and the underlying documents.

## Key takeaways

- RAG was preferred because fine-tuning needs a large, varied training set and retraining whenever docs change; updating the index is enough with RAG.
- Keep the source URL with every chunk from ingestion onward so answers can cite sources later.
- Index building (Spark jobs, base index stored in blob storage, serving "leaf" machines that sync snapshots) is kept separate from live query serving.
- Each retrieved passage goes into the prompt as a separate sub-context with its URL, and the model must answer only from them and cite them; this reduces but does not remove hallucinations.
- Answers come with buttons for follow-up, resolved or escalate to a human; on escalation the bot goes quiet in the thread.
- Feedback has four categories (resolved, helpful, not helpful, not relevant) so partial help is not counted as failure; it goes through a Kafka topic into Hive and a dashboard.
- LLM-as-judge also grades the source documents and suggests fixes, since bad docs produce bad answers. In the first year: 154 channels, 70,000+ questions, 48.9% helpfulness and about 13,000 engineering hours saved. A request UUID passed through to the model gateway allows cost tracking.

## Worth learning next

- Building a RAG pipeline with chunking, embeddings and pgvector, with source citations, in Node.js
- Streaming feedback and evaluation events through Kafka for offline LLM-as-judge evals
