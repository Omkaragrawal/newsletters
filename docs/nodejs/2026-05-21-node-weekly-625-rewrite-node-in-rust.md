---
title: "Node Weekly #625: Should we rewrite Node.js in Rust?"
source: "Node Weekly"
date: 2026-05-21
topic: nodejs
tags: [node-weekly, npm, supply-chain-security, express, orms, nodejs-releases]
link: "https://nodeweekly.com/issues/625"
gmail_thread: "19e4ba26198ddbd0"
---

## Summary

Express opens the issue with a refreshed brand, website and docs, while npm adds staged publishing and a proposal to make install scripts opt-in as the Shai-Hulud and node-ipc supply-chain compromises keep coming. Node 26.2 is a small release, and the tools section is heavy on ORMs (TypeORM 1.0, Kanel 4.0, Joist, MikroORM 7.1) plus an official Axios-to-fetch codemod. The closing section asks whether Node should follow Bun's AI-assisted port from Zig to Rust.

## Key takeaways

- npm 11.15.0 adds staged publishing: a new version sits in a review period before it goes live, which gives maintainers a window to catch a hijacked release.
- A GitHub-authored npm RFC proposes making dependency install scripts opt-in by default, the main route malicious postinstall payloads use.
- Shai-Hulud struck again (hundreds of antv packages) and node-ipc shipped a credentials stealer, so lockfile pinning and release cooldowns stay important.
- Node 26.2 marks `stream.compose` stable and lets `fs.Stats`/`BigIntStats` expose `Temporal.Instant` timestamps.
- The Node project publishes an official codemod (`npx codemod`) that rewrites Axios calls to the built-in Fetch API.
- TypeORM reaches 1.0 with `INSERT INTO ... SELECT`, cross-driver isolation levels and better Postgres enum migrations; pnpm 11.2 has an opt-in Rust install engine.

## Links

### Top story

