---
title: "How to build a Software Factory and not screw up. Part 3: Doing things right"
source: "Software Architecture Weekly"
date: 2026-11-17
topic: llm-usage
tags: [coding-agents, adr, architecture-docs, design-review, nestjs]
link: "https://softwarearchitectureweekly.substack.com/p/how-to-build-a-software-factory-and-ce5"
gmail_thread: "1a1ea4edf74731d4"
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

## Links

- [How to Build a Software Factory and Not Fuck Up. Part 1: Why](https://softwarearchitectureweekly.substack.com/p/how-to-build-a-software-factory-and) — The series opener: once AI can do every step of delivery, the hand-off-heavy flow stops working and engineers focus on requirements, system design and production debugging.
- [How to build a Software Factory and not screw up. Part 2: Doing the right thing](https://softwarearchitectureweekly.substack.com/p/how-to-build-a-software-factory-and-14e) — The previous part, on clear task definitions, formal acceptance criteria and ticket templates so the factory asks instead of guessing.

## Packages and tools

- [NestJS](https://www.npmjs.com/package/@nestjs/core) — Node.js framework for the team's TypeScript modular monolith. · area: web-frameworks
- [@nestjs/event-emitter](https://www.npmjs.com/package/@nestjs/event-emitter) — NestJS module for in-process domain events ("something happened"). · area: web-frameworks
- [class-validator](https://www.npmjs.com/package/class-validator) — Decorator-based validation for the explicit request and response DTOs on every controller. · area: data-validation
- [Drizzle ORM](https://www.npmjs.com/package/drizzle-orm) — TypeScript SQL ORM used for Postgres access. · area: databases-orms
- [PostgreSQL](https://www.postgresql.org/) — Main relational database; their conventions forbid mocking it in integration tests. · area: databases-orms
- [Passport](https://www.npmjs.com/package/passport) — Node.js authentication middleware used with NestJS. · area: security
- [Auth0](https://auth0.com/) — Hosted identity provider behind sign-in. · area: security
- [Stripe](https://www.npmjs.com/package/stripe) — Stripe's Node.js SDK for billing. · area: utilities
- [AWS Encryption SDK](https://www.npmjs.com/package/@aws-crypto/client-node) — Client-side envelope encryption library used with KMS. · area: security
- [Sentry](https://www.npmjs.com/package/@sentry/node) — Error and performance monitoring SDK for Node.js. · area: observability
- [Valkey](https://valkey.io/) — Open-source Redis-compatible in-memory store used for caching. · area: databases-orms
- [DuckDB](https://duckdb.org/) — Embedded analytical database that runs SQL directly over Parquet files in S3 through its httpfs extension. · area: databases-orms
- [Apache Parquet](https://parquet.apache.org/) — Columnar file format for the bronze, silver and gold data layers. · area: databases-orms
- [Terraform](https://www.terraform.io/) — Infrastructure as code for the AWS setup. · area: devops-infra
- [AWS Fargate](https://aws.amazon.com/fargate/) — Serverless containers on ECS that run the monolith. · area: devops-infra
- [AWS Lambda](https://aws.amazon.com/lambda/) — Serverless functions for parts of the workload. · area: devops-infra
- [Amazon SQS](https://aws.amazon.com/sqs/) — Queue behind commands for heavy or long (over 29 seconds) work that must survive restarts. · area: messaging-queues
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — Key-value store holding pipeline metadata. · area: databases-orms
- [Amazon S3](https://aws.amazon.com/s3/) — Object storage for the Parquet data lake. · area: devops-infra
- [AWS KMS](https://aws.amazon.com/kms/) — Managed encryption keys used with the Encryption SDK. · area: security
- [Amazon API Gateway](https://aws.amazon.com/api-gateway/) — Managed HTTP API front door in their AWS stack. · area: http-networking
- [DynamoDB Local](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DynamoDBLocal.html) — Local DynamoDB emulator for tests. · area: testing
- [S3Mock](https://github.com/adobe/S3Mock) — Local S3-compatible server for integration tests. · area: testing

## Worth learning next

- Write an `architecture.md` + `conventions.md` + ADR set for one of your Node.js services and use it as agent context.
- Events vs commands split in Node.js: in-process emitters vs SQS/Kafka-backed command handlers.

## Source

- Issue on the web: https://softwarearchitectureweekly.substack.com/p/how-to-build-a-software-factory-and-ce5
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1ea4edf74731d4)
