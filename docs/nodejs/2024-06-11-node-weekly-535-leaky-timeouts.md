---
title: "Node Weekly #535: Leaky timeouts"
source: "Node Weekly"
date: 2024-06-11
topic: nodejs
tags: [node-weekly, memory-leaks, testing, ipc, uuid, feature-flags]
link: "https://nodeweekly.com/issues/535"
gmail_thread: "190087889a4b5e42"
---

## Summary

Armin Ronacher explains how Sentry leaked memory by holding on to the `Timeout` objects returned by `setTimeout`. A new official guide covers Node's test runner including snapshot tests, Execa 9.2 adds IPC between Node processes, and TypeScript 5.5 reaches RC. Tools include uuid v10 with v6-v8 support, Lambda API 1.1, GraphQL query complexity analysis, Unleash 6 for feature toggles, and CodeFlattener for feeding code to LLMs.

## Key takeaways

- In Node, `setTimeout` returns a `Timeout` object; keeping references to it (for example in a map) can keep closures alive and leak memory.
- Node's test runner supports snapshot tests from 22.3 onwards, documented in the new official guide.
- Execa 9.2 adds IPC methods so parent and child Node processes can exchange messages through a clean API.
- uuid v10 adds v6, v7 and v8 UUIDs, and drops Node 12 and 14.
- Query complexity analysis rejects overly expensive GraphQL queries to guard against resource exhaustion.
- Unleash 6 is a self-hostable feature toggle service with clients for many languages.

## Links

