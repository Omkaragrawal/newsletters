---
title: "Node Weekly #604: How the Seattle Times is using pnpm"
source: "Node Weekly"
date: 2025-12-09
topic: nodejs
tags: [node-weekly, supply-chain-security, pnpm, security-releases, typescript, kafka]
link: "https://nodeweekly.com/issues/604"
gmail_thread: "19b045a758243327"
---

## Summary

A Seattle Times engineer explains why the newsroom trialled pnpm over npm for its client-side supply-chain controls, and Zach Leatherman shares how he locked down npm publishing without tokens. Node announced security releases for December 15 fixing five vulnerabilities, three of them high severity, and TypeScript confirmed 6.0 as the last JavaScript-based release before the Go-native 7.0. The issue also covers making `@platformatic/kafka` 223% faster, Node's built-in `fs.promises.glob`, ts-exec, and Anthropic acquiring the company behind Bun.

## Key takeaways

- pnpm's client-side controls (release-age cooldowns, blocking install scripts, trust policies) were the main reason the Seattle Times chose it over npm.
- Node 25.x, 24.x, 22.x and 20.x security releases on December 15, 2025 fix five vulnerabilities, three high severity; plan to patch.
- Publishers can drop long-lived npm tokens in favour of trusted publishing and tighter account settings.
- TypeScript 6.0 is the last JS-based major; 7.0 is the native Go port, expected to be about 10x faster.
- Profiling and benchmarking took `@platformatic/kafka` to 223% faster; Node's built-in `fs.promises.glob` can replace glob packages.
- Bun's company joined Anthropic, with Bun staying open source; Bun 1.3.4 adds `URLPattern` and fake timers in its test runner.

## Links

