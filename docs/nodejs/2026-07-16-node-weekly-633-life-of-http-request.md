---
title: "Node Weekly #633: The life of a ~200ms HTTP request to a Node app"
source: "Node Weekly"
date: 2026-07-16
topic: nodejs
tags: [node-weekly, event-loop, fetch, github-actions, pdf-parsing, javascript-runtimes]
link: "https://nodeweekly.com/issues/633"
gmail_thread: "19f6bed08e476b5d"
---

## Summary

A scroll-driven visualisation follows a single HTTP POST from the user's click through Node's event loop to the database and back in about 200 ms, and James Snell argues `fetch()` failures need proper error codes. The issue also notes a new 9 MB runtime called Ant, Vercel's Node 20 deprecation date, a Proxy and Reflect deep dive and GitHub security settings for maintainers. Tools include LiteParse 2, `actions/setup-node@v7`, Mediabunny and Tinbase, and Dependabot gains a default three-day cooldown.

## Key takeaways

- `fetch()` errors are bare `TypeError`s that hide HTTP/2/3 signals like whether a POST is safe to retry; Snell proposes standardising error codes.
- Vercel deprecates Node 20 for Builds and Functions on October 1, 2026.
- `actions/setup-node@v7` supports GitHub's cache-poisoning defences and documents publishing to npm with Trusted Publisher (OIDC).
- Dependabot now waits three days by default before opening version-update PRs; security fixes are exempt.
- Playwright CI gets much faster by caching browser binaries and removing the scaffold's one-worker cap.
- Nano ID 6.0 is about 4x faster and drops Node 18/20; np 12 supports npm 12 and staged publishing.

## Links

### Featured

