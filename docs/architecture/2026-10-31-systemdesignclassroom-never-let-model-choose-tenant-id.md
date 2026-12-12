---
title: "Never Let the Model Choose the tenant_id"
source: "System Design Classroom"
date: 2026-10-31
topic: architecture
tags: [multi-tenancy, postgresql, authorization, rag, security]
link: "https://newsletter.systemdesignclassroom.com/p/never-let-the-model-choose-the-tenant-id"
gmail_thread: "1a191c8250d2bc5c"
---

## Summary

The post starts from a real multi-tenant SaaS leak: a refactor moved the tenant filter into a shared helper, which then returned every tenant's invoices. It passed review and staging, and a customer found it. It argues that AI widens the blast radius in three ways: assistants write `WHERE id = $1` without tenant filters, RAG retrieves whatever is semantically closest across tenants, and agents with broad credentials choose their own queries and can be prompt-injected. It recommends tiered isolation (pool, bridge, silo), enforcing isolation below the application, and checking every layer where a tenant can leak. The rule: the model decides what to look for, and your system decides whose data it can see.

## Key takeaways

- The three models are database per tenant, schema per tenant, and row-level with a `tenant_id`. Use them as tiers: pool (row-level) for the long tail, bridge (separate schemas or logical databases) for growing customers, and silo (dedicated instances) for enterprise. A separate database does not always mean separate infrastructure.
- Put `tenant_id` on every tenant-owned row, even in silo databases, so tenants can move between tiers without remodelling data.
- Let the database enforce isolation with row-level security bound to a trusted tenant context. Connect with a least-privileged role, check owner and admin bypass rules, and scope tenant context to the transaction, not the pooled connection, or it leaks into the next request.
- Use composite keys such as `PRIMARY KEY (tenant_id, id)` and `FOREIGN KEY (tenant_id, customer_id)` with `tenant_id NOT NULL`, so cross-tenant references are rejected. A nullable column quietly turns the check off.
- Bind the tenant to the authenticated caller on the server. Never trust a client-supplied tenant ID, and never let the model supply or override it. Give agents constrained tools instead of raw SQL access.
- Run cross-tenant break-in tests in CI (log in as A, request every resource of B, including exports and jobs). Put the tenant rules in your coding assistant's instructions, and back them with lint or CI checks.
- Leaks also happen around the database: caches (the 2023 ChatGPT cache bug), job queues, logs, search, storage, vector stores (OWASP LLM08) and agent tools.

## Links

- [Never Let the Model Choose the tenant_id](https://newsletter.systemdesignclassroom.com/p/never-let-the-model-choose-the-tenant-id) — The article itself, which has no outbound references. It walks from a refactor that leaked every tenant's invoices to how AI assistants, RAG retrieval and agents widen tenant leaks, and argues for pool, bridge and silo tiers with isolation enforced in the database and bound to the authenticated caller.

## Worth learning next

- PostgreSQL row-level security with a Node.js pool: setting `app.tenant_id` with `SET LOCAL` inside each transaction, and testing that policies cannot be bypassed.
- Tenant-scoped retrieval in RAG: metadata filters and per-tenant namespaces in vector databases, enforced on the server before ranking.
- Designing MCP or agent tools that take the tenant from the authenticated session rather than from model-generated arguments.

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/never-let-the-model-choose-the-tenant-id
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a191c8250d2bc5c)
