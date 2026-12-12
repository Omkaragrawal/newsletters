---
title: "Node Weekly #556: Using Node to get ChatGPT on the phone"
source: "Node Weekly"
date: 2024-11-19
topic: nodejs
tags: [node-weekly, aws-lambda, serverless, llm, nodejs-releases, testing]
link: "https://nodeweekly.com/issues/556"
gmail_thread: "1934511324f1f711"
---

## Summary

AWS Lambda turned ten, and Jeff Barr looks back at how it popularised serverless with Node 0.10 as its first runtime; Val Town pitches itself as runnable gists for TypeScript functions. Node v18.20.5 updates dependencies and marks import attributes and JSON modules stable as Node 18 heads to end of life in May 2025, and a demo wires Twilio, AssemblyAI and GPT-4 together so you can phone ChatGPT. Articles cover running an old Node project, Fraction.js, fast file reads, flaky Playwright tests and typing `process.env`; tools include Discordeno 19, svgtofont, wacat and node-oracledb 6.7.

## Key takeaways

- Lambda's first and only runtime for a year was Node 0.10, which shaped Node's role in the cloud.
- Node 18 is in maintenance LTS until May 2025; 18.20.5 marks import attributes and JSON modules as stable.
- A phone-call assistant needs three parts: telephony (Twilio), real-time speech-to-text (AssemblyAI) and an LLM (GPT-4).
- Old Node projects that haven't been deployed for years break in many ways at once: old Node versions, dead dependencies and native builds.
- Matt Pocock shows how to strongly type `process.env` in TypeScript.
- node-oracledb 6.7 adds OpenTelemetry support; node-pg-migrate 7.8 adds table partitioning.

## Links

