---
title: "Bytes #541: Feeding Your Agents Raw SQL"
source: "Bytes"
date: 2026-11-25
topic: databases
tags: [sql, migrations, typescript, orm, ai-agents]
link: "https://bytes.dev/archives/541"
gmail_thread: "1a213b610f354424"
---

## Summary

The lead story covers Reylo Migrate, Colin McDonnell's (zod, tRPC) declarative migration tool, which models the whole database in a single `schema.sql` file. Paired with Reylo's type inference from raw SQL via TypeScript's new content mapper feature, it pitches raw SQL plus checked migrations as a better fit than ORM DSLs, especially for coding agents. The rest of the issue is short links (an oxlint image-size plugin, model-based testing docs from Stately, Python supply-chain hardening) and a JS quirk.

## Key takeaways

- A declarative `schema.sql` acts as the single source of truth for tables, indexes, triggers, views, policies and extensions, instead of scattering triggers and policies across hand-written migrations.
- ORM DSLs limit how much of SQL you can use; the argument is that they also "kneecap" agents, which work better against plain SQL.
- Preflight checks: migrations run against a shadow database and the result is diffed against `schema.sql` before applying; dropping data or locking a table needs explicit approval.
- An optional lock file fixes migration order, so two PRs that both change the schema conflict in git instead of colliding in production.
- Spot the bug: `??` can't be mixed with `&&`/`||` without parentheses; write `(user && user.id) ?? fallback`, or better `user?.id ?? fallback`.

## Links

### The Main Thing

- [Reylo Migrate](https://reylo.dev/blog/reylo-migrate) — Colin McDonnell's announcement of SQL-first schema modeling and migrations for Postgres, MySQL and SQLite: one `schema.sql` tracks tables, indexes, functions and more, migrations are preflighted on a shadow database, and an optional lockfile enforces order.
- [TypeScript 7.1 Beta: content mappers](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1-beta/#content-mappers) — The section of the 7.1 beta post on content mappers, the plugin type that maps non-TS files into virtual TypeScript; the wider post also covers import attributes, an ES2026 target and a new API.
- [Colin McDonnell on DSLs and agents (X post)](https://x.com/colinhacks/status/2125099845241496045) — The post behind the "kneecaps your agents" line: pick a database stack for what it lets you do rather than ergonomics, because a schema DSL or code-first ORM limits what agents can do with the database.

### Cool Bits

- [What Is the Riemann Hypothesis? Explained visually (Kirupa)](https://www.kirupa.com/ai_fundamentals/riemann_hypothesis.htm) — An interactive explainer of what the hypothesis says about primes and the zeros of the zeta function, why it stood for 167 years, and what the claimed November 2026 proof (checked in Lean) does and does not change.
- [tidy](https://tidy.lukeed.com/) — A Rust code formatter that prints exactly what Prettier prints for JS, TS, HTML, CSS, Markdown, YAML, JSON, TOML and more, as one binary with no Node.js needed, and benchmarks in milliseconds where Prettier takes seconds.
- [oxlint-plugin-slimdeer](https://github.com/lndgalante/oxlint-plugin-slimdeer) — An oxlint and ESLint rule that flags PNGs and JPEGs that could be meaningfully smaller at the same visual quality, compresses them locally, and offers a before/after review page plus WebP and AVIF copies.
- [Hyper Elements](https://www.hyperelements.dev/) — A "content engine for agents": React components that render to emails, web pages, PDFs and images, checked across clients with suggested fixes for what breaks.
- [Ladybird is now in alpha](https://ladybird.org/posts/alpha/) — Alpha builds of the independent Ladybird browser, with its own engine rather than Chromium, are out for macOS and Linux for early adopters, with in-browser bug reporting, auto-updates and WebDriver support.
- [Model-based testing (Stately docs)](https://stately.ai/docs/model-based-testing) — New docs on generating tests from an XState state machine: build a behavioural model (a checkout example), generate paths that cover edge cases, convert existing e2e tests, and pair with formal verification.
- [dmmulroy/.dotfiles](https://github.com/dmmulroy/.dotfiles/tree/main) — A popular macOS and Linux dotfiles repo with a `dot` CLI that sets up and manages Fish shell, Neovim, Git and other tool configuration.
- [EmDash 1.6](https://emdashcms.com/blog/emdash-1-6) — The open-source CMS release that serves images and missing pages from cache, lets editors hide the settings panel, adds breadcrumbs and draft-aware plugin panels, new admin languages and on-the-minute scheduled entries.
- [Securing Python projects from supply-chain attacks (Astral)](https://astral.sh/blog/securing-from-supply-chain-attacks) — Practical hardening: pin and hash-pin dependencies with lockfiles, pin GitHub Actions by commit SHA, verify downloaded binaries, use Trusted Publishing, gate release workflows, add dependency cooldowns, and lint CI with zizmor.

## Packages and tools

- [Reylo](https://reylo.dev/) — Infers TypeScript types from raw `.sql` queries against a live database; Reylo Migrate adds declarative `schema.sql` migrations with shadow-database preflight checks and a lockfile. · area: databases-orms
- [zod](https://www.npmjs.com/package/zod) — TypeScript-first schema validation library, an earlier project by Reylo's author. · area: data-validation
- [@trpc/server](https://www.npmjs.com/package/@trpc/server) — End-to-end typesafe APIs for TypeScript, another project from the same author. · area: http-networking
- [typescript](https://www.npmjs.com/package/typescript) — 7.1 beta's content mappers are what let Reylo type `.sql` files. · area: build-tooling
- [tidy](https://tidy.lukeed.com/) — Rust formatter with byte-for-byte Prettier output, much faster and without Node.js. · area: build-tooling
- [prettier](https://www.npmjs.com/package/prettier) — The opinionated code formatter whose output tidy reproduces. · area: build-tooling
- [oxlint](https://www.npmjs.com/package/oxlint) — Fast Rust-based JavaScript/TypeScript linter from the Oxc project. · area: build-tooling
- [oxlint-plugin-slimdeer](https://www.npmjs.com/package/oxlint-plugin-slimdeer) — Lint rule that finds and recompresses oversized PNG and JPEG images. · area: build-tooling
- [Hyper Elements](https://www.hyperelements.dev/) — React components that render to email, PDF, images or the DOM. · area: frontend-ui
- [Ladybird](https://ladybird.org/) — Independent browser with a new engine in C++ and Rust; now in alpha. · area: frontend-ui
- [@xstate/test](https://www.npmjs.com/package/@xstate/test) — Model-based testing utilities that generate tests from XState machines. · area: testing
- [EmDash CMS](https://emdashcms.com/) — Open-source CMS built for people and agents; 1.6 adds caching, scheduled entries and UI polish. · area: web-frameworks
- [zizmor](https://github.com/zizmorcore/zizmor) — Static analyser for GitHub Actions workflows, recommended in the supply-chain post. · area: security
- [uv](https://github.com/astral-sh/uv) — Astral's Python package and project manager, whose lockfiles and cooldowns the supply-chain post relies on. · area: security

## Worth learning next

- Declarative schema migration tools for Postgres (e.g. Atlas, pg-schema-diff) versus migration-file ORMs like Prisma and Drizzle in Node.js.
- Typed raw-SQL approaches in TypeScript (pgtyped, Kysely) for agent-friendly data layers.

## Source

- Issue on the web: https://bytes.dev/archives/541
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a213b610f354424)
