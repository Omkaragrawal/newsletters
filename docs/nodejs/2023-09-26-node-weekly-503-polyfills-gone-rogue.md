---
title: "Node Weekly #503: Polyfills gone rogue"
source: "Node Weekly"
date: 2023-09-26
topic: nodejs
tags: [node-weekly, polyfills, dependencies, github-actions, fetch-api, orm]
link: "https://nodeweekly.com/issues/503"
gmail_thread: "18ad2604c7be8d04"
---

## Summary

Marvin Hagemeister's performance series looks at how unnecessary polyfills bloat node_modules, and William Woodruff argues GitHub Actions' developer experience, especially debugging, could be much better. The issue also notes that Node's fetch is about to be marked stable, that GitHub Actions is moving from Node 16 to Node 20, new ORMs like instant.dev and RDB, and a run of tools including Release Please, Envalid, Jazzer.js and CITGM.

## Key takeaways

- Many packages still pull in polyfills for features every supported Node version already has, inflating installs and slowing tools.
- Node's Fetch API is set to be marked stable, though some maintainers have concerns.
- GitHub Actions is moving from Node 16 to Node 20, with warnings for Node 16 workflows from October 23, 2023.
- Colin Ihrig argues against relying on `NODE_ENV` to switch app behaviour.
- The Temporal API (stage 3) fixes many `Date` problems without third-party libraries.
- Jazzer.js 2.0 brings libFuzzer-style coverage-guided fuzzing to Node; Envalid 8.0 validates environment variables at startup.

## Links

