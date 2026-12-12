---
title: "Node Weekly #558: A full-fledged canvas for Node.js apps"
source: "Node Weekly"
date: 2024-12-03
topic: nodejs
tags: [node-weekly, canvas, prisma, undici, http-caching, validation]
link: "https://nodeweekly.com/issues/558"
gmail_thread: "1938d69f73447b1e"
---

## Summary

Skia Canvas 2.0 gives Node a GPU-accelerated, browserless canvas built on Google's Skia, now with WOFF/WOFF2 fonts and WEBP export. Prisma 6 adds support for serverless and edge databases plus type-safe raw SQL, and Prisma's manifesto plans to move core logic from Rust to TypeScript. Undici v7 brings RFC 9111 client-side HTTP caching and WebSocketStream, a write-up looks inside Bluesky's engineering culture, and other tools include VineJS 3, Kaluma for the Raspberry Pi Pico, Vite 6 and Meteor 3.1.

## Key takeaways

- Skia Canvas 2.0 renders images, paths, fonts and shapes much like Chrome's canvas, with GPU acceleration, WOFF/WOFF2 and WEBP output.
- Prisma 6 works with serverless databases (PlanetScale, Neon), edge platforms (Cloudflare Workers, D1, Turso) and type-safe raw SQL; Prisma plans to move its core from Rust to TypeScript.
- Undici v7 adds RFC 9111-compliant HTTP caching on the client, stricter `fetch()` compliance, WebSocketStream and a new way to customize request lifecycles.
- The Pragmatic Engineer's look at Bluesky shows how a small team builds and runs a large social network.
- VineJS 3.0 validates form data and JSON with runtime and static type safety (with some breaking changes).
- Vite 6.0 drops Node 21 support.

## Links