- [Node is Leaking Memory? setTimeout Could Be The Reason](https://lucumr.pocoo.org/2024/6/5/node-timeout/) — Armin Ronacher on memory retained via `Timeout` objects at Sentry. (summary from the issue)
- [Using Node.js's Test Runner](https://nodejs.org/en/learn/test-runner/using-test-runner) — Jacob Smith's official guide to setting up `node:test`. (summary from the issue)
- [Snapshot tests](https://nodejs.org/en/learn/test-runner/using-test-runner#snapshot-tests) — The guide's section on snapshot testing in Node 22.3+. (summary from the issue)
- [IPC made easy with Execa 9.2](https://itnext.io/ipc-made-easy-with-execa-9-2-939c6a358731) — ehmicky shows Execa's new inter-process messaging API. (summary from the issue)
- [Execa](https://github.com/sindresorhus/execa) — Execa's repository. (summary from the issue)
- [Execa 9.2.0 release](https://github.com/sindresorhus/execa/releases/tag/v9.2.0) — Release notes for 9.2.0. (summary from the issue)

### Quick bits

- [Announcing TypeScript 5.5 RC](https://devblogs.microsoft.com/typescript/announcing-typescript-5-5-rc/) — The first release candidate of TypeScript 5.5. (summary from the issue)
- [Theo on TypeScript 5.5](https://www.youtube.com/watch?v=4XgIvE5SH4Y) — Video calling 5.5 one of the biggest updates in years. (summary from the issue)
- [TEO](https://teodev.io/) — Schema-driven web API framework that generates code for Rust, Python and Node. (summary from the issue)
- [JSR: The JavaScript Package Registry We've Been Waiting For?](https://lev.engineer/blog/jsr-the-javascript-package-registry-we-ve-been-waiting-for) — Lev Gelfenbuim weighs up JSR. (summary from the issue)
- [Top 12 Git Commands Every Developer Must Know](https://github.blog/2024-06-10-top-12-git-commands-every-developer-must-know/) — GitHub's list of everyday git commands. (summary from the issue)

### Code and tools

- [uuid v10](https://github.com/uuidjs/uuid) — RFC-compliant UUIDs v1-v8 for browsers and Node 18+. (summary from the issue)
- [uuid v10 changelog](https://github.com/uuidjs/uuid/blob/main/CHANGELOG.md#1000-2024-06-07) — What changed in 10.0. (summary from the issue)
- [Lambda API 1.1](https://github.com/jeremydaly/lambda-api) — Lightweight Express-like framework for Lambda behind API Gateway. (summary from the issue)
- [Merge Anything 6.0](https://github.com/mesqueeb/merge-anything) — Recursively merges objects and other types more deeply than `Object.assign()`. (summary from the issue)
- [GraphQL Query Complexity](https://github.com/slicknode/graphql-query-complexity) — Analyses and rejects overly complex GraphQL.js queries. (summary from the issue)
- [Unleash 6.0](https://github.com/Unleash/unleash) — Self-hostable feature toggle service built on Node. (summary from the issue)
- [CodeFlattener](https://github.com/bchr02/CodeFlattener) — Condenses a Node codebase into one JS file for LLM analysis. (summary from the issue)

### Releases

- [c8 10.0](https://github.com/bcoe/c8) — Coverage reports from Node's built-in coverage. (summary from the issue)
- [YouTube.js 10.0](https://github.com/LuanRT/YouTube.js) — Unofficial YouTube internal API client. (summary from the issue)
- [pnpm 9.3](https://github.com/pnpm/pnpm/releases/tag/v9.3.0) — Package manager release. (summary from the issue)
- [npm-package-json-lint 8.0](https://github.com/tclindner/npm-package-json-lint) — Linter for package.json files. (summary from the issue)
- [Ottoman 2.5](https://github.com/couchbaselabs/node-ottoman) — Couchbase ODM, now with transactions. (summary from the issue)
- [Electron 31.0](https://github.com/electron/electron/releases/tag/v31.0.0) — Electron release linked under the Electron Packager entry. (summary from the issue)
- [ExpressoTS 2.12](https://github.com/expressots/expressots) — TypeScript server framework. (summary from the issue)
- [rpc-websockets 9.0](https://github.com/elpheria/rpc-websockets) — JSON-RPC 2.0 over WebSockets. (summary from the issue)
- [strong-soap 4.1](https://github.com/loopbackio/strong-soap) — SOAP driver. (summary from the issue)
- [Javet 3.1.3](https://github.com/caoccao/Javet) — Embeds V8 JavaScript in Java. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/learn/test-runner/using-test-runner) — Runtime; built-in test runner gains snapshot tests in 22.3. · area: runtime
- [execa](https://github.com/sindresorhus/execa/releases/tag/v9.2.0) — Process execution; 9.2 adds IPC methods. · area: cli-terminal
- [TypeScript](https://devblogs.microsoft.com/typescript/announcing-typescript-5-5-rc/) — Typed JavaScript; 5.5 RC. · area: build-tooling
- [TEO](https://teodev.io/) — Schema-driven API framework. · area: web-frameworks
- [uuid](https://github.com/uuidjs/uuid) — UUID generation; v10 adds v6, v7, v8. · area: utilities
- [lambda-api](https://github.com/jeremydaly/lambda-api) — Serverless web framework; 1.1 released. · area: web-frameworks
- [merge-anything](https://github.com/mesqueeb/merge-anything) — Recursive merging; 6.0 released. · area: utilities
- [graphql-query-complexity](https://github.com/slicknode/graphql-query-complexity) — GraphQL query cost analysis. · area: security
- [unleash](https://github.com/Unleash/unleash) — Feature toggle service; 6.0 released. · area: devops-infra
- [CodeFlattener](https://github.com/bchr02/CodeFlattener) — Flattens code for LLM analysis. · area: ai-llm
- [c8](https://github.com/bcoe/c8) — Coverage reports; 10.0 released. · area: testing
- [youtubei.js](https://github.com/LuanRT/YouTube.js) — YouTube API client; 10.0 released. · area: http-networking
- [pnpm](https://github.com/pnpm/pnpm/releases/tag/v9.3.0) — Package manager; 9.3 released. · area: build-tooling
- [npm-package-json-lint](https://github.com/tclindner/npm-package-json-lint) — package.json linter; 8.0 released. · area: build-tooling
- [ottoman](https://github.com/couchbaselabs/node-ottoman) — Couchbase ODM; 2.5 adds transactions. · area: databases-orms
- [Electron](https://github.com/electron/electron/releases/tag/v31.0.0) — Desktop app framework; 31.0 released. · area: frontend-ui
- [expressots](https://github.com/expressots/expressots) — TypeScript framework; 2.12 released. · area: web-frameworks
- [rpc-websockets](https://github.com/elpheria/rpc-websockets) — JSON-RPC over WebSockets; 9.0 released. · area: http-networking
- [strong-soap](https://github.com/loopbackio/strong-soap) — SOAP driver; 4.1 released. · area: http-networking
- [Javet](https://github.com/caoccao/Javet) — V8 in Java; 3.1.3 released. · area: runtime

## Worth learning next

- Finding retained objects with heap snapshots and allocation timelines.
- UUIDv7 as a time-ordered database key.
- Protecting GraphQL APIs with depth and complexity limits.

## Source

- Issue on the web: https://nodeweekly.com/issues/535
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/190087889a4b5e42)