- [Speeding up the JavaScript Ecosystem: Polyfills Gone Rogue?](https://marvinh.dev/blog/speeding-up-javascript-ecosystem-part-6/) — Marvin Hagemeister traces how needless polyfills inflate node_modules folders (summary from the issue)
- [GitHub Actions Could Be So Much Better](https://blog.yossarian.net/2023/09/22/GitHub-Actions-could-be-so-much-better) — William Woodruff on the weak spots of GitHub Actions' developer experience, debugging most of all (summary from the issue)
- [Token Based Authentication with JWTs in Fastify](https://thatarif.in/posts/token-based-authentication-with-fastify-jwt) — Arif Imran builds JWT auth in Fastify with TypeScript (summary from the issue)
- [Why the Temporal API is Awesome](https://taro.codes/posts/2023-08-23-temporal-api/) — Taro Dragan shows how the stage 3 Temporal API avoids Date's limitations (summary from the issue)

### Asides

- [Commit: mark fetch as stable](https://github.com/nodejs/node/commit/740ca5423aabc06af48f6dacfb17335bbaa25c0c) — The Node commit moving the Fetch API to stable (summary from the issue)
- [Concerns about fetch stability](https://github.com/nodejs/undici/issues/1737#issuecomment-1729783598) — An Undici issue comment raising doubts about marking fetch stable (summary from the issue)
- [GitHub Actions transitioning from Node 16 to Node 20](https://github.blog/changelog/2023-09-22-github-actions-transitioning-from-node-16-to-node-20/) — GitHub's plan for the Actions runtime change, with warnings starting October 23 (summary from the issue)
- [Ampt](https://getampt.com/) — Serverless platform for Node and full-stack JavaScript apps from the Serverless Framework team, now generally available (summary from the issue)
- [instant.dev](https://www.npmjs.com/package/instant.dev) — Rails-inspired Postgres ORM and migration system for Node, launching the next day (summary from the issue)
- [TypeScript origins documentary](https://www.youtube.com/watch?v=U6s2pdxebSo) — Documentary on how TypeScript started, Microsoft's backing and community views (summary from the issue)
- [JavaScript Minification Benchmarks](https://github.com/privatenumber/minification-benchmarks) — Regularly updated comparison of minifier speed and output size across esbuild, Babel, Bun, SWC, Uglify and more (summary from the issue)
- [Why to Build Test Data Factories with Prisma](https://spin.atomicobject.com/2023/09/20/data-factories-prisma/) — Brian Vanderwal argues for test data factories built on Prisma (summary from the issue)
- [NODE_ENV Considered Harmful](https://cjihrig.com/node_env_considered_harmful) — Colin J. Ihrig explains why depending on NODE_ENV causes problems (summary from the issue)

### Code and tools

- [Gitify](https://www.gitify.io/) — Open-source Electron and React menu bar app that collects GitHub notifications on macOS, Windows and Linux (summary from the issue)
- [Release Please](https://github.com/googleapis/release-please) — Google's tool that generates changelogs, GitHub releases and release PRs from Conventional Commits; 16.0 released (summary from the issue)
- [Envalid](https://github.com/af/envalid) — Validates environment variables so a program only runs with what it needs; 8.0 mainly changes types (summary from the issue)
- [RDB](https://rdbjs.org/) — Long-running database-agnostic ORM for JS and TypeScript, ESM and CJS (summary from the issue)
- [Jazzer.js](https://github.com/CodeIntelligenceTesting/jazzer.js) — Coverage-guided in-process fuzzing for Node; 2.0 released with a migration guide (summary from the issue)
- [Jazzer.js migration guide](https://github.com/CodeIntelligenceTesting/jazzer.js/blob/main/docs/migration-guide.md) — Steps for moving to Jazzer.js 2.0 (summary from the issue)
- [Simple Git](https://github.com/steveukx/git-js) — Runs the real git client from Node apps; 3.20 released (summary from the issue)
- [isomorphic-git](https://isomorphic-git.org/) — A pure JavaScript git reimplementation, mentioned as the alternative to Simple Git (summary from the issue)
- [Critical](https://github.com/addyosmani/critical) — Extracts and inlines above-the-fold CSS from HTML; 6.0 released (summary from the issue)
- [The Canary in the Gold Mine (CITGM)](https://github.com/nodejs/citgm) — Node project tool that tests chosen modules against a given Node build; v9.0 released (summary from the issue)
- [node-poppler](https://github.com/Fdawgs/node-poppler) — Async wrapper for the Poppler PDF renderer; 7.0 released (summary from the issue)
- [tus-node-server 1.0](https://tus.io/blog/2023/09/04/tus-node-server-v100) — Stable release of the resumable file upload server (summary from the issue)
- [Faker](https://github.com/faker-js/faker) — Fake data generator; 8.1 released (summary from the issue)
- [Node-Redis](https://github.com/redis/node-redis) — Redis client; 4.6.10 released (summary from the issue)
- [JZZ](https://github.com/jazz-soft/JZZ) — MIDI library for Node and browsers; 1.7 released (summary from the issue)
- [Neutralinojs 4.14.0 release notes](https://neutralino.js.org/docs/release-notes/framework/#v4140) — Release notes for the lightweight desktop app framework (summary from the issue)

### Good news?

- [GitHub CEO: demand for developers will still outweigh supply](https://techcrunch.com/2023/09/20/github-ceo-despite-ai-gains-demand-for-software-developers-will-still-outweigh-supply/) — GitHub's CEO expects demand for developers to stay ahead of supply despite AI gains (summary from the issue)

## Packages and tools

- [Node.js](https://github.com/nodejs/node/commit/740ca5423aabc06af48f6dacfb17335bbaa25c0c) — Runtime; fetch is being marked stable. · area: runtime
- [undici](https://github.com/nodejs/undici) — HTTP client behind Node's fetch. · area: http-networking
- [@fastify/jwt](https://www.npmjs.com/package/@fastify/jwt) — JWT plugin for Fastify used for token auth. · area: security
- [Ampt](https://getampt.com/) — Serverless platform for Node apps, now GA. · area: devops-infra
- [instant.dev](https://www.npmjs.com/package/instant.dev) — Postgres ORM and migrations. · area: databases-orms
- [prisma](https://www.npmjs.com/package/prisma) — ORM used to build test data factories. · area: databases-orms
- [minification-benchmarks](https://github.com/privatenumber/minification-benchmarks) — Minifier comparison suite. · area: build-tooling
- [Gitify](https://www.gitify.io/) — GitHub notifications menu bar app. · area: utilities
- [release-please](https://github.com/googleapis/release-please) — Release automation; 16.0 released. · area: devops-infra
- [envalid](https://github.com/af/envalid) — Environment variable validation; 8.0 released. · area: data-validation
- [rdb](https://github.com/alfateam/rdb) — Database-agnostic ORM. · area: databases-orms
- [@jazzer.js/core](https://github.com/CodeIntelligenceTesting/jazzer.js) — Coverage-guided fuzzing; 2.0 released. · area: testing
- [simple-git](https://github.com/steveukx/git-js) — git client wrapper; 3.20 released. · area: utilities
- [isomorphic-git](https://isomorphic-git.org/) — Pure JS git implementation. · area: utilities
- [critical](https://github.com/addyosmani/critical) — Critical-path CSS inliner; 6.0 released. · area: frontend-ui
- [citgm](https://github.com/nodejs/citgm) — Tests modules against Node builds; v9.0 released. · area: testing
- [node-poppler](https://github.com/Fdawgs/node-poppler) — Poppler PDF wrapper; 7.0 released. · area: utilities
- [@tus/server](https://tus.io/blog/2023/09/04/tus-node-server-v100) — Resumable upload server; 1.0 released. · area: http-networking
- [@faker-js/faker](https://github.com/faker-js/faker) — Fake data generator; 8.1 released. · area: testing
- [redis](https://github.com/redis/node-redis) — Redis client; 4.6.10 released. · area: databases-orms
- [jzz](https://github.com/jazz-soft/JZZ) — MIDI library; 1.7 released. · area: utilities
- [Neutralinojs](https://neutralino.js.org/docs/release-notes/framework/#v4140) — Lightweight desktop app framework; 4.14.0 released. · area: frontend-ui

## Worth learning next

- Run a dependency audit for polyfills your supported Node versions no longer need.
- Replace NODE_ENV checks with explicit configuration flags.
- Add a fuzz test with Jazzer.js to a parser or input validator.

## Source

- Issue on the web: https://nodeweekly.com/issues/503
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18ad2604c7be8d04)
