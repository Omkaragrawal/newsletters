---
title: "Node Weekly #452: The ins and outs of 'bin' scripts"
source: "Node Weekly"
date: 2022-09-01
topic: nodejs
tags: [node-weekly, benchmarking, fuzzing, grpc, dependencies]
link: "https://nodeweekly.com/issues/452"
gmail_thread: "182f9b5e8b411512"
---

## Summary

Tinybench arrives as a tiny, dependency-free benchmarking library, and Axel Rauschmayer explains how package.json `bin` scripts are installed and run. Code Intelligence releases Jazzer.js for in-process fuzzing of Node code, Heroku announces it will drop its free plans in November, and other pieces cover minimizing dependencies, a secure gRPC API and a proof of concept that abuses the Node inspector.

## Key takeaways

- Tinybench uses the most precise timer available (such as `process.hrtime`) and reports a range of statistics with no dependencies.
- package.json `bin` entries can be installed globally or locally, and the two routes behave differently; Axel's post compares them.
- Jazzer.js is a libFuzzer-based fuzzer that steers inputs towards newly reached code paths in Node apps.
- Heroku's free plans end in November 2022; a community list collects free alternatives.
- Fewer npm dependencies reduce supply-chain risk and node_modules bloat.
- jscythe shows the Node inspector can be used to run arbitrary code in Node, Electron or V8 processes even with debugging off.

## Links

### Top stories

