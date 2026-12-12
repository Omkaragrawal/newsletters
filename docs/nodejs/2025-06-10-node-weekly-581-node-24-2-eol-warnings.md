---
title: "Node Weekly #581: Node 24.2, and some EOL warnings"
source: "Node Weekly"
date: 2025-06-10
topic: nodejs
tags: [node-weekly, eol, nodejs-releases, testing, orm, tc39]
link: "https://nodeweekly.com/issues/581"
gmail_thread: "1975a2e9965b10d6"
---

## Summary

Matteo Collina warns about running end-of-life Node versions, explaining what EOL means for Node 18 and earlier and recommending Node 22 over 20. Node 24.2 adds `import.meta.main` and drops HTTP/2 priority signalling, and Jest 30 is a long-awaited major. Articles cover native hot module reloading via module hooks, config and env handling, and Postgres migrations, while tools include Orange ORM, Mock Service Worker and Babel 8 beta.

## Key takeaways

- Node 18 and older are EOL with no security fixes; Collina recommends moving straight to Node 22.
- Node 24.2 adds `import.meta.main`, a boolean that tells an ES module whether it is the entry point.
- With the permission model, `--allow-fs-read` no longer needs to include the app entrypoint.
- Jest 30 is out with many significant changes after a long gap.
- Module hooks make native hot module reloading possible without a bundler.
- Prisma 6.9 previews the Rust-free ORM engine for Postgres and SQLite; Babel 8 beta completes its breaking changes.

## Links

### Featured