- [Follow a Single HTTP Request Through Its ~200ms Life](https://200ms.thenodebook.com/#act-0-prologue) — Ishtmeet Singh's scroll-driven visual of an HTTP POST from click through Node's event loop to the database. (summary from the issue)
- [Fetch Needs Error Codes](https://www.jasnell.me/posts/fetch-needs-error-codes) — James Snell argues `fetch()` failures should expose HTTP/2/3 error signals and proposes a TC39 fix. (summary from the issue)

### In brief

- [Ant](https://antjs.org/) — A new JavaScript runtime with its own C engine in a 9 MB binary and very fast cold starts, able to run Hono apps. (summary from the issue)
- [From Express to Fiber guide](https://docs.gofiber.io/blog/express-to-fiber-guide/) — Side-by-side JavaScript and Go examples for moving from Express to the Go framework Fiber. (summary from the issue)
- [Fiber](https://github.com/gofiber/fiber) — The Express-inspired Go web framework. (summary from the issue)
- [NodeConf EU 2026](https://nodeconf.eu/) — The conference runs September 29-30 in Italy with tickets still available. (summary from the issue)
- [Node.js 20 is being deprecated on Vercel](https://vercel.com/changelog/node-js-20-is-being-deprecated) — Vercel drops Node 20 for Builds and Functions on October 1, 2026. (summary from the issue)

### Articles

- [Proxy and Reflect: Redefining How Objects Fundamentally Work](https://piccalil.li/blog/proxy-and-reflect/) — Mat Marquis explains intercepting object operations, why `Reflect` exists, and builds a small reactive state system. (summary from the issue)
- [Telegram Serverless](https://core.telegram.org/bots/serverless) — Telegram's beta program for running bots on Telegram's own servers. (summary from the issue)
- [Telegram Bot API](https://core.telegram.org/bots/api) — Reference for the Bot API. (summary from the issue)
- [node-telegram-bot-api](https://github.com/yagop/node-telegram-bot-api) — A Node library for the Telegram Bot API. (summary from the issue)
- [A Gentle Introduction to Git Worktrees](https://humanwhocodes.com/blog/2026/07/introduction-git-worktrees/) — Nicholas C. Zakas on checking out several branches into separate directories at once. (summary from the issue)
- [Playwright on GitHub Actions: A Setup That Actually Runs Fast](https://endform.dev/blog/playwright-github-actions) — Jakob Norlin cuts CI time by caching browsers and lifting the one-worker cap. (summary from the issue)
- [6 Security Settings Every GitHub Maintainer Should Enable This Week](https://github.blog/security/6-security-settings-every-github-maintainer-should-enable-this-week/) — GitHub's Joseph Katsioloudes lists six settings to turn on now. (summary from the issue)

### Code and tools

- [LiteParse 2](https://github.com/run-llama/liteparse#liteparse) — LlamaIndex's fast Rust PDF parser with Node bindings, OCR and layout awareness. (summary from the issue)
- [LiteParse Node getting started](https://github.com/run-llama/liteparse/blob/main/packages/node/README.md) — How to use LiteParse from Node. (summary from the issue)
- [actions/setup-node v7.0.0 release](https://github.com/actions/setup-node/releases/tag/v7.0.0) — Adds support for GitHub's cache-poisoning defences. (summary from the issue)
- [setup-node: publishing to npm with Trusted Publisher](https://github.com/actions/setup-node/blob/main/docs/advanced-usage.md#publishing-to-npm-with-trusted-publisher-oidc) — New docs for OIDC-based npm publishing from Actions. (summary from the issue)
- [Mediabunny](https://mediabunny.dev/) — A media toolkit for reading, writing and converting formats, now with ProRes, HLS and a Node `server` package. (summary from the issue)
- [Mediabunny supported formats](https://mediabunny.dev/guide/supported-formats-and-codecs) — The formats and codecs it handles. (summary from the issue)
- [Mediabunny v1.45.0 release](https://github.com/Vanilagy/mediabunny/releases/tag/v1.45.0) — Release notes for the new features. (summary from the issue)
- [Tinbase](https://www.tinbase.dev/) — Sanket Sahu's single-binary, Supabase-compatible local backend built on PGlite and pg-mem, so `supabase-js` works unchanged. (summary from the issue)
- [PGlite](https://pglite.dev/) — Postgres compiled to WebAssembly. (summary from the issue)
- [pg-mem](https://github.com/oguimbal/pg-mem) — An in-memory Postgres emulator. (summary from the issue)
- [@neon/sdk](https://neon.com/blog/neon-sdk) — Neon's new TypeScript client for managing projects, branches and databases from code. (summary from the issue)
- [Nano ID 6.0](https://github.com/ai/nanoid) — Tiny URL-friendly unique IDs, now 4x faster and without Node 18/20 support. (summary from the issue)
- [c8 12.0](https://github.com/bcoe/c8) — Istanbul-compatible coverage reports from Node's V8 coverage data. (summary from the issue)
- [Node test runner code coverage](https://nodejs.org/api/test.html#collecting-code-coverage) — Node's built-in coverage collection. (summary from the issue)
- [np 12.0](https://github.com/sindresorhus/np) — A better `npm publish`, now with npm 12 and staged publishing support. (summary from the issue)
- [HyperExpress 7.0](https://github.com/kartikk221/hyper-express) — A fast Node server built on uWebSockets.js. (summary from the issue)
- [Helmet 8.3](https://github.com/helmetjs/helmet) — HTTP security headers for Express. (summary from the issue)
- [node-auth0 6.0.0 release](https://github.com/auth0/node-auth0/releases/tag/v6.0.0) — A major release of Auth0's Node SDK. (summary from the issue)
- [ESLint v10.7.0 released](https://eslint.org/blog/2026/07/eslint-v10.7.0-released/) — The ESLint 10.7 announcement. (summary from the issue)

### Elsewhere in the ecosystem

- [TypeScript version support in AWS SDK for JavaScript v3](https://aws.amazon.com/blogs/developer/updating-typescript-version-support-in-aws-sdk-for-javascript-v3/) — AWS changes which TypeScript versions SDK v3 supports. (summary from the issue)
- [Dependabot default package cooldown](https://github.blog/changelog/2026-07-14-dependabot-version-updates-introduce-default-package-cooldown/) — Version-update PRs now wait three days by default, security fixes excepted. (summary from the issue)
- [TC39 July 2026 agenda](https://github.com/tc39/agendas/blob/main/2026/07.md) — The 115th meeting covers Await Dictionary, Decimal, Import Defer and Map.take. (summary from the issue)
- [Await Dictionary proposal](https://github.com/tc39/proposal-await-dictionary) — Proposal aiming for Stage 3 to await an object of promises. (summary from the issue)
- [Decimal proposal](https://github.com/tc39/proposal-decimal/) — Proposal for exact decimal numbers in JavaScript. (summary from the issue)
- [Map.take proposal](https://github.com/dcrousso/proposal-Map-take) — Proposal for taking and removing a Map entry in one step. (summary from the issue)
- [Cloudflare Drop](https://www.cloudflare.com/drop/) — Deploy a site by dropping a folder or ZIP onto a page. (summary from the issue)
- [Netlify Drop](https://app.netlify.com/drop) — The similar, older Netlify service. (summary from the issue)
- [plx](https://github.com/commandprompt/plx) — Transpiles JavaScript, PHP, Python, Ruby and COBOL into PL/pgSQL stored functions. (summary from the issue)

## Packages and tools

- [Ant](https://antjs.org/) — Small independent JavaScript runtime with fast cold starts. · area: runtime
- [hono](https://www.npmjs.com/package/hono) — Multi-runtime web framework that runs on Ant. · area: web-frameworks
- [Fiber](https://github.com/gofiber/fiber) — Express-inspired Go web framework. · area: web-frameworks
- [Vercel](https://vercel.com/changelog/node-js-20-is-being-deprecated) — Hosting platform deprecating Node 20 on October 1, 2026. · area: devops-infra
- [node-telegram-bot-api](https://github.com/yagop/node-telegram-bot-api) — Telegram Bot API client for Node. · area: utilities
- [Playwright](https://www.npmjs.com/package/playwright) — Browser testing, tuned for faster GitHub Actions runs. · area: testing
- [LiteParse](https://github.com/run-llama/liteparse) — Rust PDF parser with Node bindings; v2 released. · area: utilities
- [actions/setup-node](https://github.com/actions/setup-node/releases/tag/v7.0.0) — GitHub Action to install Node; v7 adds cache-poisoning defences. · area: devops-infra
- [mediabunny](https://mediabunny.dev/) — Media read, write and convert toolkit; adds ProRes, HLS and a Node server package. · area: utilities
- [Tinbase](https://www.tinbase.dev/) — Supabase-compatible local backend in one binary. · area: databases-orms
- [@electric-sql/pglite](https://pglite.dev/) — Postgres in WebAssembly. · area: databases-orms
- [pg-mem](https://github.com/oguimbal/pg-mem) — In-memory Postgres emulator for tests. · area: testing
- [@neon/sdk](https://neon.com/blog/neon-sdk) — TypeScript client for managing Neon Postgres resources. · area: databases-orms
- [nanoid](https://github.com/ai/nanoid) — Unique ID generator; 6.0 is 4x faster and drops Node 18/20. · area: utilities
- [c8](https://github.com/bcoe/c8) — Coverage from V8 data; 12.0 released. · area: testing
- [np](https://github.com/sindresorhus/np) — Better npm publish; 12.0 supports npm 12 and staged publishing. · area: build-tooling
- [hyper-express](https://github.com/kartikk221/hyper-express) — uWebSockets.js-powered server; 7.0 released. · area: web-frameworks
- [helmet](https://github.com/helmetjs/helmet) — Security headers for Express; 8.3 released. · area: security
- [auth0](https://github.com/auth0/node-auth0) — Auth0 Node SDK; 6.0 released. · area: security
- [eslint](https://www.npmjs.com/package/eslint) — Linter; 10.7 released. · area: build-tooling
- [AWS SDK for JavaScript v3](https://aws.amazon.com/blogs/developer/updating-typescript-version-support-in-aws-sdk-for-javascript-v3/) — AWS SDK changing its supported TypeScript versions. · area: devops-infra
- [Dependabot](https://github.blog/changelog/2026-07-14-dependabot-version-updates-introduce-default-package-cooldown/) — Dependency update bot; now has a default three-day cooldown. · area: security
- [plx](https://github.com/commandprompt/plx) — Transpiler to PL/pgSQL stored functions. · area: databases-orms

## Worth learning next

- Trace one request end to end in your own service to see where the event loop spends its time.
- Retry semantics for `fetch()` failures, and which errors are safe to retry for non-idempotent requests.

## Source

- Issue on the web: https://nodeweekly.com/issues/633
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f6bed08e476b5d)
