---
title: "Bytes: Breaking Babel"
source: "Bytes"
date: 2026-02-07
topic: nodejs
tags: [babel, esm, build-tooling, state-of-js, nodejs-performance, agent-loop]
link: "https://bytes.dev/archives/460"
gmail_thread: "19c34baceba6d51a"
---

## Summary

Bytes #460 leads with Babel 7.29.0 and the Babel 8 release candidate. 7.29 mostly prepares for the move to 8: `@babel/standalone` can set transpile targets through a `data-targets` attribute and now supports Babel's async core API. Babel 8 goes ESM-only, leans on Node 20's `require(esm)`, and makes `@babel/preset-env` follow Browserslist defaults instead of compiling everything down to ES5. The "Cool Bits" round-up covers State of JS 2025, OpenAI's write-up of the Codex agent loop, a Node.js 16 to 25 benchmark, a Next.js to TanStack Start migration, a new npm registry browser and a few essays on AI use. The Spot the Bug puzzle is a class whose setters assign to themselves.

## Key takeaways

- Babel 8 drops CommonJS and assumes Node 20+ with `require(esm)`, so any build that loads Babel through `require()` on an older Node line has to upgrade Node first.
- `@babel/preset-env` in Babel 8 targets Browserslist defaults, not ES5, so bundles shrink unless you pinned old targets; most other breaking changes were already behind Babel 7 flags, so the upgrade should be quiet.
- A setter that assigns `this.name = value` inside `set name()` calls itself until "Maximum call stack size exceeded"; store state in a separate field (`this._name`) and expose it with a getter.
- Inngest's move from Next.js to TanStack Start cut their local dev time by 83 percent, a reminder that dev-loop speed is a real reason to change frameworks.

## Links

### The main thing

- [Babel 7.29.0 and 8.0.0 RC](https://babeljs.io/blog/2026/01/31/7.29.0) — Release post for the last big 7.x minor and the Babel 8 release candidate: `data-targets` on standalone script tags, async core API support, and the ESM-only, modern-defaults plan for 8. (not read: fetch limit)

### Cool bits

- [Too early breakpoint](https://ishadeed.com/article/too-early-breakpoint/) — Ahmad Shadeed argues that switching to the mobile layout at too wide a breakpoint wastes space on mid-size screens and makes for worse responsive design. (not read: fetch limit)
- [State of JS 2025](https://2025.stateofjs.com/en-US/) — The yearly developer survey results; React still dominates usage and also the complaints. (not read: fetch limit)
- [Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/) — Michael Bolin on how OpenAI's Codex CLI runs its loop of model calls and tool calls. (not read: fetch limit)
- [A Broken Heart: or, getting a 100x speedup with one dumb line of code](https://allenpike.com/2026/a-broken-heart/) — Allen Pike's story of a large performance win from a single-line change. (not read: fetch limit)
- [What's up with all those equals signs anyway?](https://lars.ingebrigtsen.no/2026/02/02/whats-up-with-all-those-equals-signs-anyway/) — Lars Ingebrigtsen explains why released email files are full of `=` characters (email transfer encoding artefacts). (not read: fetch limit)
- [Migrating off Next.js to TanStack Start](https://www.inngest.com/blog/migrating-off-nextjs-tanstack-start) — Inngest's account of switching frameworks and cutting local development time by 83 percent. (not read: fetch limit)
- [A "percise" parser](https://thedailywtf.com/articles/a-percise-parser) — Remy Porter on the trouble an overly strict, oddly written parser caused. (not read: fetch limit)
- [Outsourcing thinking](https://erikjohannes.no/posts/20260130-outsourcing-thinking/index.html) — Erik Johannes Husom's essay on what is lost when we hand our thinking to AI tools. (not read: fetch limit)
- [Node.js 16 to 25 benchmarks: how performance evolved over time](https://www.repoflow.io/blog/node-js-16-to-25-benchmarks-how-performance-evolved-over-time) — The RepoFlow team benchmarks ten Node.js major versions to see what actually got faster or slower. (not read: fetch limit)
- [Two kinds of AI users are emerging](https://martinalderson.com/posts/two-kinds-of-ai-users-are-emerging/) — Martin Alderson splits AI users into two camps and draws conclusions for enterprise software. (not read: fetch limit)

## Packages and tools

- [@babel/core](https://www.npmjs.com/package/@babel/core) — JavaScript compiler; 7.29.0 released and 8.0.0 RC out, with Babel 8 ESM-only · area: build-tooling
- [@babel/standalone](https://www.npmjs.com/package/@babel/standalone) — In-browser Babel build; now takes `data-targets` on script tags and supports the async core API · area: build-tooling
- [@babel/preset-env](https://www.npmjs.com/package/@babel/preset-env) — Target-based syntax preset; Babel 8 defaults it to Browserslist defaults instead of ES5 · area: build-tooling
- [Browserslist](https://www.npmjs.com/package/browserslist) — Shared browser-target config that Babel 8 now follows by default · area: build-tooling
- [TanStack Start](https://github.com/TanStack/router) — Full-stack React framework Inngest migrated to from Next.js · area: web-frameworks
- [Next.js](https://www.npmjs.com/package/next) — React framework Inngest moved away from · area: web-frameworks
- [npmx.dev](https://github.com/npmx-dev/npmx.dev) — New, faster browser front end for the npm registry · area: utilities
- [Codex CLI](https://github.com/openai/codex) — OpenAI's coding agent whose loop is described in the linked post · area: ai-llm

## Worth learning next

- Check every build in your Node.js services that `require()`s Babel or its plugins, and plan the Node 20+ and ESM move before Babel 8 final.
- Measure your own service on two or three recent Node.js majors before upgrading, rather than trusting general benchmarks.

## Source

- Issue on the web: https://bytes.dev/archives/460
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c34baceba6d51a)