- [Tinybench](https://github.com/tinylibs/tinybench) — A dependency-free benchmarking library that uses the best available timer and returns a range of stats. (summary from the issue)
- [Installing and Running bin Scripts](https://2ality.com/2022/08/installing-nodejs-bin-scripts.html) — Dr. Axel Rauschmayer explains package.json `bin` entries and compares the two ways packages install them. (summary from the issue)
- [Jazzer.js: In-Process Fuzzing for Node Apps](https://www.code-intelligence.com/blog/jazzer.js) — Introduces a libFuzzer-based fuzzer that detects newly reached code paths and adjusts inputs to dig deeper. (summary from the issue)
- [Jazzer.js GitHub repo](https://github.com/CodeIntelligenceTesting/jazzer.js) — Source code for Jazzer.js. (summary from the issue)
- [Jazzer](https://github.com/CodeIntelligenceTesting/jazzer) — The JVM fuzzer that inspired Jazzer.js. (summary from the issue)
- [Heroku's Next Chapter](https://blog.heroku.com/next-chapter) — Heroku's roadmap, which ends its free plans in November. (summary from the issue)
- [Free Heroku alternatives](https://github.com/DmitryScaletta/free-heroku-alternatives) — A community list of hosts with free tiers. (summary from the issue)
- [Four Ways to Minimize Your Dependencies](https://blog.appsignal.com/2022/08/31/4-ways-to-minimize-your-dependencies-in-nodejs.html) — Dmitry Kudryavtsev's ideas for keeping npm dependencies lean, motivated by supply-chain risk and bloat. (summary from the issue)
- [Building a Secure API with gRPC and Node](https://snyk.io/blog/building-a-secure-api-with-grpc/) — Walks through two Node apps talking over gRPC, which uses HTTP/2 and protocol buffers. (summary from the issue)
- [Making a Twitter Bot in the Year 2022 with Node.js](https://cmdcolin.github.io/posts/2022-08-26-twitterbot) — Colin Diesh's notes on building a Twitter bot in Node. (summary from the issue)

### Code and tools

- [jscythe](https://github.com/evilsocket/jscythe) — A proof of concept that misuses the Node inspector to run arbitrary JavaScript in Node, Electron or V8 processes even when debugging is disabled. (summary from the issue)
- [TestCafe v2.0.0](https://testcafe.io/404018/release-notes/framework/2022-8-31-testcafe-v2-0-0-released) — The end-to-end testing tool's first release with breaking changes, so read the notes carefully. (summary from the issue)
- [Uncino](https://github.com/riktar/uncino) — A small WordPress-style hooks system (not React hooks). (summary from the issue)

### Releases

- [Dynamoose 3.0](https://github.com/dynamoose/dynamoose/releases/tag/v3.0.0) — DynamoDB modelling tool, now on AWS SDK v3. (summary from the issue)
- [Mercurius 10.5](https://github.com/mercurius-js/mercurius) — GraphQL server implementation for Fastify. (summary from the issue)
- [graphql-request 5.0](https://github.com/prisma-labs/graphql-request) — A minimal GraphQL client. (summary from the issue)
- [Clinic.js 12.0](https://github.com/clinicjs/node-clinic) — A Node performance profiling suite. (summary from the issue)
- [fastest-validator 1.15](https://github.com/icebob/fastest-validator) — A fast data validation library. (summary from the issue)
- [env-var 7.2](https://github.com/evanshortiss/env-var) — Verifies and sanitises environment variables. (summary from the issue)
- [grammY 1.11](https://github.com/grammyjs/grammY) — A Telegram bot framework. (summary from the issue)
- [Faker 7.5](https://github.com/faker-js/faker) — Generates large amounts of fake data. (summary from the issue)
- [Prisma 4.3](https://github.com/prisma/prisma/releases/tag/4.3.0) — The ORM for Node and TypeScript. (summary from the issue)
- [Middy 3.3](https://github.com/middyjs/middy) — A middleware engine for AWS Lambda. (summary from the issue)

## Packages and tools

- [tinybench](https://github.com/tinylibs/tinybench) — Tiny, dependency-free benchmarking library. · area: testing
- [jazzer.js](https://github.com/CodeIntelligenceTesting/jazzer.js) — libFuzzer-based in-process fuzzer for Node. · area: security
- [Heroku](https://blog.heroku.com/next-chapter) — App hosting platform ending free plans in November 2022. · area: devops-infra
- [gRPC](https://snyk.io/blog/building-a-secure-api-with-grpc/) — HTTP/2 and protobuf RPC framework used between Node services. · area: http-networking
- [jscythe](https://github.com/evilsocket/jscythe) — Proof of concept abusing the Node inspector to inject code. · area: security
- [TestCafe](https://testcafe.io/404018/release-notes/framework/2022-8-31-testcafe-v2-0-0-released) — End-to-end testing tool; 2.0.0 has breaking changes. · area: testing
- [uncino](https://github.com/riktar/uncino) — WordPress-style hooks system. · area: utilities
- [dynamoose](https://github.com/dynamoose/dynamoose) — DynamoDB modelling tool; 3.0 moves to AWS SDK v3. · area: databases-orms
- [mercurius](https://github.com/mercurius-js/mercurius) — GraphQL adapter for Fastify; 10.5 released. · area: web-frameworks
- [graphql-request](https://github.com/prisma-labs/graphql-request) — Minimal GraphQL client; 5.0 released. · area: http-networking
- [clinic](https://github.com/clinicjs/node-clinic) — Node performance profiling suite; 12.0 released. · area: observability
- [fastest-validator](https://github.com/icebob/fastest-validator) — Fast data validator; 1.15 released. · area: data-validation
- [env-var](https://github.com/evanshortiss/env-var) — Environment variable validation; 7.2 released. · area: data-validation
- [grammy](https://github.com/grammyjs/grammY) — Telegram bot framework; 1.11 released. · area: utilities
- [@faker-js/faker](https://github.com/faker-js/faker) — Fake data generator; 7.5 released. · area: testing
- [prisma](https://github.com/prisma/prisma) — ORM; 4.3 released. · area: databases-orms
- [middy](https://github.com/middyjs/middy) — AWS Lambda middleware engine; 3.3 released. · area: devops-infra

## Worth learning next

- Fuzz testing parsers and input handlers in Node services with Jazzer.js.
- Securing the Node inspector port in production containers.

## Source

- Issue on the web: https://nodeweekly.com/issues/452
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/182f9b5e8b411512)
