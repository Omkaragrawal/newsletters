---
title: "Node Weekly #547: Express.js 5.0"
source: "Node Weekly"
date: 2024-09-10
topic: nodejs
tags: [node-weekly, express, typescript, cloudflare-workers, background-jobs, image-processing]
link: "https://nodeweekly.com/issues/547"
gmail_thread: "191dcc36543e4ef9"
---

## Summary

Express 5.0 was tagged on GitHub, the first result of the effort to move Express forward: Node 18 minimum, better error handling, a threat model and updated dependencies, though npm still tagged it `next`. TypeScript 5.6 shipped with iterator helpers and better Node module handling, Cloudflare Workers added support for many more Node APIs and npm packages, and Wasp interviewed the pg-boss maintainer. Other pieces cover setImmediate vs setTimeout, a $4 Hetzner VM versus serverless, Slonik, supply chain attacks and pgvector semantic search, with tools including Jimp 1.6, jsdiff 7 and Faker 9.

## Key takeaways

- Express 5.0 requires Node 18+, improves error handling (async errors), adds a threat model and refreshes dependencies; it was still on the `next` npm tag at this point.
- TypeScript 5.6 adds iterator helper types, arbitrary module identifiers, `--noUncheckedSideEffectImports`, and respects file extensions and package.json inside node_modules.
- Cloudflare Workers combines polyfills with native code to support many more npm packages and Node APIs.
- pg-boss 10 is a mature Postgres-backed job queue, a good option when you already run Postgres.
- `setImmediate` runs after I/O callbacks in the current loop iteration, while `setTimeout(fn, 0)` waits for the timers phase; the difference matters in Node.
- Jimp handles BMP, GIF, JPEG, PNG and TIFF in pure JavaScript, unlike Sharp, which depends on native libraries.

## Links

