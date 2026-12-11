---
title: "Data Products: The Backend Engineer's New Prime Directive"
source: "The Backend Developers"
date: 2026-11-06
topic: architecture
tags: [data-pipelines, schema-evolution, data-modeling, ci-cd, career-growth]
link: "https://thebackenddevelopers.substack.com/p/data-products-the-backend-engineers"
---

## Summary

Argues that the backend/data engineering split has collapsed: the team that produces data (an ingestion service, a billing microservice) now owns that data as a product, including its schema, freshness and quality. It walks through the four Data Mesh principles, explains data contracts as the enforcement mechanism, and shows a Great Expectations suite plus a CI validation step that fails the pipeline when the contract is broken. The closing point is that application boilerplate is being commoditised by AI, while trusted, governed data is the durable asset.

## Key takeaways

- A data product is a dataset with an owner, discoverability and explicit guarantees (quality, freshness, trust), not just a table someone else cleans up.
- Data Mesh's four principles: domain ownership, data as a product, a self-serve platform, and federated computational governance (global standards, local autonomy).
- A data contract bundles schema, ownership (who gets paged) and operational guarantees such as a freshness SLA and quality rules.
- Choose a schema-evolution policy explicitly: "evolve" auto-adds compatible columns, "freeze" fails on any incompatible change; use write-audit-publish so a schema change is tested against consumers before release.
- Run contract validation (null checks, types, regex with a `mostly` threshold, freshness window) in CI/CD or as a step in the Airflow/Dagster/Prefect DAG, and exit non-zero on violation.
- The mature stack: dbt for transformations, Great Expectations or Soda Core for validation, Airflow/Dagster/Prefect for orchestration.
- The hard part is organisational: domains must accept accountability for their data, or the tooling does not help.

## Worth learning next

- Kafka Schema Registry compatibility modes as a data contract for events produced by Node.js services.
- Adding a data-quality gate (Soda Core or Great Expectations) to a CI pipeline for a webhook ingestion service.
