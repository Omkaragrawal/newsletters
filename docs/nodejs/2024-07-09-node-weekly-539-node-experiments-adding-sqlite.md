---
title: "Node Weekly #539: Node experiments with adding SQLite"
source: "Node Weekly"
date: 2024-07-09
topic: nodejs
tags: [node-weekly, sqlite, security-releases, fastify, pnpm, postgres]
link: "https://nodeweekly.com/issues/539"
gmail_thread: "190985cae94c82ef"
---

## Summary

An early pull request proposes bundling SQLite into Node, similar to Deno's built-in key/value store, and Node 22.4.1, 20.15.1 and 18.20.4 ship security fixes for a Windows command injection and a network-import bypass. Val Town explains its move from Express to Fastify, pnpm 9.5 adds Catalogs for shared version specifiers, and ESLint previews bigger changes. In tools, Pongo gives a MongoDB-style API on top of Postgres and pgvector-node improves vector search support across Node ORMs.

## Key takeaways

- A Node PR (by Colin Ihrig and others) experiments with embedding SQLite in the Node distribution; it was still early at this point.
- Node v22.4.1, v20.15.1 and v18.20.4 complete an earlier incomplete fix for a Windows `child_process.spawn` vulnerability and block a bypass of network import restrictions via `data:` URLs.
- pnpm 9.5 Catalogs let a monorepo define dependency versions once and reuse them, cutting merge conflicts.
- Vercel now enables streaming by default for Node.js Vercel Functions.
- Pongo is a Postgres client library with a Mongo-like API (unlike FerretDB, which is a separate server speaking the Mongo protocol).
- pgvector-node adds vector similarity support for node-postgres, Knex, pg-promise, Prisma, TypeORM, MikroORM, Drizzle and more.

## Links

