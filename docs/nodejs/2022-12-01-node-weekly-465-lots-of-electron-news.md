---
title: "Node Weekly #465: Lots of Electron news"
source: "Node Weekly"
date: 2022-12-01
topic: nodejs
tags: [node-weekly, electron, nodejs-releases, aws-lambda, sandboxing]
link: "https://nodeweekly.com/issues/465"
gmail_thread: "184cea5870ae6cd4"
---

## Summary

Electron 22 moves to Chromium 108 and Node 16.17.1, adds the UtilityProcess API and is the last release to support Windows 7, 8 and 8.1, while Electron Forge 6 is a rewritten packaging tool. Node 19.2.0 brings a faster UTF-8 encoding path and early work toward the Web File API, and Advent of Code 2022 starts. Articles and tools cover a CI/CD pipeline to AWS with CodeBuild and CodeDeploy, XML parsing, the vm2 sandbox and AWS Lambda Powertools for TypeScript.

## Key takeaways

- Electron 22 is the last version supporting Windows 7, 8 and 8.1; support ends in Electron 23.
- Electron 22's UtilityProcess API runs Node child processes managed from the main process.
- Node 19.2.0 updates time zone data, bumps V8, speeds up UTF-8 encoding and starts on the Web File API.
- Rafael Gonzaga joined the Node.js Technical Steering Committee.
- vm2 sandboxes untrusted code on top of Node's vm module with timeouts and module restrictions.
- AWS Lambda Powertools for TypeScript adds tracing, structured logging and custom metrics to Lambda functions.

## Links

### Top stories

