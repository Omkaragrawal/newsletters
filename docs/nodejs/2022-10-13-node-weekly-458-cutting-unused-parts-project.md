---
title: "Node Weekly #458: ✂️ Cutting away the unused parts of your project"
source: "Node Weekly"
date: 2022-10-13
topic: nodejs
tags: [node-weekly, typescript, esm, authentication, cli-tools]
link: "https://nodeweekly.com/issues/458"
gmail_thread: "183d1e6e6423be8e"
---

## Summary

Knip arrives as a new tool for finding unused files, dependencies and exports in TypeScript projects, and njt offers quick jumps to an npm package's homepage, repo or issues. Node 16.18.0 LTS is mostly backports, Axel Rauschmayer explains how to write CommonJS exports that ESM can import by name, and a Smashing Magazine tutorial adds OTP two-factor auth with Twilio Verify. Tools include an IP lookup index, cRonstrue for readable cron expressions and a new SQLite ORM.

## Key takeaways

- Knip ("cut" in Dutch) reports unused files, dependencies and exports in TypeScript projects.
- To make CommonJS exports importable by name from ESM, write them in a form Node's static analysis (cjs-module-lexer) can detect, such as `exports.foo = ...`.
- Node 16.18.0 LTS has no headline features, mainly backported fixes.
- Twilio Verify can add one-time passcode 2FA to an Express password login.
- cRonstrue turns cron expressions into plain English with no dependencies.
- Observability can be added to Jest test runs to see where time and failures come from.

## Links

### Featured

