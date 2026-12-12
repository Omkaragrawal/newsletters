---
title: "RAG Explained Simply and Why Every Engineer Should Understand It"
source: "Cracking the Tech Interview"
date: 2026-10-16
topic: ai-engineering
tags: [rag, embeddings, vector-search, reranking, hybrid-search, evals]
link: "https://dglearning.substack.com/p/rag-explained-simply-and-why-every"
gmail_thread: "1a14247e81778793"
---

## Summary

This is a full introduction to retrieval-augmented generation for engineers. It explains the three problems RAG addresses (stale knowledge, hallucination and no access to private data) and splits the pipeline into an offline indexing phase (chunk, embed, store in a vector database) and an online query phase (embed the query, retrieve top-K chunks, add them to the prompt, generate). It compares RAG with fine-tuning, lists common production pitfalls, shows a minimal LangChain and Chroma pipeline that returns sources, and surveys advanced patterns such as hybrid search, GraphRAG, HyDE, reranking and agentic RAG. It closes by arguing that evaluation, not pipeline construction, is now the hardest part of running RAG.

## Key takeaways

- Keep indexing and query-time concerns separate, and always embed queries with the same model used for the documents.
- Use RAG when the model needs to know specific, changing facts and fine-tuning when it needs to behave differently; the two can be combined.
- Chunk on sentence, paragraph or section boundaries with roughly 10-20% overlap; fixed-size cuts lose context.
- Start with 3-5 retrieved chunks, measure, and add a cross-encoder reranker when answer quality matters more than latency.
- Hybrid search (dense vectors plus BM25, merged with reciprocal rank fusion) catches exact identifiers and error codes that embeddings miss.
- Tell the model explicitly to say it does not know when the answer is not in the context, and return sources so users can check.
- Measure retrieval recall separately from answer faithfulness with a ground-truth eval set (tools such as RAGAS), so changes to chunking or embeddings do not cause silent regressions.

## Links

- [RAG Explained Simply and Why Every Engineer Should Understand It](https://dglearning.substack.com/p/rag-explained-simply-and-why-every) — The article itself, which has no outbound content links: it explains indexing and query phases, compares RAG with fine-tuning, shows a small LangChain and Chroma pipeline, and surveys hybrid search, reranking, GraphRAG, HyDE, agentic RAG and evaluation.

## Packages and tools

- [LangChain](https://github.com/langchain-ai/langchain) — Framework used in the Python example for loading, splitting, embedding, storing and the retrieval chain · area: ai-llm
- [Chroma](https://www.trychroma.com/) — Local vector store used in the example pipeline · area: databases-orms
- [Pinecone](https://www.pinecone.io/) — Managed vector database listed as a storage option · area: databases-orms
- [Weaviate](https://weaviate.io/) — Vector database listed for storage and for built-in hybrid search · area: databases-orms
- [Qdrant](https://qdrant.tech/) — Vector database listed for storage and hybrid search · area: databases-orms
- [pgvector](https://github.com/pgvector/pgvector) — Postgres extension for vector search, described as enough for many production workloads · area: databases-orms
- [Elasticsearch](https://www.elastic.co/elasticsearch) — Search engine named for supporting hybrid BM25 plus vector search natively · area: databases-orms
- [OpenAI embeddings](https://platform.openai.com/docs/guides/embeddings) — text-embedding-3-small is the example embedding model for documents and queries · area: ai-llm
- [bge-large](https://huggingface.co/BAAI/bge-large-en-v1.5) — Open-source embedding model listed as an alternative · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent framework named for building agentic RAG · area: ai-llm
- [AutoGen](https://github.com/microsoft/autogen) — Microsoft multi-agent framework named for agentic RAG · area: ai-llm
- [GraphRAG](https://github.com/microsoft/graphrag) — Microsoft's knowledge-graph-based RAG approach, described as maturing from research · area: ai-llm
- [RAGAS](https://github.com/explodinggradients/ragas) — Evaluation framework for measuring retrieval and answer quality · area: ai-llm
- [TruLens](https://github.com/truera/trulens) — Another evaluation and tracing framework for RAG apps · area: ai-llm
- [Cohere Rerank](https://cohere.com/rerank) — Named as a production cross-encoder reranker · area: ai-llm
- [Jina Reranker](https://jina.ai/reranker/) — Named as another production reranker option · area: ai-llm

## Worth learning next

- Build a small RAG service in Node.js on Postgres with pgvector, then add BM25 hybrid search and compare recall.
- Set up a retrieval eval set and track recall and faithfulness in CI when changing chunk size or embedding model.

## Source

- Issue on the web: https://dglearning.substack.com/p/rag-explained-simply-and-why-every
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a14247e81778793)