- [A Fresh Chapter and New Look for Express](https://expressjs.com/en/blog/2026-05-18-a-new-look-for-express/) — Sebastian Beltran on the 2026 refresh of the Express brand, website and docs, the latest step in a project reboot that began in 2024. (summary from the issue)

### npm

- [Introducing Staged Publishing for npm Packages](https://docs.npmjs.com/staged-publishing) — npm docs for the new staged publishing model, which holds a release in a review period before it becomes installable. (summary from the issue)
- [npm 11.15.0 release](https://github.com/npm/cli/releases/tag/v11.15.0) — The npm CLI release that ships staged publishing. (summary from the issue)
- [npm 12.0.0-pre.0.0 release](https://github.com/npm/cli/releases/tag/v12.0.0-pre.0.0) — The first prerelease of npm 12. (summary from the issue)

### In brief

- [RFC: make npm install scripts opt-in](https://github.com/npm/rfcs/pull/868) — Jamie Magee of GitHub proposes that install scripts stop running by default, to blunt malicious postinstall scripts. (summary from the issue)
- [antv packages compromised by Shai-Hulud](https://socket.dev/blog/antv-packages-compromised) — Socket reports the Shai-Hulud worm striking again across hundreds of packages. (summary from the issue)
- [node-ipc package compromised](https://socket.dev/blog/node-ipc-package-compromised) — Socket reports that node-ipc was infected with a credentials stealer. (summary from the issue)
- [Deno 2.8 teaser](https://bsky.app/profile/deno.land/post/3mm6clkq5uc22) — Deno teases a 2.8 release with Node compatibility improvements, `import defer` and TypeScript 6.0.3 support. (summary from the issue)

### Releases

- [Node.js 26.2.0 (Current) Released](https://nodejs.org/en/blog/release/v26.2.0) — A modest release: `stream.compose` becomes stable and `fs.Stats` and `BigIntStats` gain `Temporal.Instant` support. (summary from the issue)
- [Node.js 26.0.0 release](https://nodejs.org/en/blog/release/v26.0.0) — Earlier v26 release notes linked for context. (summary from the issue)
- [Node.js 26.1.0 release](https://nodejs.org/en/blog/release/v26.1.0) — The previous v26 minor, linked for context. (summary from the issue)

### Articles

- [How Node.js and V8 Keep Each Other Working](https://joyeecheung.github.io/blog/2026/05/18/how-nodejs-and-v8-keep-each-other-working/) — Joyee Cheung explains the behind-the-scenes work that keeps Node and the V8 engine in sync. (summary from the issue)
- [Hardening TanStack After the npm Compromise](https://tanstack.com/blog/incident-followup) — The TanStack team lists the supply-chain security changes made after the previous week's attack. (summary from the issue)
- [TanStack npm supply chain compromise postmortem](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem) — The team's postmortem of the attack itself. (summary from the issue)
- [Optimizing Build Times by Migrating from Webpack to Rspack](https://engineeringblog.yelp.com/2026/05/optimizing-our-build-times-by-migrating-from-webpack-to-rspack.html) — Yelp's account of moving its frontend build from Webpack to Rspack to cut build times. (summary from the issue)
- [Building Automatic, Contextual Clinical Trial Audit Logging in Postgres Without Triggers](https://runharbor.com/blog/2026-05-18-building-automatic-contextual-clinical-trial-audit-logging-in-postgres-without-triggers) — Harbor shows how it records contextual audit logs in Postgres with Drizzle instead of database triggers. (summary from the issue)

### Code and tools

- [An Official Codemod to Migrate from Axios to fetch](https://nodejs.org/en/blog/migrations/axios-to-fetch) — Augustin Mauroy introduces a codemod, run with `npx codemod`, that converts Axios code to the native Fetch API. (summary from the issue)
- [axios-to-whatwg-fetch in the Codemod registry](https://app.codemod.com/registry/@nodejs/axios-to-whatwg-fetch) — Registry entry for the Node project's Axios migration recipe. (summary from the issue)
- [axios-to-whatwg-fetch workflow source](https://github.com/nodejs/userland-migrations/blob/main/recipes/axios-to-whatwg-fetch/src/workflow.ts) — Source code of the codemod in the userland-migrations repo. (summary from the issue)
- [Userland migrations guide](https://nodejs.org/learn/getting-started/userland-migrations) — Node's guide to its official codemods for moving off deprecated or third-party APIs. (summary from the issue)
- [TypeORM 1.0 release notes](https://typeorm.io/docs/releases/1.0/release-notes/) — The DataMapper/ActiveRecord ORM reaches 1.0 with cleanup, `INSERT INTO ... SELECT`, cross-driver isolation levels and better Postgres enum migrations. (summary from the issue)
- [Kanel 4.0](https://kristiandupont.github.io/kanel/) — Kanel inspects a Postgres database and generates TypeScript types for use with Knex, Zod or Kysely. (summary from the issue)
- [ESLint v10.4.0 released](https://eslint.org/blog/2026/05/eslint-v10.4.0-released/) — Adds an `includeIgnoreFile()` helper that loads patterns from `.gitignore` and similar files. (summary from the issue)
- [pnpm 11.2](https://github.com/pnpm/pnpm) — The pnpm repo; 11.2 adds an opt-in experimental install engine written in Rust. (summary from the issue)
- [Vavite 7.0](https://github.com/cyco130/vavite) — Vavite brings Vite, including hot module replacement, to server-side apps. (summary from the issue)
- [Adonis MCP 1.0](https://adonis-mcp.jrmc.dev/) — A package that adds MCP-powered AI interactions to AdonisJS apps. (summary from the issue)
- [Joist 2.2](https://joist-orm.io/) — An opinionated TypeScript ORM for Node and Postgres built on schema-driven code generation. (summary from the issue)
- [MikroORM 7.1 released](https://mikro-orm.io/blog/mikro-orm-7-1-released) — Announcement of a sizeable MikroORM release. (summary from the issue)

### Elsewhere in the ecosystem

- [Bun PR: the Rust rewrite](https://github.com/oven-sh/bun/pull/30412) — The merged pull request that moves Bun from Zig to an AI-assisted Rust port. (summary from the issue)
- [Bun issue on the quality of the ported code](https://github.com/oven-sh/bun/issues/30719) — Discussion raising concerns about the quality of the AI-ported Rust code. (summary from the issue)
- [Video: should Node be rewritten in Rust?](https://www.youtube.com/watch?v=nrdDmR1inl4) — Matteo Collina and Luca Maraschi discuss what Bun's port means for Node. (summary from the issue)
- [A New Language for Web Dev Was a Mistake](https://wasp.sh/blog/2026/05/13/new-language-for-web-dev-was-a-mistake) — Wasp founder Matija Sosic explains why the team's custom language was a costly mistake and how they moved to Node. (summary from the issue)
- [Destino: Doom in the terminal with Node.js FFI](https://blog.platformatic.dev/destino-doom-terminal-nodejs-ffi) — Platformatic runs Doom in a terminal by calling doomgeneric through Node's FFI and drawing it with OpenTUI. (summary from the issue)

## Packages and tools

- [Express](https://expressjs.com/) — Web framework; brand, website and docs refreshed. · area: web-frameworks
- [npm](https://github.com/npm/cli) — Package manager; 11.15.0 adds staged publishing and a 12.0 prerelease is out. · area: build-tooling
- [node-ipc](https://www.npmjs.com/package/node-ipc) — IPC package that was compromised with a credentials stealer. · area: security
- [Deno](https://deno.com/) — JavaScript runtime; 2.8 teased with Node compatibility work, import defer and TypeScript 6.0.3. · area: runtime
- [Node.js](https://nodejs.org/) — Runtime; 26.2 stabilises stream.compose and adds Temporal.Instant to fs.Stats. · area: runtime
- [V8](https://v8.dev/) — JavaScript engine that Node tracks. · area: runtime
- [TanStack](https://tanstack.com/) — Library family that hardened its publishing after an npm compromise. · area: frontend-ui
- [Rspack](https://rspack.dev/) — Rust-based Webpack-compatible bundler Yelp migrated to. · area: build-tooling
- [webpack](https://www.npmjs.com/package/webpack) — Bundler Yelp migrated away from. · area: build-tooling
- [drizzle-orm](https://www.npmjs.com/package/drizzle-orm) — TypeScript ORM used for trigger-free audit logging. · area: databases-orms
- [Codemod](https://app.codemod.com/registry/@nodejs/axios-to-whatwg-fetch) — Codemod runner and registry hosting the official Axios-to-fetch recipe. · area: build-tooling
- [axios](https://www.npmjs.com/package/axios) — HTTP client the new codemod migrates away from. · area: http-networking
- [typeorm](https://www.npmjs.com/package/typeorm) — DataMapper and ActiveRecord ORM; reaches 1.0. · area: databases-orms
- [kanel](https://github.com/kristiandupont/kanel) — Generates TypeScript types from a Postgres schema; 4.0 released. · area: databases-orms
- [knex](https://www.npmjs.com/package/knex) — SQL query builder Kanel can generate types for. · area: databases-orms
- [zod](https://www.npmjs.com/package/zod) — Schema validation library Kanel can target. · area: data-validation
- [kysely](https://www.npmjs.com/package/kysely) — Type-safe SQL query builder Kanel can target. · area: databases-orms
- [eslint](https://www.npmjs.com/package/eslint) — Linter; 10.4 adds includeIgnoreFile(). · area: build-tooling
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 11.2 adds an opt-in experimental Rust install engine. · area: build-tooling
- [vavite](https://github.com/cyco130/vavite) — Brings Vite and HMR to server-side apps; 7.0 released. · area: build-tooling
- [Adonis MCP](https://github.com/batosai/adonis-mcp) — Adds MCP-based AI interactions to AdonisJS apps; 1.0 released. · area: ai-llm
- [Joist](https://joist-orm.io/) — Opinionated schema-driven TypeScript ORM for Postgres; 2.2 released. · area: databases-orms
- [MikroORM](https://mikro-orm.io/) — TypeScript ORM; 7.1 released. · area: databases-orms
- [Bun](https://github.com/oven-sh/bun) — JavaScript runtime that merged a Rust rewrite of its Zig code. · area: runtime
- [Wasp](https://wasp.sh/) — Full-stack web framework that dropped its custom language for Node. · area: web-frameworks
- [doomgeneric](https://github.com/ozkl/doomgeneric) — Portable Doom engine called from Node via FFI. · area: utilities
- [OpenTUI](https://github.com/anomalyco/opentui) — Terminal UI library used to render Destino. · area: cli-terminal

## Worth learning next

- How npm staged publishing and release cooldowns fit into a team's publish and install pipeline.
- Node's userland-migrations codemods for retiring third-party packages in existing services.
- Trade-offs between TypeORM, MikroORM, Drizzle and Kysely for Postgres-backed Node services.

## Source

- Issue on the web: https://nodeweekly.com/issues/625
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e4ba26198ddbd0)