- [Advent of Code 2022](https://adventofcode.com/) — The yearly series of 25 daily programming puzzles, now in its eighth year. (summary from the issue)
- [r/adventofcode](https://www.reddit.com/r/adventofcode/) — The subreddit where people share and discuss solutions. (summary from the issue)
- [Node v19.2.0 (Current) Released](https://nodejs.org/en/blog/release/v19.2.0/) — A minor release with time zone updates, a V8 bump, a faster UTF-8 encoding path and early steps toward the Web File API. (summary from the issue)
- [UTF-8 encoding microbenchmarks](https://github.com/nodejs/node/pull/45412#issuecomment-1310817335) — Benchmark results for the faster encoding path. (summary from the issue)
- [File API (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/File_API) — The web API Node is starting to support. (summary from the issue)
- [File API example benchmark](https://github.com/nodejs/node/blob/6c56c9722b25829a452b6e5217e31eaba16ae72a/benchmark/blob/file.js) — Example usage code from Node's benchmark suite. (summary from the issue)

### Electron

- [Electron 22.0](https://www.electronjs.org/blog/electron-22-0) — Moves to Chromium 108 and Node 16.17.1 and adds the UtilityProcess API. (summary from the issue)
- [UtilityProcess API](https://www.electronjs.org/blog/electron-22-0#utilityprocess-api-36089) — The new API for spawning Node child processes from Electron's main process. (summary from the issue)
- [Windows 7 to 8.1 deprecation notice](https://www.electronjs.org/blog/windows-7-to-8-1-deprecation-notice) — Support ends in Electron 23; v22 is the last for Windows below 10. (summary from the issue)
- [Electron Forge 6](https://www.electronjs.org/blog/forge-v6-release) — A rewritten official tool for packaging and distributing Electron apps. (summary from the issue)
- [A Quiet Place](https://www.electronjs.org/blog/a-quiet-place-22) — The Electron project pauses in December to recharge. (summary from the issue)

### In brief

- [Rafael Gonzaga joins the Node.js TSC](https://twitter.com/_rafaelgss/status/1597988255923810305) — Rafael Gonzaga of NearForm and Fastify joins the Technical Steering Committee. (summary from the issue)
- [State of JavaScript 2022 survey](https://survey.devographics.com/survey/state-of-js/2022) — The annual survey is open with no sign-up required. (summary from the issue)

### Articles

- [Deploying Node Apps to AWS: Building an Automated CI/CD Pipeline](https://rrawat.com/blog/deploy-nodejs-on-aws-cicd) — A tidy pipeline using CodeBuild and CodeDeploy triggered by git pushes. (summary from the issue)
- [A Beginner's Guide to Parsing (and Creating) XML with Node](https://geshan.com.np/blog/2022/11/nodejs-xml-parser/) — Walkthrough of reading and writing XML in Node. (summary from the issue)

### Code and tools

- [vm2](https://github.com/patriksimek/vm2) — A locked-down sandbox on Node's vm module, with timeouts and module access limits, for untrusted code. (summary from the issue)
- [EventEmitter3 5.0](https://github.com/primus/eventemitter3) — A fast event emitter API-compatible with Node's own. (summary from the issue)
- [Node events docs](https://nodejs.org/api/events.html) — Node's built-in EventEmitter, which EventEmitter3 mirrors. (summary from the issue)
- [gql-query-builder](https://github.com/atulmy/gql-query-builder) — Builds GraphQL queries from plain JavaScript objects. (summary from the issue)
- [Discord.js 14.7](https://github.com/discordjs/discord.js) — Library for building Discord bots and tools. (summary from the issue)
- [Discord](https://discordapp.com/) — The chat platform the library targets. (summary from the issue)
- [AWS Lambda Powertools for TypeScript](https://github.com/awslabs/aws-lambda-powertools-typescript) — Lambda utilities for tracing, structured logging and custom metrics. (summary from the issue)

### Releases

- [Restify 10.0](https://github.com/restify/node-restify) — Middleware-oriented REST API framework. (summary from the issue)
- [Bee Queue 1.5](https://github.com/bee-queue/bee-queue) — Redis-backed job and task queue. (summary from the issue)
- [oclif 3.3](https://github.com/oclif/oclif) — Salesforce's CLI framework. (summary from the issue)
- [AdminJS 6.7](https://adminjs.co/) — Admin panel for Node apps. (summary from the issue)
- [Foal 3.1](https://github.com/FoalTS/foal) — Full-featured Node framework. (summary from the issue)
- [Light My Request 5.7](https://github.com/fastify/light-my-request) — Fake HTTP request and response injection. (summary from the issue)
- [Slonik 33.0.4](https://github.com/gajus/slonik) — Type-safe Postgres client. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 19.2.0 speeds up UTF-8 encoding and starts the File API. · area: runtime
- [electron](https://www.electronjs.org/blog/electron-22-0) — Desktop framework; 22 adds UtilityProcess, last to support pre-10 Windows. · area: frontend-ui
- [Electron Forge](https://www.electronjs.org/blog/forge-v6-release) — Electron packaging and distribution; 6 is a rewrite. · area: build-tooling
- [AWS CodeBuild](https://rrawat.com/blog/deploy-nodejs-on-aws-cicd) — Build service used with CodeDeploy for Node CI/CD. · area: devops-infra
- [vm2](https://github.com/patriksimek/vm2) — Sandbox for untrusted code. · area: security
- [eventemitter3](https://github.com/primus/eventemitter3) — Fast event emitter; 5.0 released. · area: utilities
- [gql-query-builder](https://github.com/atulmy/gql-query-builder) — GraphQL query builder. · area: http-networking
- [discord.js](https://github.com/discordjs/discord.js) — Discord API library; 14.7 released. · area: utilities
- [Powertools for AWS Lambda (TypeScript)](https://github.com/awslabs/aws-lambda-powertools-typescript) — Tracing, logging and metrics for Lambda. · area: observability
- [restify](https://github.com/restify/node-restify) — REST framework; 10.0 released. · area: web-frameworks
- [bee-queue](https://github.com/bee-queue/bee-queue) — Redis job queue; 1.5 released. · area: messaging-queues
- [oclif](https://github.com/oclif/oclif) — CLI framework; 3.3 released. · area: cli-terminal
- [adminjs](https://adminjs.co/) — Admin panel; 6.7 released. · area: web-frameworks
- [foal](https://github.com/FoalTS/foal) — Node framework; 3.1 released. · area: web-frameworks
- [light-my-request](https://github.com/fastify/light-my-request) — HTTP injection for tests; 5.7 released. · area: testing
- [slonik](https://github.com/gajus/slonik) — Postgres client; 33.0.4 released. · area: databases-orms

## Worth learning next

- Structured logging and metrics in Lambda with Powertools.
- Risks of running untrusted code in-process and safer isolation options.

## Source

- Issue on the web: https://nodeweekly.com/issues/465
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/184cea5870ae6cd4)