- [Skia Canvas 2.0](https://skia-canvas.org/) — A GPU-accelerated browserless canvas for Node built on Skia, adding WOFF/WOFF2 fonts and WEBP export. (summary from the issue)
- [Skia Canvas GitHub repo](https://github.com/samizdatco/skia-canvas) — Source for Skia Canvas. (summary from the issue)
- [Skia](https://skia.org) — Google's 2D graphics engine. (summary from the issue)
- [Prisma 6: Better Performance, More Flexibility and Type-Safe SQL](https://www.prisma.io/blog/prisma-6-better-performance-more-flexibility-and-type-safe-sql) — Prisma 6 supports serverless and edge databases, D1 and Turso, and type-safe raw SQL. (summary from the issue)
- [Upgrading to Prisma 6](https://www.prisma.io/docs/orm/more/upgrade-guides/upgrading-versions/upgrading-to-prisma-6) — The Prisma ORM 6 upgrade guide. (summary from the issue)
- [Prisma ORM manifesto](https://www.prisma.io/blog/prisma-orm-manifesto) — Prisma's future priorities, including moving core logic from Rust to TypeScript. (summary from the issue)

### In brief

- [Porffor](https://porffor.dev/) — An ahead-of-time JavaScript compiler with a new homepage. (summary from the issue)
- [Advent of Code 2024](https://adventofcode.com/) — The daily pre-Christmas programming challenge is underway. (summary from the issue)
- [test262.fyi](https://test262.fyi/) — Shows how JavaScript engines score on the official ECMAScript conformance suite. (summary from the issue)
- [Inside Bluesky's Engineering Culture](https://newsletter.pragmaticengineer.com/p/bluesky-engineering-culture) — The Pragmatic Engineer on how Bluesky's team builds and ships. (summary from the issue)

### Articles

- [Writing Composable SQL using Knex and Pipelines](https://lackofimagination.org/2024/11/writing-composable-sql-using-knex-and-pipelines/) — Building composable queries with Knex and function pipelines. (summary from the issue)
- [Using Generative AI to Parse Web Pages into Data](https://www.raymondcamden.com/2024/11/27/using-generative-ai-to-parse-web-pages-into-data) — Raymond Camden uses Google's Gemini to turn web pages into structured data. (summary from the issue)
- [Unit Testing in Node with Jest](https://blog.appsignal.com/2024/11/27/unit-testing-in-nodejs-with-jest.html) — AppSignal's guide to Jest unit tests. (summary from the issue)
- [Building Deep-Links in an Electron App](https://www.bigbinary.com/blog/deep-link-electron-app) — Adding deep link handling to an Electron app. (summary from the issue)

### Code and tools

- [Undici v7](https://blog.platformatic.dev/undici-v7-is-here) — Major release of Node's HTTP client with RFC 9111 caching, stricter fetch compliance, WebSocketStream and lifecycle customization. (summary from the issue)
- [Bringing HTTP caching to Node.js](https://blog.platformatic.dev/bringing-http-caching-to-nodejs) — Platformatic's article on the new client-side caching. (summary from the issue)
- [VineJS 3.0](https://vinejs.dev/docs/introduction) — Fast backend validation for form data and JSON with runtime and static type safety. (summary from the issue)
- [VineJS 3.0 release notes](https://github.com/vinejs/vine/releases/tag/v3.0.0) — Breaking changes in 3.0. (summary from the issue)
- [Kaluma](https://kalumajs.org/) — A tiny JavaScript runtime with some Node-like features that fits the Raspberry Pi Pico's 64KB. (summary from the issue)
- [elixir-nodejs](https://github.com/revelrylabs/elixir-nodejs) — Call Node.js functions from Elixir apps. (summary from the issue)
- [Elixir](https://elixir-lang.org/) — The functional language on the Erlang VM. (summary from the issue)
- [png2embeddedjson](https://www.npmjs.com/package/png2embeddedjson) — Converts PNGs to base64 RGB565 JSON for small microcontroller displays. (summary from the issue)
- [Oniguruma-to-ES](https://github.com/slevithan/oniguruma-to-es) — Converts Oniguruma regex patterns (Ruby, TextMate) to native JavaScript regexes. (summary from the issue)
- [Oniguruma](https://github.com/kkos/oniguruma) — The original regex engine. (summary from the issue)
- [Oniguruma-to-ES demo](https://slevithan.github.io/oniguruma-to-es/demo/) — Online converter demo. (summary from the issue)

### Releases

- [NeutralinoJS 5.5](https://neutralino.js.org/docs/release-notes/framework/#v550) — Lightweight cross-platform app framework and Electron alternative. (summary from the issue)
- [Vite 6.0](https://vite.dev/blog/announcing-vite6) — Major release of the frontend build tool; drops Node 21 support. (summary from the issue)
- [node-llama-cpp 3.3](https://github.com/withcatai/node-llama-cpp) — Run LLMs locally via llama.cpp bindings. (summary from the issue)
- [NodeGui 0.70](https://github.com/nodegui/nodegui) — Qt6-based native desktop apps in JavaScript. (summary from the issue)
- [Faker 9.3](https://github.com/faker-js/faker/releases/tag/v9.3.0) — Fake data generation. (summary from the issue)
- [apns2 12.0](https://github.com/AndrewBarba/apns2) — Client for Apple's Push Notification Service. (summary from the issue)
- [JZZ 1.8.7](https://jazz-soft.net/doc/JZZ/) — MIDI library for Node and browsers. (summary from the issue)
- [ArangoJS 9.2](https://github.com/arangodb/arangojs/releases/tag/v9.2.0) — ArangoDB driver. (summary from the issue)
- [lmdb-js 3.2](https://github.com/kriszyp/lmdb-js) — LMDB data store wrapper. (summary from the issue)
- [DOCX 9.1](https://github.com/dolanmiu/docx) — Word document generation. (summary from the issue)
- [Opossum 8.4](https://github.com/nodeshift/opossum) — Circuit breaker. (summary from the issue)
- [ESLint v9.16.0](https://eslint.org/blog/2024/11/eslint-v9.16.0-released/) — ESLint release announcement. (summary from the issue)
- [Meteor.js 3.1](https://blog.meteor.com/meteor-js-3-1-a-new-dawn-for-full-stack-javascript-development-fe54c372c314) — Full-stack JavaScript framework release. (summary from the issue)

## Packages and tools

- [skia-canvas](https://github.com/samizdatco/skia-canvas) — Browserless canvas on Skia; 2.0 adds WOFF and WEBP. · area: utilities
- [prisma](https://www.prisma.io/blog/prisma-6-better-performance-more-flexibility-and-type-safe-sql) — ORM; 6.0 adds edge and serverless database support. · area: databases-orms
- [Porffor](https://porffor.dev/) — Ahead-of-time JavaScript compiler. · area: runtime
- [knex](https://www.npmjs.com/package/knex) — SQL query builder used for composable SQL. · area: databases-orms
- [jest](https://www.npmjs.com/package/jest) — Test framework. · area: testing
- [electron](https://www.bigbinary.com/blog/deep-link-electron-app) — Desktop framework; deep linking guide. · area: frontend-ui
- [undici](https://blog.platformatic.dev/undici-v7-is-here) — HTTP client; v7 adds RFC 9111 caching and WebSocketStream. · area: http-networking
- [@vinejs/vine](https://github.com/vinejs/vine/releases/tag/v3.0.0) — Validation library; 3.0 released. · area: data-validation
- [Kaluma](https://kalumajs.org/) — JS runtime for Raspberry Pi Pico. · area: runtime
- [elixir-nodejs](https://github.com/revelrylabs/elixir-nodejs) — Call Node from Elixir. · area: runtime
- [png2embeddedjson](https://www.npmjs.com/package/png2embeddedjson) — PNG to embedded JSON converter. · area: utilities
- [oniguruma-to-es](https://github.com/slevithan/oniguruma-to-es) — Oniguruma to JS regex converter. · area: utilities
- [neutralinojs](https://neutralino.js.org/docs/release-notes/framework/#v550) — Lightweight desktop framework; 5.5 released. · area: frontend-ui
- [vite](https://vite.dev/blog/announcing-vite6) — Frontend build tool; 6.0 drops Node 21. · area: build-tooling
- [node-llama-cpp](https://github.com/withcatai/node-llama-cpp) — Local LLMs; 3.3 released. · area: ai-llm
- [@nodegui/nodegui](https://github.com/nodegui/nodegui) — Qt6 desktop apps; 0.70 released. · area: frontend-ui
- [@faker-js/faker](https://github.com/faker-js/faker/releases/tag/v9.3.0) — Fake data; 9.3 released. · area: testing
- [apns2](https://github.com/AndrewBarba/apns2) — Apple push notifications client; 12.0 released. · area: http-networking
- [jzz](https://jazz-soft.net/doc/JZZ/) — MIDI library; 1.8.7 released. · area: utilities
- [arangojs](https://github.com/arangodb/arangojs/releases/tag/v9.2.0) — ArangoDB driver; 9.2 released. · area: databases-orms
- [lmdb](https://github.com/kriszyp/lmdb-js) — LMDB wrapper; 3.2 released. · area: databases-orms
- [docx](https://github.com/dolanmiu/docx) — Word generation; 9.1 released. · area: utilities
- [opossum](https://github.com/nodeshift/opossum) — Circuit breaker; 8.4 released. · area: utilities
- [ESLint](https://eslint.org/blog/2024/11/eslint-v9.16.0-released/) — Linter; 9.16.0 released. · area: build-tooling
- [meteor](https://blog.meteor.com/meteor-js-3-1-a-new-dawn-for-full-stack-javascript-development-fe54c372c314) — Full-stack framework; 3.1 released. · area: web-frameworks

## Worth learning next

- Client-side HTTP caching in Node with Undici's cache interceptor and how RFC 9111 rules apply.
- Prisma's TypedSQL and edge adapters for serverless Postgres like Neon.
- Server-side image generation in Node with Skia Canvas versus node-canvas.

## Source

- Issue on the web: https://nodeweekly.com/issues/558
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1938d69f73447b1e)
