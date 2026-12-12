---
title: "Node Weekly #430: A collection of proficient Node.js dev practices"
source: "Node Weekly"
date: 2022-03-24
topic: nodejs
tags: [node-weekly, architecture, supply-chain-security, security-releases, authorization]
link: "https://nodeweekly.com/issues/430"
gmail_thread: "17fbc9c3517d3786"
---

## Summary

Alex Kondov's Tao of Node collects opinionated design, architecture and best-practice advice for Node apps. Node 17.8.0 updated npm and Undici, security releases for Node 12 through 17 fixed a high-severity OpenSSL infinite-loop bug, and JFrog found hundreds of malicious packages posing under the @azure scope.

## Key takeaways

- Security releases for Node 12, 14, 16 and 17 fix an OpenSSL bug where parsing certain invalid certificates causes an infinite loop (a DoS risk); upgrade.
- JFrog found hundreds of malicious npm packages imitating the @azure scope to steal personal data; check scoped package names carefully.
- Node 17.8.0 upgrades npm and Undici and lets perf_hooks measure HTTP round-trip time.
- ARM servers such as AWS Graviton2 hold up well for Node workloads in a casual benchmark against Apple M1.
- Attribute-based access control scales better than simple role checks once authorization spans many microservices.
- dum is a Rust replacement for npm run and npx with faster startup.

## Links

- [Tao of Node: On Design, Architecture and Best Practices](https://alexkondov.com/tao-of-node/) — Opinionated but broadly useful guidance on structuring and building quality Node apps. (summary from the issue)
- [Node v17.8.0 (Current) Released](https://nodejs.org/en/blog/release/v17.8.0/) — Minor release upgrading npm and Undici and adding HTTP round-trip timing to perf_hooks. (summary from the issue)
- [Malicious npm Packages Targeting Azure Developers](https://jfrog.com/blog/large-scale-npm-attack-targets-azure-developers-with-malicious-packages/) — JFrog's report on hundreds of malicious packages mimicking the @azure scope to steal personal data. (summary from the issue)
- [Node.js Security Releases to Fix High Severity OpenSSL Bug](https://nodejs.org/en/blog/vulnerability/mar-2022-security-releases/) — Releases for Node 12, 14, 16 and 17 fixing an OpenSSL certificate-parsing infinite loop. (summary from the issue)

### Articles and talks

- [AWS Graviton2 vs Apple M1 for Node.js Performance](https://spacedoutandsmiling.com/blog/2021-12-27-nerdy-aws-graviton-vs-m1-vs-m1-pro-nodejsr-benchmarks) — Casual benchmark of Node on Graviton2 and M1 chips, making the case for ARM in production. (summary from the issue)
- [How to Manage Sessions using Passport, Redis, and MySQL](https://arctype.com/blog/node-session/) — Express app storing users in MySQL and sessions in Redis, tied together with Passport. (summary from the issue)
- [What's Really Going on Inside Your node_modules Folder: The Video](https://youtu.be/-uAX28hfZcc) — Feross Aboukhadijeh's half-hour talk on recent supply-chain attacks and how teams can protect themselves. (summary from the issue)
- [Authorization in a Microservices World](https://www.alexanderlolis.com/authorization-in-a-microservices-world) — Moves from simple authorization models to attribute-based access control, with an Express example. (summary from the issue)

### Code & Tools

- [Dum](https://github.com/egoist/dum) — npm script runner written in Rust that aims to replace npm run and npx with faster startup. (summary from the issue)
- [Video to Reels](https://github.com/diego3g/video-to-reels) — Uses FFmpeg, ImageMagick and zx to rotate, resize, filter and normalise videos for Instagram Reels. (summary from the issue)
- [Chrome Extension CLI](https://github.com/dutiyesh/chrome-extension-cli) — Node CLI for quickly scaffolding a Chrome extension. (summary from the issue)
- [Directus](https://github.com/directus/directus) — Open-source Node system that adds a dashboard and real-time GraphQL and REST APIs over SQL databases. (summary from the issue)
- [Chinese Random Name](https://github.com/XadillaX/chinese-random-name) — Package that generates random Chinese names. (summary from the issue)
- [graphql-request 4.2](https://github.com/prisma-labs/graphql-request) — Minimal GraphQL client library. (summary from the issue)
- [HyperExpress](https://github.com/kartikk221/hyper-express) — High-performance Node server built on uWebSockets.js. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 17.8.0 and OpenSSL security releases for 12, 14, 16 and 17. · area: runtime
- [undici](https://www.npmjs.com/package/undici) — HTTP/1.1 client updated in Node 17.8.0. · area: http-networking
- [passport](https://www.npmjs.com/package/passport) — Authentication middleware used for session handling. · area: security
- [express](https://www.npmjs.com/package/express) — Web framework used in the session and authorization examples. · area: web-frameworks
- [dum](https://github.com/egoist/dum) — Rust-based npm script runner. · area: build-tooling
- [video-to-reels](https://github.com/diego3g/video-to-reels) — Automated video editing for Instagram Reels. · area: utilities
- [zx](https://www.npmjs.com/package/zx) — Shell scripting with JavaScript, used by video-to-reels. · area: cli-terminal
- [chrome-extension-cli](https://github.com/dutiyesh/chrome-extension-cli) — Scaffolds Chrome extensions. · area: cli-terminal
- [directus](https://github.com/directus/directus) — Data platform adding REST and GraphQL APIs over SQL databases. · area: databases-orms
- [chinese-random-name](https://github.com/XadillaX/chinese-random-name) — Random Chinese name generator. · area: utilities
- [graphql-request](https://github.com/prisma-labs/graphql-request) — Minimal GraphQL client; 4.2 released. · area: http-networking
- [hyper-express](https://github.com/kartikk221/hyper-express) — High-performance server on uWebSockets.js. · area: web-frameworks

## Worth learning next

- Attribute-based access control and policy engines for microservices.
- Layered architecture and module boundaries in larger Node codebases.
- Spotting dependency confusion and typosquats in scoped packages.

## Source

- Issue on the web: https://nodeweekly.com/issues/430
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17fbc9c3517d3786)