- [Express.js 5.0 Released; Sort Of](https://github.com/expressjs/express/releases/tag/v5.0.0) — The v5.0.0 GitHub release: Node 18 minimum, error handling and tooling improvements, a threat model and dependency updates. (summary from the issue)
- [Plan to push Express forward](https://github.com/expressjs/discussions/issues/160) — The discussion that restarted Express development earlier in 2024. (summary from the issue)
- [Express threat model PR](https://github.com/expressjs/express/pull/5526) — The pull request adding a threat model to Express. (summary from the issue)
- [Express versions on npm](https://www.npmjs.com/package/express?activeTab=versions) — The npm versions tab, where 5.0 was still tagged `next`. (summary from the issue)

### In brief

- [Announcing TypeScript 5.6](https://devblogs.microsoft.com/typescript/announcing-typescript-5-6/) — Iterator helpers, arbitrary module identifiers, `--noUncheckedSideEffectImports` and better CommonJS/ESM handling. (summary from the issue)
- [TypeScript 5.6: respecting file extensions and package.json in node_modules](https://devblogs.microsoft.com/typescript/announcing-typescript-5-6/#respecting-file-extensions-and-package.json-from-within-node_modules14) — The release section on improved Node module resolution. (summary from the issue)
- [More npm packages on Cloudflare Workers](https://blog.cloudflare.com/more-npm-packages-on-cloudflare-workers-combining-polyfills-and-native-code/) — Cloudflare combines polyfills and native code so Workers support many more Node APIs. (summary from the issue)
- [pg-boss](https://github.com/timgit/pg-boss) — A popular Postgres-based background job system for Node. (summary from the issue)
- [Interview with pg-boss maintainer Tim Jones](https://wasp-lang.dev/blog/2024/09/03/OS-builders-interview-with-tim-jones-pgboss) — Wasp asks why pg-boss exists and how it works. (summary from the issue)
- [pg-boss 10.0](https://github.com/timgit/pg-boss/releases/tag/10.0.0) — The latest major release of pg-boss. (summary from the issue)

### Articles

- [setImmediate() vs setTimeout()](https://www.trevorlasn.com/blog/setimmediate-vs-settimeout-in-javascript) — Trevor Lasn on how the two scheduling functions behave differently in Node. (summary from the issue)
- [setImmediate on MDN](https://developer.mozilla.org/en-US/docs/Web/API/Window/setImmediate) — MDN marks setImmediate as deprecated in browsers. (summary from the issue)
- [Set Up a $4/mo Hetzner VM to Skip the 'Serverless Tax'?](https://shipixen.com/tutorials/self-host-web-app-on-a-hetzner-virtual-machine) — A cheap VM can be cheaper and more convenient than serverless for many apps. (summary from the issue)
- [Integrating Slonik with Express.js](https://contra.com/p/bgA66gkW-integrating-slonik-with-expressjs) — Gajus Kuizinas shows how to use the type-safe Slonik Postgres client with Express. (summary from the issue)
- [How to Create a Weekly Google Analytics Report That Posts to Slack](https://www.smashingmagazine.com/2024/09/how-create-weekly-google-analytics-report-posts-slack/) — Automating a weekly analytics report into Slack. (summary from the issue)
- [Securing Node Apps from Supply Chain Attacks](https://auth0.com/blog/secure-nodejs-applications-from-supply-chain-attacks/) — Auth0 on protecting Node apps against compromised dependencies. (summary from the issue)
- [Implementing Filtered Semantic Search Using pgvector and JavaScript](https://www.timescale.com/blog/implementing-filtered-semantic-search-using-pgvector-and-javascript/) — Timescale on semantic search with filters using pgvector from JavaScript. (summary from the issue)
- [How to Detect Broken Links with Playwright](https://www.checklyhq.com/blog/how-to-detect-broken-links-with-playwright/) — Checkly on finding broken links with Playwright. (summary from the issue)

### Code and tools

- [Jimp 1.6](https://jimp-dev.github.io/jimp/) — Pure JavaScript image processing (blur, color, resize, rotate) with no native dependencies. (summary from the issue)
- [Jimp GitHub repo](https://github.com/jimp-dev/jimp) — Source for Jimp. (summary from the issue)
- [Jimp in the browser](https://jimp-dev.github.io/jimp/guides/browser/) — Guide to using Jimp in browsers. (summary from the issue)
- [jsdiff 7.0](https://github.com/kpdecker/jsdiff) — Text diffing in several modes, including patch creation. (summary from the issue)
- [jsdiff online demo](http://incaseofstairs.com/jsdiff/) — Try jsdiff in the browser. (summary from the issue)
- [Rockpack 4.4](https://alexsergey.github.io/rockpack/) — A Create React App alternative with SSR, linting and testing built in. (summary from the issue)
- [Rockpack GitHub repo](https://github.com/AlexSergey/rockpack) — Source for Rockpack. (summary from the issue)
- [node-html-to-image 5.0](https://github.com/frinyvonnick/node-html-to-image) — Generates images from HTML using Puppeteer, with Handlebars templating. (summary from the issue)
- [create-fastify 5.0](https://github.com/fastify/create-fastify) — Scaffolds a Fastify project with `npm init fastify`. (summary from the issue)
- [file-type 19.5](https://github.com/sindresorhus/file-type) — File type detection, now with WebVTT. (summary from the issue)
- [better-sqlite3 11.3](https://github.com/WiseLibs/better-sqlite3) — SQLite for Node, now on SQLite 3.46.1. (summary from the issue)
- [Faker 9.0](https://github.com/faker-js/faker) — Generates large amounts of fake data. (summary from the issue)
- [Faker 9 upgrade guide](https://v9.fakerjs.dev/guide/upgrading.html) — Migration notes for Faker 9. (summary from the issue)
- [pnpm 9.10](https://github.com/pnpm/pnpm/releases/tag/v9.10.0) — Package manager release. (summary from the issue)
- [ESLint 9.10](https://eslint.org/blog/2024/09/eslint-v9.10.0-released/) — ESLint now ships its own types. (summary from the issue)
- [ini 5.0](https://github.com/npm/ini) — npm's INI parser and serializer. (summary from the issue)

## Packages and tools

- [express](https://github.com/expressjs/express/releases/tag/v5.0.0) — Web framework; 5.0 requires Node 18 and improves error handling. · area: web-frameworks
- [typescript](https://devblogs.microsoft.com/typescript/announcing-typescript-5-6/) — TypeScript 5.6 released. · area: build-tooling
- [Cloudflare Workers](https://blog.cloudflare.com/more-npm-packages-on-cloudflare-workers-combining-polyfills-and-native-code/) — Serverless platform with much broader Node API support. · area: devops-infra
- [pg-boss](https://github.com/timgit/pg-boss) — Postgres-backed job queue; 10.0 released. · area: messaging-queues
- [slonik](https://github.com/gajus/slonik) — Type-safe composable Postgres client. · area: databases-orms
- [pgvector](https://www.timescale.com/blog/implementing-filtered-semantic-search-using-pgvector-and-javascript/) — Postgres vector search used for semantic search. · area: databases-orms
- [playwright](https://www.npmjs.com/package/playwright) — Browser testing, used to find broken links. · area: testing
- [jimp](https://github.com/jimp-dev/jimp) — Pure JS image processing; 1.6 released. · area: utilities
- [sharp](https://sharp.pixelplumbing.com/) — Native-backed image processing compared with Jimp. · area: utilities
- [diff](https://github.com/kpdecker/jsdiff) — jsdiff text diffing; 7.0 released. · area: utilities
- [rockpack](https://github.com/AlexSergey/rockpack) — React app builder; 4.4 released. · area: frontend-ui
- [node-html-to-image](https://github.com/frinyvonnick/node-html-to-image) — HTML to image via Puppeteer; 5.0 released. · area: utilities
- [create-fastify](https://github.com/fastify/create-fastify) — Fastify scaffolder; 5.0 released. · area: web-frameworks
- [file-type](https://github.com/sindresorhus/file-type) — File type detection; 19.5 adds WebVTT. · area: utilities
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite driver; 11.3 uses SQLite 3.46.1. · area: databases-orms
- [@faker-js/faker](https://github.com/faker-js/faker) — Fake data generator; 9.0 released. · area: testing
- [pnpm](https://github.com/pnpm/pnpm/releases/tag/v9.10.0) — Package manager; 9.10 released. · area: build-tooling
- [ESLint](https://eslint.org/blog/2024/09/eslint-v9.10.0-released/) — Linter; 9.10 ships types. · area: build-tooling
- [ini](https://github.com/npm/ini) — INI parser; 5.0 released. · area: utilities

## Worth learning next

- Migrating an Express 4 app to Express 5: path-to-regexp changes, removed methods and async error handling.
- Postgres-backed job queues (pg-boss) versus Redis queues like BullMQ.
- The Node event loop phases that explain setImmediate, setTimeout and process.nextTick ordering.

## Source

- Issue on the web: https://nodeweekly.com/issues/547
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/191dcc36543e4ef9)
