---
title: "Large Monorepo TypeScript Migration From Yelp"
source: "Hungry Minds"
date: 2026-09-28
topic: system-design
tags: [typescript, migration, monorepo, codemods, roundup]
link: "https://hungrymindsdev.substack.com/p/large-monorepo-typescript-migration"
gmail_thread: "1a0e8a6f528a1ada"
---

## Summary

A weekly engineering roundup whose main piece summarises Yelp's three-and-a-half-year migration of a 1.4M-line, 570+ package Flow monorepo to TypeScript without ever losing type safety. Yelp converted one package at a time from the deepest dependencies upward, used codemods for bulk conversion, generated Flow-compatible headers from new TypeScript packages so the two type systems could coexist, dogfooded on ~90 foundational packages first, and scored packages by how many downstream packages they unblock. Other items: AI cost economics, Dropbox using MCP for threat modelling in code review, Shopify checkout blocks moving to Polaris web components, saving 100 TB of RAM with Rust, model releases, and a Rust `parking_lot` mutex tip.

## Key takeaways

- For a large type-system migration, convert leaves first and generate compatibility headers back to the old system so mixed code always typechecks.
- Prioritise conversion by graph analysis: the packages that unblock the most dependents go first.
- Never accept a drop in type coverage; Yelp went from 83% (Flow) to 96% (TypeScript) with ~6,000 `@ts-expect-error` across 1.4M lines and one brief typecheck outage.
- A monorepo lets one PR update the toolchain everywhere; small packages made each conversion a day or two of work.
- `parking_lot::Mutex` plus `Arc` removes poisoning and can cut contention in read-heavy Rust services.

## Links

- Migrating a large Flow monorepo to TypeScript (Yelp) — the migration write-up summarised above (not read: from issue text).
- Upgrading Checkout Blocks app to Polaris web components (Shopify) — five checkout extensions moved to remote-dom and web components, shrinking bundles (not read: from issue text).
- How Dropbox uses MCP and Dash to close the design-to-code security gap — agentic threat modelling during code review (not read: from issue text).
- Saving another 100TB of RAM with math (and Rust) — memory savings through better data layout (not read: from issue text).
- pgsql-test: Real Postgres Testing for Faster Development Loops — testing against real Postgres quickly (not read: from issue text).
- Brownfield agentic engineering — guardrails for using agents on existing codebases (not read: from issue text).
- Tokenmaxxing, Promomaxxing, and Misaligned Incentives in Tech (Engineer's Codex) — incentives that reward visible activity over impact (not read: from issue text).
- [Large Monorepo TypeScript Migration From Yelp](https://hungrymindsdev.substack.com/p/large-monorepo-typescript-migration) — the issue itself; article links were tracking redirects that could not be resolved.

## Packages and tools

- [flowgen](https://www.npmjs.com/package/flowgen) — Generates Flow type definitions from TypeScript declarations. · area: build-tooling
- [Lerna](https://lerna.js.org/) — JavaScript monorepo tool used for repo-wide toolchain updates. · area: build-tooling
- [parking_lot](https://crates.io/crates/parking_lot) — Rust synchronisation primitives without mutex poisoning. · area: utilities

## Worth learning next

- Writing codemods with jscodeshift or ts-morph.
- Measuring and enforcing type coverage in CI.

## Source

- Issue on the web: https://hungrymindsdev.substack.com/p/large-monorepo-typescript-migration
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0e8a6f528a1ada)
