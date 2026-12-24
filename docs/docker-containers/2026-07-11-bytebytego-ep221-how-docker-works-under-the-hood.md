---
title: "EP221: How Docker Works Under the Hood"
source: "ByteByteGo"
date: 2026-07-11
topic: docker-containers
tags: [docker, containerd, namespaces, pagination, vector-databases, git]
link: "https://blog.bytebytego.com/p/ep221-how-docker-works-under-the"
gmail_thread: "19f51d241201edf3"
---

## Summary

ByteByteGo's weekly refresher with five short explainers: the path from `docker run` to a running Linux process, git merge versus rebase, twelve popular vector databases and when each fits, pagination strategies for large datasets, and how deep research features coordinate sub-agents. It opens with a sponsor slot for Render Workflows.

## Key takeaways

- `docker run` goes CLI → dockerd (API call, pulls the image if missing, builds the config) → containerd (lifecycle, builds an OCI bundle of config plus root filesystem) → runc (creates namespaces and mounts, starts the process, then exits).
- A container is an ordinary Linux process: namespaces isolate PIDs, network and mounts, cgroups cap CPU and memory, and the filesystem is read-only image layers under one writable layer; there is no guest OS or hypervisor.
- Offset pagination still reads every skipped row, so page 5,000 is slow; keyset pagination ("after ID 101") uses the index and costs the same at any depth.
- Continuation tokens hide cursor logic from clients but are bound to the original filters and sort; time-based pagination needs a tie-breaker field such as ID or rows sharing a timestamp get lost.
- Merge keeps commit IDs and branch history, so it suits shared branches; rebase rewrites commits into a linear history and belongs on your own branch before merging.
- Vector database picks by situation: pgvector if you already run Postgres, MongoDB Atlas Vector Search if you're on MongoDB, Redis for low-latency semantic caching, Chroma or LanceDB for local prototypes, Milvus or Vespa for very large scale, Pinecone for zero ops.
- Deep research systems plan and split the question, hand subtasks to tool-using sub-agents, then use a synthesiser agent to merge and de-duplicate and a citation agent to tie claims to sources.

## Packages and tools

- [Docker](https://www.docker.com/) — Container platform whose CLI and daemon start the chain. · area: devops-infra
- [containerd](https://github.com/containerd/containerd) — Container lifecycle manager that dockerd delegates to. · area: devops-infra
- [runc](https://github.com/opencontainers/runc) — Low-level OCI runtime that creates namespaces and starts the container process. · area: devops-infra
- [Pinecone](https://www.pinecone.io/) — Managed serverless vector database with native hybrid search. · area: databases-orms
- [Weaviate](https://weaviate.io/) — Vector database with built-in vectorisation and BM25 plus vector hybrid search. · area: databases-orms
- [Milvus](https://milvus.io/) — Distributed vector database with horizontal scaling and GPU support. · area: databases-orms
- [Qdrant](https://qdrant.tech/) — Rust vector search engine with dense, sparse and metadata filtering. · area: databases-orms
- [Chroma](https://github.com/chroma-core/chroma) — Embedded vector database for Python apps and local RAG prototypes. · area: databases-orms
- [pgvector](https://github.com/pgvector/pgvector) — Postgres extension for vector search with HNSW and IVF indexes. · area: databases-orms
- [FAISS](https://github.com/facebookresearch/faiss) — Meta's GPU-capable ANN library for custom retrieval. · area: ai-llm
- [Vespa](https://vespa.ai/) — Engine combining dense vectors, sparse retrieval and structured data for search and ranking. · area: databases-orms
- [MongoDB Atlas Vector Search](https://www.mongodb.com/products/platform/atlas-vector-search) — Vector search inside MongoDB collections. · area: databases-orms
- [Redis](https://redis.io/) — Vector search alongside caching, pub/sub and streams; good for semantic caching. · area: databases-orms
- [Elasticsearch](https://www.elastic.co/elasticsearch) — BM25 and vector search in one query engine. · area: databases-orms
- [LanceDB](https://github.com/lancedb/lancedb) — In-process, serverless vector database with multimodal support. · area: databases-orms
- [Render Workflows](https://render.com/) — Sponsor: task SDK with queuing, orchestration and retries for long-running jobs. · area: devops-infra

## Worth learning next

- Run a container by hand with runc or `unshare` and cgroups to see the isolation pieces directly.
- Implement keyset pagination with an opaque continuation token in a Node.js API on Postgres.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep221-how-docker-works-under-the
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f51d241201edf3)
