---
title: "How Uber Built a Genie to Answer Questions Correctly"
source: "ByteByteGo"
date: 2026-10-19
topic: ai-engineering
tags: [rag, embeddings, vector-search, llm-as-judge, case-study, kafka]
link: "https://blog.bytebytego.com/p/how-uber-built-a-genie-to-answer-051"
gmail_thread: "1a154ce5ca05a063"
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

## Links

- [Genie: Uber's Gen AI On-Call Copilot](https://www.uber.com/blog/genie-ubers-gen-ai-on-call-copilot/) — Uber Engineering's own post on Genie, a Slack bot that answers on-call questions with RAG over internal docs; since its September 2023 launch it has run in 154 channels, handled over 70,000 queries and saved an estimated 13,000 engineering hours.
- [Meet Michelangelo: Uber's Machine Learning Platform](https://www.uber.com/blog/michelangelo-machine-learning-platform/) — Uber's introduction to Michelangelo, its in-house machine-learning-as-a-service platform, walking through the model lifecycle from data management to prediction monitoring with UberEATS delivery-time estimates as the example.

## Packages and tools

- [Apache Spark](https://spark.apache.org/) — Distributed data processing engine; Uber runs Genie's ETL, embedding generation (custom Python functions) and index-building jobs on it. · area: databases-orms
- [LangChain](https://www.npmjs.com/package/langchain) — LLM application framework; Uber uses its text splitters to chunk wiki content before embedding. · area: ai-llm
- [OpenAI API](https://platform.openai.com/docs/guides/embeddings) — Hosted models; Genie uses an OpenAI embedding model to turn each chunk into a vector for similarity search. · area: ai-llm
- [Apache Kafka](https://kafka.apache.org/) — Event streaming platform that carries Slack feedback events from the Genie plugin to storage. · area: messaging-queues
- [Apache Hive](https://hive.apache.org/) — Data warehouse where feedback and recorded Genie context and responses land for dashboards and offline evaluation. · area: databases-orms

## Worth learning next

- Building a RAG pipeline with chunking, embeddings and pgvector, with source citations, in Node.js
- Streaming feedback and evaluation events through Kafka for offline LLM-as-judge evals

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-uber-built-a-genie-to-answer-051
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a154ce5ca05a063)
