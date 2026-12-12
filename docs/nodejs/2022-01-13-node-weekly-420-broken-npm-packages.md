---
title: "Node Weekly #420: 📦 Broken packages"
source: "Node Weekly"
date: 2022-01-13
topic: nodejs
tags: [node-weekly, supply-chain-security, npm, security-releases, rust-addons]
link: "https://nodeweekly.com/issues/420"
gmail_thread: "17e545ebb8ec93da"
---

## Summary

The lead story is the colors.js and Faker.js sabotage, where the packages' own author pushed commits that broke or removed them, plus Russ Cox's argument for how npm's design let the damage spread so fast. Node also shipped security releases on every supported line, and NAPI-RS 2.0 made writing native addons in Rust easier.

## Key takeaways

- The author of colors.js and Faker.js deliberately broke both packages; anything installing the latest colors picked up the bad release at once.
- Russ Cox suggests npm adopt Go-style behaviour where installs prefer the oldest compatible version instead of the newest, which would slow the spread of a sabotaged release. Lockfiles and pinned versions are the practical defence today.
- January 10 security releases: Node 17.3.1, 16.13.2, 14.18.3 and 12.22.9 fix several vulnerabilities; upgrade all lines.
- NAPI-RS 2.0 adds a macro API for exposing Rust values to JavaScript and supports async functions in precompiled addons.
- AWS Lambda's Node 14 runtime now supports ES modules and top-level await, which helps cut cold-start initialisation.
- 0x 5.0 produces an interactive flamegraph of a Node process from one command.

## Links