- [PSA: Beware of End-of-Life Node.js Versions](https://nodejs.org/en/blog/announcements/node-18-eol-support) — Matteo Collina on what EOL means for Node 18 and earlier, and options for legacy users (summary from the issue)
- [Should TypeScript support be backported to Node 22?](https://bsky.app/profile/nodeland.dev/post/3lr6qoy5s3p2t) — Collina asks the community about a backport (summary from the issue)
- [Node v24.2.0 (Current) Released](https://nodejs.org/en/blog/release/v24.2.0) — Adds `import.meta.main` and removes HTTP/2 priority signalling (summary from the issue)
- [PR: --allow-fs-read entrypoint change](https://github.com/nodejs/node/pull/58579) — The entrypoint no longer needs to be in the read allowlist (summary from the issue)
- [Node permissions docs](https://nodejs.org/api/permissions.html) — The permission model reference (summary from the issue)

### In brief

- [TC39 advances 9 proposals](https://socket.dev/blog/tc39-advances-9-proposals) — Roundup including Array.fromAsync, Error.isError and explicit resource management (summary from the issue)
- [Jest 30](https://jestjs.io/blog/2025/06/04/jest-30) — Major release of the Jest testing framework (summary from the issue)
- [SQLite-JS](https://github.com/sqliteai/sqlite-js) — Write custom SQLite functions in JavaScript (summary from the issue)

### Articles

- [Native Hot Module Reloading in Node via Module Hooks](https://immaculata.dev/blog/native-nodejs-hmr.html) — Using module hooks for efficient native HMR (summary from the issue)
- [Unpacking Config and Environment Variables in Node](https://blog.platformatic.dev/stop-losing-sleep-over-nodejs-config-heres-how-to-get-it-right) — Recap of a session by Liran Tal on handling config and env vars (summary from the issue)
- [A Way to Handle Postgres Migrations in Node](https://blog.bitexpert.de/blog/migrations-with-node-pg-migrate) — Boas Falke recommends node-pg-migrate (summary from the issue)
- [Building APIs with Node.js and gRPC](https://www.honeybadger.io/blog/building-apis-with-node-js-and-grpc/) — Salem Olorundare's gRPC API guide (summary from the issue)
- [Using SQL in Node with Sequelize](https://blog.appsignal.com/2025/06/11/using-sql-in-nodejs-with-sequelize.html) — Damilola Olatunji on Sequelize (summary from the issue)

### Code and tools

- [Orange ORM](https://orange-orm.io/) — Active Record-style ORM for Node, Bun and Deno with TypeScript support (summary from the issue)
- [Mock Service Worker](https://mswjs.io/) — Intercepts REST and GraphQL requests for mocking with Express-like routes (summary from the issue)
- [MSW GitHub repo](https://github.com/mswjs/msw) — Source for Mock Service Worker (summary from the issue)
- [tz-lookup](https://github.com/photostructure/tz-lookup) — Fast time zone estimates from latitude and longitude (summary from the issue)
- [Babel 8 Beta](https://babel.dev/blog/2025/05/30/babel-8-beta) — Babel 8 beta with breaking changes complete (summary from the issue)
- [Prisma 6.9 release](https://github.com/prisma/prisma/releases/tag/6.9.0) — Rust-free ORM engine in preview for Postgres and SQLite (summary from the issue)
- [OpenAI Node 5.2 release](https://github.com/openai/openai-node/releases/tag/v5.2.0) — Official OpenAI SDK release (summary from the issue)
- [MongoDB Node.js Driver 6.17 release](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.17.0) — Official driver release (summary from the issue)
- [node-llama-cpp 3.9 release](https://github.com/withcatai/node-llama-cpp/releases/tag/v3.9.0) — Local LLMs via llama.cpp (summary from the issue)
- [Firewalk](https://github.com/kafkas/firewalk) — Efficient Firestore collection traversal; 2.3 (summary from the issue)
- [Rewire](https://github.com/jhnns/rewire) — Monkey-patching for unit tests; 8.0 (summary from the issue)
- [Jasmine 5.8 release notes](https://github.com/jasmine/jasmine/blob/main/release_notes/5.8.0.md) — Test framework release (summary from the issue)
- [node-hid](https://github.com/node-hid/node-hid) — Access USB and Bluetooth HID devices; 3.2 (summary from the issue)
- [Mocha](https://github.com/mochajs/mocha) — Test framework; 11.6 (summary from the issue)
- [JsBarcode](https://github.com/lindell/JsBarcode) — Barcode generation; 3.12 (summary from the issue)
- [AVA 6.4 release](https://github.com/avajs/ava/releases/tag/v6.4.0) — Test runner release (summary from the issue)

### Elsewhere in JavaScript

- [Rolldown](https://rolldown.rs/) — Rust-based bundler intended to power Vite (summary from the issue)
- [Announcing Rolldown-Vite](https://voidzero.dev/posts/announcing-rolldown-vite) — Evan You's Vite variant using Rolldown now (summary from the issue)
- [Gleam's JavaScript output gets 30% faster](https://gleam.run/news/gleam-javascript-gets-30-percent-faster/) — Gleam, which targets Erlang and JS, speeds up its JS output (summary from the issue)
- [State of CSS 2025 survey](https://survey.devographics.com/en-US/survey/state-of-css/2025) — The annual CSS survey is open (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 24.2 adds import.meta.main, Node 18 and earlier EOL. · area: runtime
- [jest](https://jestjs.io/blog/2025/06/04/jest-30) — Test framework; 30. · area: testing
- [sqlite-js](https://github.com/sqliteai/sqlite-js) — JS functions in SQLite. · area: databases-orms
- [node-pg-migrate](https://www.npmjs.com/package/node-pg-migrate) — Postgres migrations. · area: databases-orms
- [@grpc/grpc-js](https://www.npmjs.com/package/@grpc/grpc-js) — gRPC implementation for Node. · area: http-networking
- [sequelize](https://www.npmjs.com/package/sequelize) — SQL ORM. · area: databases-orms
- [orange-orm](https://orange-orm.io/) — Active Record ORM. · area: databases-orms
- [msw](https://github.com/mswjs/msw) — API mocking. · area: testing
- [tz-lookup](https://github.com/photostructure/tz-lookup) — Time zone from coordinates. · area: utilities
- [Babel](https://babel.dev/blog/2025/05/30/babel-8-beta) — JavaScript compiler; 8 beta. · area: build-tooling
- [prisma](https://github.com/prisma/prisma) — ORM; 6.9 previews the Rust-free engine. · area: databases-orms
- [openai](https://github.com/openai/openai-node) — OpenAI SDK; 5.2. · area: ai-llm
- [mongodb](https://github.com/mongodb/node-mongodb-native) — MongoDB driver; 6.17. · area: databases-orms
- [node-llama-cpp](https://github.com/withcatai/node-llama-cpp) — Local LLMs; 3.9. · area: ai-llm
- [firewalk](https://github.com/kafkas/firewalk) — Firestore traversal; 2.3. · area: databases-orms
- [rewire](https://github.com/jhnns/rewire) — Test monkey-patching; 8.0. · area: testing
- [jasmine](https://github.com/jasmine/jasmine) — Test framework; 5.8. · area: testing
- [node-hid](https://github.com/node-hid/node-hid) — HID device access; 3.2. · area: utilities
- [mocha](https://github.com/mochajs/mocha) — Test framework; 11.6. · area: testing
- [jsbarcode](https://github.com/lindell/JsBarcode) — Barcode generation; 3.12. · area: utilities
- [ava](https://github.com/avajs/ava) — Test runner; 6.4. · area: testing
- [rolldown](https://rolldown.rs/) — Rust bundler for Vite. · area: build-tooling

## Worth learning next

- Plan the Node 18 to 22 upgrade (OpenSSL 3, fetch, test runner changes).
- `import.meta.main` for scripts that are both importable modules and CLIs.
- Module customization hooks for HMR, mocking and custom loaders.

## Source

- Issue on the web: https://nodeweekly.com/issues/581
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1975a2e9965b10d6)
