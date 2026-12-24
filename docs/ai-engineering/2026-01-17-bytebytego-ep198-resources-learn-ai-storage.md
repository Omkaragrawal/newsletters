---
title: "EP198: Best Resources to Learn AI in 2026"
source: "ByteByteGo"
date: 2026-01-17
topic: ai-engineering
tags: [learning, prompt-engineering, storage, object-storage, cloud]
link: "https://blog.bytebytego.com/p/ep198-best-resources-to-learn-ai"
gmail_thread: "19bcccf0cf543015"
---

## Summary

ByteByteGo's weekly refresher with three short explainers. The first groups AI learning resources into books, research and engineering blogs, courses and YouTube channels, newsletters and landmark papers. The second lists core prompt engineering techniques and principles. The third maps the modern storage stack from CPU caches to cloud databases. The issue also mentions a talk with Cursor's cofounder at the Pragmatic Summit and promotes the authors' AI engineering cohort (not covered).

## Key takeaways

- Prompt hierarchy matters: system prompts set goals and guardrails, developer prompts set formatting and behaviour, user prompts carry the task; put rules at the level with the right authority.
- Core techniques: zero-shot (precise instruction), few-shot (input→output examples), chain-of-thought (zero-shot "think step by step" or few-shot worked examples) and role prompting; start simple, split big tasks, state format and success criteria, give just enough context.
- Storage layers, fastest to most managed: primary (L1-L3 cache, SRAM, DRAM, PMem; volatile), local (SSD, HDD, tape for archive), networked (SAN for blocks, NAS for files, object and distributed file systems), cloud (block: EBS/Azure Disks/GCP PD; object: S3/Blob/GCS; file: EFS/Azure Files/Filestore) and cloud databases (RDS, DynamoDB, Bigtable, Cosmos DB).
- Pick storage by access pattern: block for a VM's disk, file for shared POSIX access across instances, object for large unstructured data at scale, a managed database when you need queries and transactions.
- Papers worth knowing: Attention Is All You Need, Scaling Laws for Neural Language Models, InstructGPT, BERT and DDPM; books named include AI Engineering and Designing Machine Learning Systems.

## Links

- [EP198: Best Resources to Learn AI in 2026](https://blog.bytebytego.com/p/ep198-best-resources-to-learn-ai) — The issue itself; its only other links are a sponsor slot, a conference page and the authors' course, all left out. Resources it names (OpenAI Research, Anthropic Engineering, DeepMind blog, AI2, Stanford CS229/CS230, Two Minute Papers, The Batch, Ahead of AI) are not linked in the issue.

## Packages and tools

- [Amazon S3](https://aws.amazon.com/s3/) — Object storage for large unstructured data. · area: devops-infra
- [Amazon EBS](https://aws.amazon.com/ebs/) — Block storage volumes for EC2 instances. · area: devops-infra
- [Amazon EFS](https://aws.amazon.com/efs/) — Managed shared file storage for distributed apps. · area: devops-infra
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — Managed NoSQL key-value and document database. · area: databases-orms

## Worth learning next

- Structuring system vs developer vs user prompts in your own LLM API calls.
- Choosing between EBS, EFS and S3 for a Node.js service (uploads, shared config, logs).

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep198-best-resources-to-learn-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bcccf0cf543015)