- [JavaScript Developer Breaks Two Popular npm Packages](https://www.theregister.com/2022/01/10/npm_fakerjs_colorsjs/) — News report on the colors.js and Faker.js maintainer pushing commits that broke or removed his packages, and GitHub briefly suspending his account. (summary from the issue)
- [The January 10, 2022 Node.js Security Releases](https://nodejs.org/en/blog/vulnerability/jan-2022-security-releases/) — Node's security bulletin covering fixes in 17.3.1 and the LTS releases 16.13.2, 14.18.3 and 12.22.9. (summary from the issue)
- [What npm Should Do Today to Stop a New Colors Attack Tomorrow](https://research.swtch.com/npm-colors) — Russ Cox explains how npm's latest-version resolution let the sabotaged colors release reach CLI tools immediately and how Go's approach avoids that. (summary from the issue)
- [NAPI-RS 2.0: A Minimal Library for Building Node Addons in Rust](https://napi.rs/blog/announce-v2) — Announcement of NAPI-RS 2 with its macro API for defining JS values in Rust and async function support. (summary from the issue)
- [0x 5.0: Single-Command Flamegraph Profiling for Node](https://github.com/davidmarkclements/0x) — Repo for the profiler that runs a Node process and outputs an interactive flamegraph. (summary from the issue)
- [Using Node.js ES Modules and Top-Level await in AWS Lambda](https://aws.amazon.com/blogs/compute/using-node-js-es-modules-and-top-level-await-in-aws-lambda/) — AWS blog post on ES module support in the Lambda Node.js 14.x runtime and using top-level await there. (summary from the issue)
- [A Red Hat Flavored Review of Node.js in 2021](https://developers.redhat.com/articles/2022/01/10/nodejs-red-hat-2021-year-review#things_we_shipped) — Red Hat's Node team looks back at its 2021 work, including Node 17, its cheat sheets and serverless Node on OpenShift. (summary from the issue)
- [Ask HN: Where Are the Resources for Complex Architectures for Node.js?](https://news.ycombinator.com/item?id=29734398) — Hacker News discussion collecting resources on structuring large Node.js systems. (summary from the issue)

### Code & Tools

- [Robots Parser 3.0](https://github.com/samclarke/robots-parser) — Library that parses robots.txt so crawlers can check a site's rules before fetching. (summary from the issue)
- [Instauto](https://github.com/mifi/instauto) — Puppeteer-based library for automating Instagram actions. (summary from the issue)
- [fast-json-stringify 3.0](https://github.com/fastify/fast-json-stringify) — Fastify's schema-based serializer that aims to beat JSON.stringify() on speed. (summary from the issue)
- [Jasmine 4.0 release notes](https://github.com/jasmine/jasmine/blob/main/release_notes/4.0.0.md) — Jasmine 4 drops Internet Explorer and old Node versions and changes some behaviour. (summary from the issue)
- [Upgrading to Jasmine 4.0](https://jasmine.github.io/tutorials/upgrading_to_Jasmine_4.0) — The migration guide for moving test suites to Jasmine 4. (summary from the issue)
- [active-win 7.7.0](https://github.com/sindresorhus/active-win) — Library that returns the active window's title, size and position, now native on Apple Silicon. (summary from the issue)
- [public-ip 5.0](https://github.com/sindresorhus/public-ip) — Finds your public IP via DNS and HTTPS services; v5 is a pure ES module. (summary from the issue)
- [MongoDB Node.js Driver v4.3.0](https://github.com/mongodb/node-mongodb-native/releases/tag/v4.3.0) — Driver release adding SOCKS5 proxy support, key auto-completion and TypeScript hints for nested documents. (summary from the issue)
- [TypeScript Express Starter 7.0](https://github.com/ljlm0402/typescript-express-starter) — Generator for REST API boilerplate using PM2, SWC and Docker, with optional ORM templates. (summary from the issue)
- [SuperTest 6.2](https://github.com/visionmedia/supertest) — Fluent assertion library for testing Node HTTP servers. (summary from the issue)

## Packages and tools

- [colors](https://www.npmjs.com/package/colors) — Terminal colouring library whose author shipped a deliberately broken release. · area: cli-terminal
- [faker](https://www.npmjs.com/package/faker) — Fake data generator that its author wiped out in the same protest. · area: testing
- [Node.js](https://nodejs.org/) — Runtime; security releases 17.3.1, 16.13.2, 14.18.3 and 12.22.9. · area: runtime
- [NAPI-RS](https://napi.rs/) — Framework for building Node addons in Rust; 2.0 adds a macro API and async functions. · area: build-tooling
- [0x](https://github.com/davidmarkclements/0x) — Flamegraph profiler for Node; 5.0 released. · area: observability
- [robots-parser](https://github.com/samclarke/robots-parser) — robots.txt parser; 3.0 released. · area: utilities
- [instauto](https://github.com/mifi/instauto) — Instagram automation library built on Puppeteer. · area: utilities
- [Puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome automation library that Instauto builds on. · area: testing
- [fast-json-stringify](https://github.com/fastify/fast-json-stringify) — Schema-based JSON serializer; 3.0 released. · area: utilities
- [jasmine](https://github.com/jasmine/jasmine) — Test framework for browsers and Node; 4.0 drops IE and old Node. · area: testing
- [active-win](https://github.com/sindresorhus/active-win) — Gets metadata on the active window; 7.7.0 runs natively on Apple Silicon. · area: utilities
- [public-ip](https://github.com/sindresorhus/public-ip) — Gets your public IP address; 5.0 is ESM only. · area: http-networking
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 4.3.0 adds SOCKS5 and better TypeScript types. · area: databases-orms
- [typescript-express-starter](https://github.com/ljlm0402/typescript-express-starter) — Express + TypeScript boilerplate generator; 7.0 released. · area: web-frameworks
- [supertest](https://github.com/visionmedia/supertest) — HTTP server testing library; 6.2 released. · area: testing

## Worth learning next

- How npm version resolution and lockfiles limit the blast radius of a sabotaged dependency.
- Writing a small Rust addon with NAPI-RS and comparing it with N-API in C++.
- Reading flamegraphs from 0x to find hot paths in a Node service.

## Source

- Issue on the web: https://nodeweekly.com/issues/420
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17e545ebb8ec93da)
