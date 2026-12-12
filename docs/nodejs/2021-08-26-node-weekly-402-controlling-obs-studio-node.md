---
title: "Node Weekly #402: Controlling OBS Studio from Node.js"
source: "Node Weekly"
date: 2021-08-26
topic: nodejs
tags: [node-weekly, mongoose, npm-registry, native-addons, job-queues]
link: "https://nodeweekly.com/issues/402"
gmail_thread: "17b8323b46ea3c6d"
---

## Summary

After a week off, this issue leads with Mongoose 6.0 and the modest Node 16.8.0 release, plus zx 3 and npm's plan to require TLS 1.2 for registry connections. It also covers moving native add-ons from NAN to Node-API and tools ranging from Streamlabs' OBS Studio bindings to undici 4.5 and the Postgres-backed pg-boss queue.

## Key takeaways

- Mongoose 6.0 is out, with an official 5.x to 6.x migration guide.
- Node 16.8.0 adds `stream.Duplex.from`, a stream `isDisturbed` helper and public `toUSVString`; 16.7.0 added an experimental recursive `fs.cp`.
- From October 2021 the npm registry requires TLS 1.2 or later, so check old Node or proxy setups.
- Moving native add-ons from NAN to Node-API gives ABI stability across Node versions.
- undici 4.5 adds TypeScript types for its fetch implementation.
- pg-boss runs background jobs on Postgres alone; obs-studio-node and obs-websocket-js let you automate OBS Studio.

## Links

### Top stories

- [Introducing Mongoose 6.0.0](https://thecodebarbarian.com/introducing-mongoose-6.html) — Valeri Karpov presents the Mongoose 6 release for MongoDB users. (summary from the issue)
- [Migrating from 5.x to 6.x](https://mongoosejs.com/docs/migrating_to_6.html) — The official Mongoose migration guide. (summary from the issue)
- [Node v16.8.0 (Current) Released](https://nodejs.org/en/blog/release/v16.8.0/) — Adds stream.Duplex.from, a stream isDisturbed helper and public toUSVString. (summary from the issue)
- [Node v16.7.0](https://nodejs.org/en/blog/release/v16.7.0/) — The previous release, which added an experimental recursive copy (fs.cp). (summary from the issue)
- [zx 3](https://github.com/google/zx) — Google's JavaScript shell-scripting tool, with 3.0 and 3.1 released days apart. (summary from the issue)
- [The npm Registry is Deprecating TLS 1.0 and TLS 1.1](https://github.blog/2021-08-23-npm-registry-deprecating-tls-1-0-tls-1-1/) — From October, connections to npm must use TLS 1.2 or higher. (summary from the issue)
- [An Introduction to jq](https://earthly.dev/blog/jq-select/) — A reference post for jq's syntax for filtering and transforming JSON. (summary from the issue)
- [NAN to Node-API Migration: A Short Story](https://nodesource.com/blog/NAN-to-Node-API-migration-a-short-story) — A native add-on author reflects on moving from NAN to Node-API. (summary from the issue)
- [ls-lint](https://ls-lint.org/) — A linter for file and directory names that has passed 500k npm downloads. (summary from the issue)

### Code and tools

- [libOBS (OBS Studio) Bindings for Node.js and Electron](https://github.com/stream-labs/obs-studio-node) — Streamlabs' bindings that let Node and Electron apps drive OBS Studio. (summary from the issue)
- [obs-websocket-js](https://www.npmjs.com/package/obs-websocket-js) — An alternative that remote-controls an existing OBS install over WebSocket. (summary from the issue)
- [LevelGraph 3.0](https://github.com/levelgraph/levelgraph) — Graph database built on LevelDB for Node, or IndexedDB in browsers. (summary from the issue)
- [undici 4.5](https://github.com/nodejs/undici) — Modern HTTP/1.1 client for Node. (summary from the issue)
- [undici v4.5.0 release](https://github.com/nodejs/undici/releases/tag/v4.5.0) — Release notes adding TypeScript types for fetch. (summary from the issue)
- [http-server](https://github.com/http-party/http-server) — Zero-config command-line static HTTP server with more options than most. (summary from the issue)
- [pg-boss 6.2.0](https://github.com/timgit/pg-boss) — Job queue that uses Postgres features for safe, reliable background jobs. (summary from the issue)
- [Tedious 12.0](https://github.com/tediousjs/tedious) — TDS protocol module for connecting to SQL Server. (summary from the issue)
- [Fishdraw](https://github.com/LingDong-/fishdraw) — Generates varied, fully procedural fish drawings. (summary from the issue)

## Packages and tools

- [mongoose](https://www.npmjs.com/package/mongoose) — MongoDB ODM; 6.0 major release. · area: databases-orms
- [Node.js](https://nodejs.org/) — Runtime; 16.8.0 adds Duplex.from and isDisturbed, 16.7.0 adds experimental fs.cp. · area: runtime
- [zx](https://github.com/google/zx) — Shell scripts in JavaScript; 3.0 and 3.1. · area: cli-terminal
- [jq](https://earthly.dev/blog/jq-select/) — Command-line JSON processor. · area: cli-terminal
- [node-addon-api](https://www.npmjs.com/package/node-addon-api) — C++ wrapper for Node-API used in add-on migrations. · area: runtime
- [nan](https://www.npmjs.com/package/nan) — Older native abstractions layer for add-ons. · area: runtime
- [ls-lint](https://ls-lint.org/) — File and directory name linter. · area: build-tooling
- [obs-studio-node](https://github.com/stream-labs/obs-studio-node) — libOBS bindings for Node and Electron. · area: utilities
- [obs-websocket-js](https://www.npmjs.com/package/obs-websocket-js) — OBS remote control over WebSocket. · area: utilities
- [levelgraph](https://github.com/levelgraph/levelgraph) — Graph database on LevelDB; 3.0. · area: databases-orms
- [undici](https://github.com/nodejs/undici) — HTTP/1.1 client; 4.5 adds fetch types. · area: http-networking
- [http-server](https://github.com/http-party/http-server) — Static file server CLI. · area: cli-terminal
- [pg-boss](https://github.com/timgit/pg-boss) — Postgres job queue; 6.2.0. · area: messaging-queues
- [tedious](https://github.com/tediousjs/tedious) — SQL Server TDS driver; 12.0. · area: databases-orms
- [fishdraw](https://github.com/LingDong-/fishdraw) — Procedural fish drawing generator. · area: utilities

## Worth learning next

- Node-API for writing ABI-stable native add-ons.
- Using Postgres as a job queue with SKIP LOCKED, as pg-boss does.

## Source

- Issue on the web: https://nodeweekly.com/issues/402
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17b8323b46ea3c6d)
