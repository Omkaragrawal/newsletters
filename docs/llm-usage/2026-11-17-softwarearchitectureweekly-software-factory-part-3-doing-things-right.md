---
title: "How to build a Software Factory and not screw up. Part 3: Doing things right"
source: "Software Architecture Weekly"
date: 2026-11-17
topic: llm-usage
tags: [coding-agents, adr, architecture-docs, design-review, nestjs]
link: "https://softwarearchitectureweekly.substack.com/p/how-to-build-a-software-factory-and-ce5"
---

## Summary

Part 3 of a series on running an AI "software factory" in production: how a team keeps coding agents from violating architecture and conventions in a NestJS/TypeScript modular monolith on AWS. The answer is a small set of agent-facing documents (architecture, conventions, ADRs, anti-patterns) plus a mandatory design-review phase before any code is written. The appendices share real snippets of their architecture.md and conventions.md.

## Key takeaways

- Feed agents four documents: `architecture.md` (stack, modules, patterns), `conventions.md` (coding rules, error model, testing, security), ADRs (past decisions and why), and a concrete anti-patterns list from past human reviews.
- ADRs let an AI reviewer catch decisions that look locally reasonable but contradict earlier business rules (e.g. a permission choice that broke free-trial limits).
- Every ticket, even a label change, goes through an agent-written design doc (current state, proposed design, data flow, open questions) that a human approves; humans gave feedback on ~20-30% of designs.
- Their conventions: explicit request/response DTOs on every controller, no NestJS `forwardRef` (extract a shared service instead), named domain error subclasses mapped to HTTP by a global filter, no mocking Postgres in integration tests.
- Events vs commands: in-process events for "something happened", SQS-backed commands for heavy or >29 s work that must survive restarts.
- Data pipeline pattern: bronze/silver/gold layers as Parquet in S3, metadata in DynamoDB, DuckDB doing SQL transitions directly over S3.

## Worth learning next

- Write an `architecture.md` + `conventions.md` + ADR set for one of your Node.js services and use it as agent context.
- Events vs commands split in Node.js: in-process emitters vs SQS/Kafka-backed command handlers.