- [njt](https://www.npmjs.com/package/njt) — Jumps to an npm package's homepage, repo, issues or cost estimate from the terminal, browser search or VS Code. (summary from the issue)
- [njt web version](https://njt.vercel.app/) — The browser version of njt. (summary from the issue)
- [njt GitHub repo](https://github.com/kachkaev/njt) — Source code for njt. (summary from the issue)
- [LaunchX for VS Code](https://marketplace.visualstudio.com/items?itemName=neibla.launchx) — VS Code extension that offers the same navigation. (summary from the issue)
- [Knip](https://github.com/webpro/knip) — Finds unused files, dependencies and exports in TypeScript projects. (summary from the issue)
- [Knip comparison chart](https://github.com/webpro/knip#comparison) — How Knip compares with similar tools. (summary from the issue)

### Articles

- [Node v16.18.0 (LTS) Released](https://nodejs.org/en/blog/release/v16.18.0/) — Mostly backported fixes and tweaks, with no headline changes. (summary from the issue)
- [How to Write CommonJS Exports That Can Be Name-Imported from ESM](https://2ality.com/2022/10/commonjs-named-exports.html) — Axel Rauschmayer clarifies how to make CommonJS exports importable by name from ES modules. (summary from the issue)
- [Adding Observability to Jest Tests](https://sprkl.dev/observability-jest-tests/) — Shows how to instrument Jest tests for more insight. (summary from the issue)
- [Node.js Authentication with Twilio Verify](https://www.smashingmagazine.com/2022/10/nodejs-authentication-twilio-verify/) — Builds an Express app that adds one-time passcode 2FA to password login with Twilio Verify. (summary from the issue)
- [Twilio Verify](https://www.twilio.com/verify) — The verification API used in the tutorial. (summary from the issue)

### Code and tools

- [IP Index](https://github.com/Umkus/ip-index) — A fast IP lookup service and library reporting blacklist status, VPN/hosting detection, geo and ASN info, updated daily. (summary from the issue)
- [cRonstrue](https://github.com/bradymholt/cronstrue) — Converts cron expressions into human-readable descriptions with no dependencies. (summary from the issue)
- [Whoiser](https://www.npmjs.com/package/whoiser) — A WHOIS client for domains, TLDs and IPs. (summary from the issue)
- [Print Ready](https://github.com/humanwhocodes/print-ready) — A CLI that renders HTML with Paged.js in Puppeteer and exports a PDF. (summary from the issue)
- [Check HTML Links](https://github.com/modernweb-dev/rocket/tree/main/packages/check-html-links) — Quickly finds broken links and references across hundreds of static HTML pages. (summary from the issue)
- [human-signals](https://github.com/ehmicky/human-signals) — Descriptive information about POSIX process signals such as SIGHUP and SIGINT. (summary from the issue)
- [Flyweight](https://github.com/thebinarysearchtree/flyweight) — An early-stage ORM for SQLite. (summary from the issue)

### Releases

- [AdminJS 6.4](https://github.com/SoftwareBrothers/adminjs) — Admin panel and UI for Node apps. (summary from the issue)
- [Faker 7.6](https://fakerjs.dev/) — Generates large amounts of fake data. (summary from the issue)
- [Middy 3.6](https://middy.js.org/) — Middleware engine for Node on AWS Lambda. (summary from the issue)
- [quagga2 1.7.5](https://github.com/ericblade/quagga2) — Barcode scanning for browser and Node. (summary from the issue)
- [node-jira-client 8.2](https://github.com/jira-node/node-jira-client) — A Node wrapper for Jira's REST API. (summary from the issue)
- [RedisSMQ 7.1.1](https://github.com/weyoss/redis-smq) — A high-performance message queue built on Redis. (summary from the issue)

## Packages and tools

- [njt](https://www.npmjs.com/package/njt) — Quick navigation to npm package resources. · area: cli-terminal
- [LaunchX](https://marketplace.visualstudio.com/items?itemName=neibla.launchx) — VS Code extension for jumping to package resources. · area: utilities
- [knip](https://github.com/webpro/knip) — Finds unused files, dependencies and exports. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; 16.18.0 LTS is a backport release. · area: runtime
- [jest](https://sprkl.dev/observability-jest-tests/) — Test framework instrumented for observability in the article. · area: testing
- [Twilio Verify](https://www.twilio.com/verify) — OTP and verification API. · area: security
- [ip-index](https://github.com/Umkus/ip-index) — IP lookup service and library. · area: http-networking
- [cronstrue](https://github.com/bradymholt/cronstrue) — Cron expressions to plain English. · area: utilities
- [whoiser](https://www.npmjs.com/package/whoiser) — WHOIS client. · area: http-networking
- [print-ready](https://github.com/humanwhocodes/print-ready) — HTML-to-PDF CLI using Paged.js and Puppeteer. · area: cli-terminal
- [check-html-links](https://github.com/modernweb-dev/rocket/tree/main/packages/check-html-links) — Broken link checker for static HTML. · area: testing
- [human-signals](https://github.com/ehmicky/human-signals) — Human-friendly process signal info. · area: utilities
- [flyweight](https://github.com/thebinarysearchtree/flyweight) — SQLite ORM. · area: databases-orms
- [adminjs](https://github.com/SoftwareBrothers/adminjs) — Admin panel; 6.4 released. · area: web-frameworks
- [@faker-js/faker](https://fakerjs.dev/) — Fake data generator; 7.6 released. · area: testing
- [middy](https://middy.js.org/) — Lambda middleware; 3.6 released. · area: devops-infra
- [quagga2](https://github.com/ericblade/quagga2) — Barcode scanning; 1.7.5 released. · area: utilities
- [jira-client](https://github.com/jira-node/node-jira-client) — Jira REST API wrapper; 8.2 released. · area: http-networking
- [redis-smq](https://github.com/weyoss/redis-smq) — Redis message queue; 7.1.1 released. · area: messaging-queues

## Worth learning next

- Running Knip in CI to keep dependencies and exports lean.
- CJS/ESM interop rules in Node and how cjs-module-lexer detects named exports.

## Source

- Issue on the web: https://nodeweekly.com/issues/458
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/183d1e6e6423be8e)