- [AWS Lambda Turns Ten: Looking Back and Looking Ahead](https://aws.amazon.com/blogs/aws/aws-lambda-turns-ten-the-first-decade-of-serverless-innovation/) — Jeff Barr on Lambda's first decade; Node 0.10 was its first runtime. (summary from the issue)
- [Val Town](https://www.val.town/) — A social platform for writing small TypeScript functions that run in V8 isolates and can be scheduled or served over HTTP. (summary from the issue)
- [Node v18.20.5 (LTS) Released](https://nodejs.org/en/blog/release/v18.20.5) — Updates key dependencies and marks import attributes and JSON modules stable. (summary from the issue)
- [Talk to ChatGPT via a Phone Call](https://www.assemblyai.com/blog/talk-to-chatgpt-on-a-phone-call/) — A Node demo combining Twilio, AssemblyAI and GPT-4 to talk to ChatGPT over the phone. (summary from the issue)
- [npmpackage.info](https://npmpackage.info/) — A single-page dashboard of quality scores, commits, issues, releases and bundle size for any npm package. (summary from the issue)

### Articles

- [The Tragedy of Running an Old Node Project](https://abdisalan.com/posts/tragedy-running-old-node-project) — The problems that pile up when you revive an app untouched for years. (summary from the issue)
- [Precise Decimal Math in JavaScript with Fraction.js](https://www.trevorlasn.com/blog/fraction-numbers-in-javascript) — Exact arithmetic with Fraction.js. (summary from the issue)
- [How to Read Files Quickly in JavaScript](https://lemire.me/blog/2024/03/12/how-to-read-files-quickly-in-javascript/) — Daniel Lemire compares file reading approaches in Node and Bun. (summary from the issue)
- [How to Avoid Flaky Tests in Playwright](https://semaphoreci.com/blog/flaky-tests-playwright) — Semaphore on making Playwright tests reliable. (summary from the issue)
- [How to Strongly Type `process.env`](https://www.totaltypescript.com/how-to-strongly-type-process-env) — Matt Pocock's approach to typing environment variables. (summary from the issue)

### Code and tools

- [Discordeno v19](https://discordeno.js.org/) — A Discord API library for building bots; v19 has breaking changes. (summary from the issue)
- [Discordeno v19 release](https://github.com/discordeno/discordeno/releases/tag/19.0.0) — Release notes. (summary from the issue)
- [Discordeno GitHub repo](https://github.com/discordeno/discordeno) — Source for Discordeno. (summary from the issue)
- [SVG To Font 6.1](https://wangchujiang.com/svgtofont/) — CLI and library converting SVG icons to WOFF2, WOFF, EOT, TTF and SVG fonts. (summary from the issue)
- [SVG To Font demo](https://wangchujiang.com/svgtofont/example/font-class.html) — An example of generated icon fonts. (summary from the issue)
- [wacat 1.2](https://github.com/mikesmallhelp/wacat) — Tests a web app with random "cat on the keyboard" clicks and form input, now using an LLM to spot error states. (summary from the issue)
- [Node-OracleDB 6.7](https://medium.com/@sharad-chandran/node-oracledb-6-7-brings-more-flexibility-and-power-to-oracle-database-apps-a3c315738864) — Oracle's driver adds OpenTelemetry support and settable session attributes. (summary from the issue)

### Releases

- [Javet 4.1](https://github.com/caoccao/Javet) — Node and V8 in Java, now on Node 22.11.0 with Float16 support. (summary from the issue)
- [node-pg-migrate 7.8](https://github.com/salsita/node-pg-migrate) — Postgres migrations from Node, now with table partitioning. (summary from the issue)
- [node-pg-migrate partitioning PR](https://github.com/salsita/node-pg-migrate/pull/1295) — The pull request adding partitioning support. (summary from the issue)
- [BullMQ 5.27](https://github.com/taskforcesh/bullmq) — Redis-based distributed queue. (summary from the issue)
- [Verdaccio 6.0.2](https://github.com/verdaccio/verdaccio) — Lightweight private npm registry. (summary from the issue)
- [airtap 5.0](https://github.com/airtap/airtap) — Run TAP unit tests in many browsers. (summary from the issue)
- [ESLint v9.15.0](https://eslint.org/blog/2024/11/eslint-v9.15.0-released/) — ESLint release announcement. (summary from the issue)
- [DBngin](https://dbngin.com/) — A simple UI to run several versions of Postgres, MySQL and Redis on Mac and Windows. (summary from the issue)

## Packages and tools

- [AWS Lambda](https://aws.amazon.com/blogs/aws/aws-lambda-turns-ten-the-first-decade-of-serverless-innovation/) — Serverless functions; turns ten. · area: devops-infra
- [Val Town](https://www.val.town/) — Platform for small deployable TypeScript functions. · area: devops-infra
- [Node.js](https://nodejs.org/en/blog/release/v18.20.5) — Runtime; 18.20.5 LTS stabilizes import attributes. · area: runtime
- [twilio](https://www.npmjs.com/package/twilio) — Telephony API client used in the phone demo. · area: http-networking
- [assemblyai](https://www.npmjs.com/package/assemblyai) — Speech-to-text SDK used in the demo. · area: ai-llm
- [npmpackage.info](https://npmpackage.info/) — npm package dashboard. · area: utilities
- [fraction.js](https://www.npmjs.com/package/fraction.js) — Rational number arithmetic. · area: utilities
- [playwright](https://www.npmjs.com/package/playwright) — Browser testing. · area: testing
- [discordeno](https://github.com/discordeno/discordeno) — Discord bot library; v19 released. · area: utilities
- [svgtofont](https://wangchujiang.com/svgtofont/) — SVG icons to fonts; 6.1 released. · area: frontend-ui
- [wacat](https://github.com/mikesmallhelp/wacat) — Chaos testing for web apps with LLM help. · area: testing
- [oracledb](https://medium.com/@sharad-chandran/node-oracledb-6-7-brings-more-flexibility-and-power-to-oracle-database-apps-a3c315738864) — Oracle driver; 6.7 adds OpenTelemetry. · area: databases-orms
- [Javet](https://github.com/caoccao/Javet) — Node in Java; 4.1 released. · area: runtime
- [node-pg-migrate](https://github.com/salsita/node-pg-migrate) — Postgres migrations; 7.8 adds partitioning. · area: databases-orms
- [bullmq](https://github.com/taskforcesh/bullmq) — Redis queue; 5.27 released. · area: messaging-queues
- [verdaccio](https://github.com/verdaccio/verdaccio) — Private npm registry; 6.0.2 released. · area: build-tooling
- [airtap](https://github.com/airtap/airtap) — Browser test runner; 5.0 released. · area: testing
- [ESLint](https://eslint.org/blog/2024/11/eslint-v9.15.0-released/) — Linter; 9.15.0 released. · area: build-tooling
- [DBngin](https://dbngin.com/) — Local database manager. · area: databases-orms

## Worth learning next

- Building a voice agent with streaming speech-to-text and an LLM from a Node backend.
- Validating environment variables at startup with Zod and typing `process.env`.
- Postgres table partitioning and running it through migrations.

## Source

- Issue on the web: https://nodeweekly.com/issues/556
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1934511324f1f711)