- [Node to Get SQLite Built-In?](https://github.com/nodejs/node/pull/53752) — An early pull request to bundle SQLite into Node, which could give it something like Deno's built-in key/value store. (summary from the issue)
- [Discussion of adding SQLite to Node](https://github.com/nodejs/node/issues/53264) — The GitHub issue with further discussion of the idea. (summary from the issue)
- [Node v22.4.1 (Current) Released](https://nodejs.org/en/blog/release/v22.4.1) — Security release finishing an incomplete Windows vulnerability fix and closing a `data:` URL bypass of network import restrictions. (summary from the issue)
- [April 2024 Windows spawn vulnerability (CVE-2024-27980)](https://nodejs.org/en/blog/vulnerability/april-2024-security-releases-2#command-injection-via-args-parameter-of-child_processspawn-without-shell-option-enabled-on-windows-cve-2024-27980---high) — The earlier command injection issue in `child_process.spawn` on Windows whose fix was completed this week. (summary from the issue)
- [Node v20.15.1 (LTS)](https://nodejs.org/en/blog/release/v20.15.1) — The LTS release carrying the same security fixes. (summary from the issue)
- [Node v18.20.4 (LTS)](https://nodejs.org/en/blog/release/v18.20.4) — The Node 18 release with the same fixes. (summary from the issue)
- [Moving from Express to Fastify (Part 1)](https://blog.val.town/blog/fastify/) — Tom MacWright explains why Val Town moved its service from Express to Fastify. (summary from the issue)
- [pnpm 9.5 Introduces Catalogs](https://socket.dev/blog/pnpm-9-5-introduces-catalogs-shareable-dependency-version-specifiers) — Socket on pnpm's new shareable dependency version specifiers and how they help monorepos. (summary from the issue)
- [What's Coming Next for ESLint](https://eslint.org/blog/2024/07/whats-coming-next-for-eslint/) — Nicholas C. Zakas says the new config system is just the start of significant changes to ESLint. (summary from the issue)
- [Vercel Enabling Streaming for All Node.js Vercel Functions](https://vercel.com/changelog/vercel-functions-to-enable-streaming-by-default) — Vercel turns streaming on by default for Node functions. (summary from the issue)
- [How I Used GitHub Projects to Move House](https://www.youtube.com/watch?v=UY8pXVBtG5Q) — A video using a house move to show how GitHub Projects works. (summary from the issue)
- [How to Parse HTML Programatically in JavaScript](https://blog.apify.com/javascript-parse-html/) — A guide to parsing HTML from JavaScript code. (summary from the issue)

### Code and tools

- [Snitch](https://github.com/4awpawz/snitch) — A CLI that builds reports from a GitHub repo's issues in five formats. (summary from the issue)
- [Snitch screencast](https://www.youtube.com/watch?v=_vUUfBxtSFE) — A 20-minute demo of Snitch's uses. (summary from the issue)
- [Pongo](https://github.com/event-driven-io/Pongo) — A Postgres client library offering a MongoDB-style API so you can code Mongo-style against Postgres. (summary from the issue)
- [FerretDB](https://github.com/FerretDB/FerretDB) — The alternative approach: a server that speaks the MongoDB protocol on top of Postgres. (summary from the issue)
- [Introducing Pongo](https://event-driven.io/en/introducting_pongo/) — The author's blog post introducing Pongo. (summary from the issue)
- [pgvector-node](https://github.com/pgvector/pgvector-node) — Improved pgvector support across the main Node Postgres clients and ORMs. (summary from the issue)
- [pgvector](https://github.com/pgvector/pgvector) — The Postgres extension that has become the standard for vector similarity search. (summary from the issue)
- [Fabric.js 6.0](https://github.com/fabricjs/fabric.js) — An object model over HTML5 canvas with SVG-to-canvas and canvas-to-SVG conversion, usable in Node through node-canvas. (summary from the issue)
- [file-type 19.1](https://github.com/sindresorhus/file-type) — Detects a file's type from a buffer and can now read from web streams. (summary from the issue)
- [file-type web streams PR](https://github.com/sindresorhus/file-type/pull/635) — The pull request adding web stream input. (summary from the issue)
- [milliparsec 3.0](https://github.com/tinyhttp/milliparsec) — A very small body parser. (summary from the issue)
- [Express Zod API 19.3](https://github.com/RobinTail/express-zod-api) — Builds Express APIs with Zod schema validation and custom middleware. (summary from the issue)
- [updtr 4.1](https://github.com/peerigon/updtr) — Updates outdated npm modules and runs tests along the way. (summary from the issue)
- [Mongoose 8.5](https://github.com/Automattic/mongoose/releases/tag/8.5.0) — Release of the MongoDB object modeling library. (summary from the issue)
- [zx 8.1.4](https://github.com/google/zx/releases/tag/8.1.4) — Release of Google's tool for writing shell scripts in Node. (summary from the issue)
- [Mocha 10.6](https://github.com/mochajs/mocha/releases/tag/v10.6.0) — Release of the test framework for Node and browsers. (summary from the issue)
- [pg-promise 11.9](https://github.com/vitaly-t/pg-promise) — Postgres interface for Node. (summary from the issue)
- [node-jq 6.0](https://github.com/sanack/node-jq) — A Node wrapper around `jq`. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v22.4.1) — Runtime; 22.4.1, 20.15.1 and 18.20.4 are security releases, and SQLite embedding is being explored. · area: runtime
- [fastify](https://www.npmjs.com/package/fastify) — Web framework Val Town migrated to from Express. · area: web-frameworks
- [express](https://www.npmjs.com/package/express) — Web framework Val Town moved away from. · area: web-frameworks
- [pnpm](https://pnpm.io/) — Package manager; 9.5 adds Catalogs for shared dependency versions. · area: build-tooling
- [ESLint](https://eslint.org/blog/2024/07/whats-coming-next-for-eslint/) — JavaScript linter with more big changes planned. · area: build-tooling
- [Vercel](https://vercel.com/changelog/vercel-functions-to-enable-streaming-by-default) — Hosting platform; Node functions now stream by default. · area: devops-infra
- [snitch](https://github.com/4awpawz/snitch) — CLI that reports on GitHub issues. · area: cli-terminal
- [pongo](https://github.com/event-driven-io/Pongo) — Mongo-like API over Postgres. · area: databases-orms
- [FerretDB](https://github.com/FerretDB/FerretDB) — MongoDB-protocol server built on Postgres. · area: databases-orms
- [pgvector](https://github.com/pgvector/pgvector-node) — pgvector support for Node clients and ORMs. · area: databases-orms
- [fabric](https://github.com/fabricjs/fabric.js) — Canvas object model; 6.0 released. · area: frontend-ui
- [canvas](https://github.com/Automattic/node-canvas) — node-canvas, a Cairo-backed canvas for Node. · area: utilities
- [file-type](https://github.com/sindresorhus/file-type) — File type detection; 19.1 reads web streams. · area: utilities
- [milliparsec](https://github.com/tinyhttp/milliparsec) — Tiny body parser; 3.0 released. · area: http-networking
- [express-zod-api](https://github.com/RobinTail/express-zod-api) — Express APIs with Zod validation; 19.3 released. · area: web-frameworks
- [updtr](https://github.com/peerigon/updtr) — Updates outdated npm modules; 4.1 released. · area: build-tooling
- [mongoose](https://github.com/Automattic/mongoose/releases/tag/8.5.0) — MongoDB ODM; 8.5 released. · area: databases-orms
- [zx](https://github.com/google/zx/releases/tag/8.1.4) — Shell scripting with Node; 8.1.4 released. · area: cli-terminal
- [mocha](https://github.com/mochajs/mocha/releases/tag/v10.6.0) — Test framework; 10.6 released. · area: testing
- [pg-promise](https://github.com/vitaly-t/pg-promise) — Postgres interface; 11.9 released. · area: databases-orms
- [node-jq](https://github.com/sanack/node-jq) — jq wrapper for Node; 6.0 released. · area: cli-terminal

## Worth learning next

- Moving an Express service to Fastify: plugins, schemas and the performance gains.
- Vector similarity search in Postgres with pgvector from a Node backend.
- Managing monorepo dependency versions with pnpm Catalogs.

## Source

- Issue on the web: https://nodeweekly.com/issues/539
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/190985cae94c82ef)
