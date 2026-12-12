---
title: "Node Weekly #415: 7 ways to improve Node performance"
source: "Node Weekly"
date: 2021-11-25
topic: nodejs
tags: [node-weekly, performance, data-validation, server-sent-events, dynamodb]
link: "https://nodeweekly.com/issues/415"
gmail_thread: "17d57d036c1d0782"
---

## Summary

This issue opens with getting started on request validation using JSON Schema and Ajv, and seven practical ways to improve Node performance at scale. It also features node-safe for Deno-style permissions on macOS, server-sent events with Node and React, and a long tools list including ElectroDB, Polly 5.2, Wrangler 2.0 beta and the Nandu npm registry.

## Key takeaways

- Validate incoming data with JSON schemas and Ajv rather than hand-written checks.
- Performance at scale: set timeouts, cache, profile and monitor, and use clustering and load balancing to use all cores.
- node-safe uses macOS's native sandbox to restrict a Node app's file, network and process access, similar to Deno's permissions.
- Server-sent events push live updates to the browser without polling or WebSockets.
- ElectroDB simplifies single-table DynamoDB designs; Polly records and replays HTTP interactions in tests.
- Wrangler 2.0 beta improves local development for Cloudflare Workers; np streamlines npm publishing.

## Links

### Top stories

- [Getting Started with Validation in Node](https://simonplend.com/get-started-with-validation-in-node-js/) — Simon Plenderleith validates incoming data with JSON schemas and Ajv. (summary from the issue)
- [Seven Ways to Improve Node Performance at Scale](https://blog.appsignal.com/2021/11/24/7-ways-to-improve-nodejs-performance-at-scale.html) — Timeouts, caching, profiling, monitoring, clustering and load balancing. (summary from the issue)
- [node-safe](https://github.com/berstend/node-safe) — Deno-style permissions for Node on macOS using the OS sandbox. (summary from the issue)
- [Implementing Server-Sent Events (SSE) in Node and React](https://blog.tericcabrel.com/implement-server-sent-event-in-node-js/) — A basic example of pushing live updates from server to frontend without polling. (summary from the issue)
- [Getting Image Metadata (EXIF) using Node.js](https://itnext.io/getting-image-metadata-exif-using-node-js-bd14aeee981d) — David Herron extracts embedded data such as GPS coordinates from images. (summary from the issue)
- [Electron Fiddle](https://github.com/electron/fiddle) — A playground for quickly trying out Electron. (summary from the issue)
- [MicroDiff](https://github.com/AsyncBanana/microdiff) — Dependency-free diffing of objects and arrays with TypeScript support. (summary from the issue)

### Code and tools

- [ElectroDB](https://github.com/tywalch/electrodb) — Makes single-table DynamoDB designs easier to build and use. (summary from the issue)
- [Polly 5.2](https://github.com/Netflix/pollyjs) — Records, replays and stubs HTTP interactions in Node and browser tests. (summary from the issue)
- [Progress.js](https://github.com/NathanPB/progress.js) — Customisable command-line progress bars. (summary from the issue)
- [Cloudflare Wrangler 2.0 Beta](https://blog.cloudflare.com/wrangler-v2-beta/) — Beta of the Workers CLI with a live dev environment and debugging. (summary from the issue)
- [np 7.6.0](https://github.com/sindresorhus/np) — A better npm publish with an interactive UI, checks, tests and git pushes. (summary from the issue)
- [Wallpaper](https://github.com/sindresorhus/wallpaper) — Script desktop wallpaper changes on macOS, Linux and Windows. (summary from the issue)
- [Nandu](https://github.com/taskforcesh/nandu) — Security-focused open source npm registry, not yet declared production-ready. (summary from the issue)
- [The Lounge](https://github.com/thelounge/thelounge) — Modern, self-hosted web IRC client. (summary from the issue)
- [Google Cloud Firestore Node.js client v5.0](https://github.com/googleapis/nodejs-firestore) — Google's Firestore client for Node, version 5.0. (summary from the issue)
- [Jira REST API Node.js Wrapper v8.0](https://github.com/jira-node/node-jira-client) — Node wrapper for the Jira REST API. (summary from the issue)

## Packages and tools

- [ajv](https://www.npmjs.com/package/ajv) — JSON Schema validator. · area: data-validation
- [node-safe](https://github.com/berstend/node-safe) — macOS sandboxing for Node. · area: security
- [exif](https://www.npmjs.com/package/exif) — EXIF metadata reader for images. · area: utilities
- [electron-fiddle](https://github.com/electron/fiddle) — Electron playground. · area: frontend-ui
- [microdiff](https://github.com/AsyncBanana/microdiff) — Object and array diffing. · area: utilities
- [electrodb](https://github.com/tywalch/electrodb) — DynamoDB single-table library. · area: databases-orms
- [@pollyjs/core](https://github.com/Netflix/pollyjs) — HTTP record and replay; 5.2. · area: testing
- [progress.js](https://github.com/NathanPB/progress.js) — CLI progress bars. · area: cli-terminal
- [wrangler](https://blog.cloudflare.com/wrangler-v2-beta/) — Cloudflare Workers CLI; 2.0 beta. · area: devops-infra
- [np](https://github.com/sindresorhus/np) — npm publish helper; 7.6.0. · area: build-tooling
- [wallpaper](https://github.com/sindresorhus/wallpaper) — Desktop wallpaper control. · area: utilities
- [nandu](https://github.com/taskforcesh/nandu) — Self-hosted npm registry. · area: devops-infra
- [thelounge](https://github.com/thelounge/thelounge) — Web IRC client. · area: utilities
- [@google-cloud/firestore](https://github.com/googleapis/nodejs-firestore) — Firestore client; 5.0. · area: databases-orms
- [jira-client](https://github.com/jira-node/node-jira-client) — Jira REST wrapper; 8.0. · area: http-networking

## Worth learning next

- Schema-first validation shared between API docs and runtime checks.
- Single-table DynamoDB modelling and access patterns.
- Clustering versus multiple containers for scaling Node across cores.

## Source

- Issue on the web: https://nodeweekly.com/issues/415
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17d57d036c1d0782)
