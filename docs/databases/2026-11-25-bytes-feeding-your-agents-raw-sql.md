---
title: "Bytes #541: Feeding Your Agents Raw SQL"
source: "Bytes"
date: 2026-11-25
topic: databases
tags: [sql, migrations, typescript, orm, ai-agents]
link: ""
---

## Summary

The lead story covers Reylo Migrate, Colin McDonnell's (zod, tRPC) declarative migration tool, which models the whole database in a single `schema.sql` file. Paired with Reylo's type inference from raw SQL via TypeScript's new content mapper feature, it pitches raw SQL plus checked migrations as a better fit than ORM DSLs, especially for coding agents. The rest of the issue is short links (an oxlint image-size plugin, model-based testing docs from Stately, Python supply-chain hardening) and a JS quirk.

## Key takeaways

- A declarative `schema.sql` acts as the single source of truth for tables, indexes, triggers, views, policies and extensions, instead of scattering triggers and policies across hand-written migrations.
- ORM DSLs limit how much of SQL you can use; the argument is that they also "kneecap" agents, which work better against plain SQL.
- Preflight checks: migrations run against a shadow database and the result is diffed against `schema.sql` before applying; dropping data or locking a table needs explicit approval.
- An optional lock file fixes migration order, so two PRs that both change the schema conflict in git instead of colliding in production.
- Spot the bug: `??` can't be mixed with `&&`/`||` without parentheses; write `(user && user.id) ?? fallback`, or better `user?.id ?? fallback`.

## Worth learning next

- Declarative schema migration tools for Postgres (e.g. Atlas, pg-schema-diff) versus migration-file ORMs like Prisma and Drizzle in Node.js.
- Typed raw-SQL approaches in TypeScript (pgtyped, Kysely) for agent-friendly data layers.
