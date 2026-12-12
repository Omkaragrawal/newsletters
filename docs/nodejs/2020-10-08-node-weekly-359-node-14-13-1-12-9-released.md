---
title: "Node Weekly #359: Node 14.13.1 and 12.9.0 released"
source: "Node Weekly"
date: 2020-10-08
topic: nodejs
tags: [node-weekly, nodejs-releases, supply-chain-security, typescript, testing]
link: "https://nodeweekly.com/issues/359"
gmail_thread: "175095f47996cd63"
---

## Summary

A light week for tutorials, so the issue features what it found and expands its tools section. Node 14.13.1 makes the recursive option of `fs.rmdir` stable, and Node 12.19.0 backports N-API 7, `crypto.randomInt` and package.json "imports". Articles cover async generators with WebSockets, GraphQL on AWS with CDK, type safety across TypeScript ORMs and whether a web of trust could secure npm, with tools such as Nock, Camaro and the Hazelcast client 4.0.

## Key takeaways

- The subject line says 12.9.0 but the release covered is Node 12.19.0, which adds N-API 7, `crypto.randomInt` and the "imports" field.
- In Node 14.13.1, `fs.rmdir(path, { recursive: true })` is no longer experimental.
- Async generators (available since Node 10) can simplify WebSocket message handling.
- Prisma compares type safety across eight TypeScript ORMs, with an admitted bias.
- A web of trust for npm is floated as a defence against malicious packages.
- Nock mocks outbound HTTP so code that calls third-party services can be tested in isolation.

## Links

- [Node v14.13.1 (Current) Released](https://nodejs.org/en/blog/release/v14.13.1/) — Routine fixes and the recursive `fs.rmdir` option made stable. (summary from the issue)
- [Node 12.19.0](https://nodejs.org/en/blog/release/v12.19.0/) — LTS release adding N-API 7, `crypto.randomInt` and package.json "imports". (summary from the issue)
- [Async Generator Functions and WebSockets in Node](http://thecodebarbarian.com/async-generator-functions-and-websockets-in-node-js.html) — Valeri Karpov uses async generators to simplify WebSocket code. (summary from the issue)
- [Building Scalable GraphQL APIs on AWS with CDK, TypeScript, AppSync, DynamoDB, and Lambda](https://aws.amazon.com/blogs/mobile/building-scalable-graphql-apis-on-aws-with-cdk-and-aws-appsync/) — Nader Dabit builds a real-time GraphQL API from AppSync and other AWS services. (summary from the issue)
- [Comparing the Type Safety of 8 TypeScript ORMs and Database Libraries](https://www.prisma.io/dataguide/database-tools/evaluating-type-safety-in-the-top-8-typescript-orms) — Prisma's comparison of type safety in TypeScript data libraries. (summary from the issue)
- [Could a Web of Trust for npm Work?](https://www.btao.org/2020/10/02/npm-trust.html) — Asks whether trust networks could protect package registries from malicious code. (summary from the issue)

### Quick Bytes

- [Dockerize your development environment for Node.js](https://klamser.dev/dockerize-your-development-environment-for-nodejs) — Guide to containerising a Node dev environment. (summary from the issue)
- [A billboard written in JavaScript](https://i.imgur.com/Qq9EoAQ.jpeg) — Photo of a Santa Clara County billboard written as JavaScript. (summary from the issue)

### Tools, Resources and Libraries

- [meta-fetcher](https://github.com/RocktimSaikia/meta-fetcher) — Fetches a URL's title, OpenGraph data and favicons as JSON. (summary from the issue)
- [Hazelcast Node.js Client 4.0 Released](https://hazelcast.com/blog/hazelcast-node-js-client-4-0-is-released/) — Modernised Node client for the Hazelcast in-memory data grid. (summary from the issue)
- [Camaro](https://github.com/tuananh/camaro) — Fast XML-to-JSON converter built on the pugixml C++ parser. (summary from the issue)
- [Nock](https://github.com/nock/nock) — HTTP mocking and expectations library for testing. (summary from the issue)
- [consistent-shading](https://github.com/ugudango/consistent-shading#readme) — Library for applying luminance highlights and shadows to colours. (summary from the issue)
- [Spotify-api.js](https://github.com/spotify-api/spotify-api.js) — Unofficial Node wrapper for the Spotify API. (summary from the issue)

### Golden Oldie of the Week

- [Node Multithreading: What Are Worker Threads & Why Do They Matter?](https://blog.logrocket.com/node-js-multithreading-what-are-worker-threads-and-why-do-they-matter-48ab102f8b10/) — Explains the `worker_threads` module, on by default since Node 11.7. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 14.13.1 and 12.19.0 released. · area: runtime
- [aws-cdk](https://www.npmjs.com/package/aws-cdk) — AWS Cloud Development Kit CLI used to define the GraphQL stack. · area: devops-infra
- [meta-fetcher](https://github.com/RocktimSaikia/meta-fetcher) — URL metadata scraper. · area: http-networking
- [node-fetch](https://www.npmjs.com/package/node-fetch) — Fetch implementation used by meta-fetcher. · area: http-networking
- [hazelcast-client](https://www.npmjs.com/package/hazelcast-client) — Hazelcast in-memory data grid client; 4.0 released. · area: databases-orms
- [camaro](https://github.com/tuananh/camaro) — XML to JSON converter. · area: utilities
- [nock](https://github.com/nock/nock) — HTTP mocking for tests. · area: testing
- [consistent-shading](https://github.com/ugudango/consistent-shading) — Colour shading library. · area: frontend-ui
- [spotify-api.js](https://github.com/spotify-api/spotify-api.js) — Spotify API wrapper. · area: utilities
- [spotify-web-api-node](https://www.npmjs.com/package/spotify-web-api-node) — Longer-established Spotify API client. · area: utilities

## Worth learning next

- Package signing and trust models for npm supply-chain security.
- Using worker_threads for CPU-heavy tasks without blocking the event loop.

## Source

- Issue on the web: https://nodeweekly.com/issues/359
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/175095f47996cd63)