- [How We're Protecting Our Newsroom from npm Supply Chain Attacks](https://pnpm.io/blog/2025/12/05/newsroom-npm-supply-chain-security) — Why the Seattle Times trialled pnpm for its client-side security controls. (summary from the issue)
- [Node.js December 15, 2025 Security Releases](https://nodejs.org/en/blog/vulnerability/december-2025-security-releases) — Upcoming releases for 25.x, 24.x, 22.x and 20.x fixing five vulnerabilities. (summary from the issue)
- [No More Tokens: Locking Down npm Publishing Workflows](https://www.zachleat.com/web/npm-security/) — 11ty's author audits his npm security and shares tips for publishers. (summary from the issue)
- [Progress on TypeScript 7](https://devblogs.microsoft.com/typescript/progress-on-typescript-7-december-2025/) — TypeScript 6.0 will be the last JS-based release ahead of the native 7.0. (summary from the issue)
- [TypeScript 6.0 will be the last JavaScript-based major release](https://socket.dev/blog/typescript-6-0-will-be-the-last-javascript-based-major-release) — Socket's coverage of the TypeScript roadmap. (summary from the issue)
- [A 10x faster TypeScript](https://devblogs.microsoft.com/typescript/typescript-native-port/) — The original announcement of the Go-native port. (summary from the issue)
- [How We Made @platformatic/kafka 223% Faster](https://blog.platformatic.dev/how-we-made-platformatickafka-223-faster-and-what-we-learned-along-the-way) — Benchmarking a Kafka client and fixing the bottlenecks found. (summary from the issue)
- [Replacing glob-all with fs.promises.glob in Node](https://www.sitelint.com/blog/replacing-glob-all-with-fs-promises-glob-in-node-js) — Swapping a glob package for Node's built-in promise-based glob. (summary from the issue)
- [The Nuances of JavaScript Typing Using JSDoc](https://thathtml.blog/2025/12/nuances-of-typing-with-jsdoc/) — The subtleties of typing JS with JSDoc annotations. (summary from the issue)
- [How to Use GitHub Copilot Spaces to Debug Issues Faster](https://github.blog/ai-and-ml/github-copilot/how-to-use-github-copilot-spaces-to-debug-issues-faster/) — A guide to debugging with Copilot Spaces. (summary from the issue)

### Code and tools

- [ts-exec](https://github.com/poppinss/ts-exec) — Runs TypeScript on Node via SWC with JSX and decorator support, from the AdonisJS creator. (summary from the issue)
- [Running TypeScript natively](https://nodejs.org/en/learn/typescript/run-natively) — Node's built-in type stripping, which ts-exec complements. (summary from the issue)
- [Introducing iceberg-js](https://supabase.com/blog/introducing-iceberg-js) — Minimal, vendor-agnostic client for the Apache Iceberg REST Catalog API. (summary from the issue)
- [Remend: recovering broken streaming Markdown](https://vercel.com/changelog/new-npm-package-for-automatic-recovery-of-broken-streaming-markdown) — Handles incomplete Markdown in streamed output such as LLM responses. (summary from the issue)
- [Streamdown](https://github.com/vercel/streamdown) — Vercel's streaming Markdown renderer that Remend was extracted from. (summary from the issue)
- [setup-node 6.1 release](https://github.com/actions/setup-node/releases/tag/v6.1.0) — Minor update to the action that installs Node in GitHub Actions. (summary from the issue)
- [openai-node](https://github.com/openai/openai-node) — Official OpenAI library; 6.10 adds `gpt-5.1-codex-max` and compaction. (summary from the issue)
- [jsdom](https://github.com/jsdom/jsdom) — Pure JS DOM implementation, now at 27.3. (summary from the issue)
- [exiftool-vendored.js 34.0 release](https://github.com/photostructure/exiftool-vendored.js/releases/tag/34.0.0) — Photo metadata via ExifTool. (summary from the issue)
- [Mongoose 9.0.1 release](https://github.com/Automattic/mongoose/releases/tag/9.0.1) — MongoDB ODM patch release. (summary from the issue)
- [hot-shots](https://github.com/bdeitte/hot-shots) — Node client for StatsD, DogStatsD and Telegraf, now at 11.4. (summary from the issue)
- [pnpm 10.25](https://pnpm.io/blog/releases/10.25) — New pnpm release. (summary from the issue)
- [Prisma 7.1 release](https://github.com/prisma/prisma/releases/tag/7.1.0) — New release of the TypeScript ORM. (summary from the issue)
- [Prettier 3.7](https://prettier.io/blog/2025/11/27/3.7.0) — New release of the code formatter. (summary from the issue)
- [Drizzle ORM 0.45 release](https://github.com/drizzle-team/drizzle-orm/releases/tag/0.45.0) — New Drizzle ORM release. (summary from the issue)

### Elsewhere in the ecosystem

- [Bun joins Anthropic](https://bun.com/blog/bun-joins-anthropic) — Anthropic acquired the company behind Bun, which stays open source. (summary from the issue)
- [Bun v1.3.4](https://bun.sh/blog/bun-v1.3.4) — Adds `URLPattern`, controllable test timers and `%j` in `console.log`. (summary from the issue)
- [Introducing the VS Code Insiders podcast](https://code.visualstudio.com/blogs/2025/12/03/introducing-vs-code-insiders-podcast) — Microsoft's new podcast about VS Code. (summary from the issue)
- [Cypress vs Playwright advent calendar](https://cypresstips.substack.com/) — A daily comparison of the two testing tools through December. (summary from the issue)
- [Oxlint type-aware linting alpha](https://oxc.rs/blog/2025-12-08-type-aware-alpha) — Oxlint's type-aware linting moves to alpha. (summary from the issue)
- [JavaScript announcement, 1995](https://web.archive.org/web/20070916144913/http://wp.netscape.com/newsref/pr/newsrelease67.html) — The archived press release that introduced JavaScript 30 years ago. (summary from the issue)

## Packages and tools

- [pnpm](https://pnpm.io/blog/2025/12/05/newsroom-npm-supply-chain-security) — Package manager chosen by the Seattle Times for supply-chain controls; 10.25 released. · area: build-tooling
- [Node.js](https://nodejs.org/en/blog/vulnerability/december-2025-security-releases) — Runtime; December 15 security releases across 20, 22, 24 and 25. · area: runtime
- [TypeScript](https://devblogs.microsoft.com/typescript/progress-on-typescript-7-december-2025/) — 6.0 is the last JS-based major ahead of the native 7.0. · area: build-tooling
- [@platformatic/kafka](https://github.com/platformatic/kafka) — Kafka client for Node, made 223% faster. · area: messaging-queues
- [glob-all](https://www.npmjs.com/package/glob-all) — Multi-pattern glob package replaceable by fs.promises.glob. · area: utilities
- [ts-exec](https://github.com/poppinss/ts-exec) — Runs TypeScript on Node with SWC, JSX and decorators. · area: build-tooling
- [AdonisJS](https://adonisjs.com/) — Node web framework whose creator built ts-exec. · area: web-frameworks
- [iceberg-js](https://supabase.com/blog/introducing-iceberg-js) — JavaScript client for the Apache Iceberg REST Catalog. · area: databases-orms
- [remend](https://vercel.com/changelog/new-npm-package-for-automatic-recovery-of-broken-streaming-markdown) — Repairs incomplete streaming Markdown from LLMs. · area: ai-llm
- [Streamdown](https://github.com/vercel/streamdown) — Streaming Markdown renderer for AI output. · area: frontend-ui
- [setup-node](https://github.com/actions/setup-node) — GitHub Action to install Node; 6.1 released. · area: devops-infra
- [openai](https://github.com/openai/openai-node) — Official OpenAI SDK; 6.10 adds codex-max and compaction. · area: ai-llm
- [jsdom](https://github.com/jsdom/jsdom) — DOM for Node; 27.3 released. · area: testing
- [exiftool-vendored](https://github.com/photostructure/exiftool-vendored.js) — ExifTool wrapper; 34.0 released. · area: utilities
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 9.0.1 released. · area: databases-orms
- [hot-shots](https://github.com/bdeitte/hot-shots) — StatsD/DogStatsD client; 11.4 released. · area: observability
- [Prisma](https://github.com/prisma/prisma) — TypeScript ORM; 7.1 released. · area: databases-orms
- [Prettier](https://prettier.io/blog/2025/11/27/3.7.0) — Code formatter; 3.7 released. · area: build-tooling
- [drizzle-orm](https://github.com/drizzle-team/drizzle-orm) — TypeScript ORM; 0.45 released. · area: databases-orms
- [Bun](https://bun.sh/blog/bun-v1.3.4) — JavaScript runtime; 1.3.4 adds URLPattern and test timers, company joins Anthropic. · area: runtime
- [Oxlint](https://oxc.rs/blog/2025-12-08-type-aware-alpha) — Rust linter; type-aware linting in alpha. · area: build-tooling

## Worth learning next

- Kafka client performance in Node: batching, backpressure and how client choice affects throughput.
- A team-wide pnpm policy for supply-chain safety (cooldowns, `onlyBuiltDependencies`, trust policy).
- Planning for TypeScript 7: what the native compiler changes for build pipelines and tooling.

## Source

- Issue on the web: https://nodeweekly.com/issues/604
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b045a758243327)
