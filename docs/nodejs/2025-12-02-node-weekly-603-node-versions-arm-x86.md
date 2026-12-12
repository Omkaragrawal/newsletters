---
title: "Node Weekly #603: Comparing performance across Node versions and ARM vs x86"
source: "Node Weekly"
date: 2025-12-02
topic: nodejs
tags: [node-weekly, aws-lambda, performance, benchmarking, express, kubernetes]
link: "https://nodeweekly.com/issues/603"
gmail_thread: "19ae074ad4dd286a"
---

## Summary

A benchmark of AWS Lambda across runtimes finds Node 22 slightly faster than Node 20 and arm64 faster than x86, making arm64 an easy win; Matteo Collina shows Platformatic's Watt speeding up CPU-bound Next.js apps on Kubernetes; and Tinybench 6.0 offers a small cross-runtime benchmarking library. Express 5.2 and 4.22 shipped and were quickly followed by patch releases reverting a fix that broke some apps. Node 24 lands on Lambda and Vercel, Lambda gains Managed Instances, Let's Encrypt is halving certificate lifetimes, and tools include Better Auth 1.4, Chokidar 5 and Playwright 1.57.

## Key takeaways

- On Lambda, arm64 functions outperform x86 and Node 22 edges out Node 20; switching to arm64 is the simplest performance gain.
- Express 5.2.0 and 4.22.0 included a security fix that was reverted a day later in 5.2.1/4.22.1 because it broke some apps; pin to the latest patch.
- Node 24 is now on AWS Lambda and is GA for Vercel builds and functions; Lambda Managed Instances run functions on your own EC2 capacity.
- Let's Encrypt certificate validity drops from 90 to 45 days over two years, so automate renewal.
- cgroups v2 changes how Node sees memory and CPU limits in OpenShift/Kubernetes.
- Chokidar 5 is ESM-only; Better Auth 1.4 adds stateless sessions; pnpm 10.24 adapts network concurrency.

## Links

- [Tinybench](https://github.com/tinylibs/tinybench) — Tiny cross-runtime benchmarking library returning a range of statistics, now at 6.0. (summary from the issue)
- [93% Faster Next.js in (Your) Kubernetes](https://blog.platformatic.dev/93-faster-nextjs-in-your-kubernetes) — How Platformatic's Watt helps CPU-bound Node apps that struggle to scale on Kubernetes. (summary from the issue)
- [Comparing AWS Lambda ARM64 vs x86 Performance Across Runtimes](https://chrisebert.net/comparing-aws-lambda-arm64-vs-x86_64-performance-across-multiple-runtimes-in-late-2025/) — Benchmarks showing Node 22 slightly faster than 20 and ARM faster than x86 on Lambda. (summary from the issue)

### In brief

- [Express 5.2.0 release](https://github.com/expressjs/express/releases/tag/v5.2.0) — A release with a security fix that was reverted the next day. (summary from the issue)
- [Express PR #6933 revert discussion](https://github.com/expressjs/express/pull/6933#issuecomment-3602268351) — Why the fix was reverted in 5.2.1. (summary from the issue)
- [Express 4.22.0 release](https://github.com/expressjs/express/releases/tag/4.22.0) — Matching Express 4 release with the same fix. (summary from the issue)
- [Express 4.22.1 release](https://github.com/expressjs/express/releases/tag/v4.22.1) — Follow-up Express 4 release reverting it. (summary from the issue)
- [Node.js 24 LTS on Vercel](https://vercel.com/changelog/node-js-24-lts-is-now-generally-available-for-builds-and-functions) — Node 24 is GA for Vercel builds and functions. (summary from the issue)
- [Shai-Hulud 2.0 npm worm](https://securitylabs.datadoghq.com/articles/shai-hulud-2.0-npm-worm/) — Datadog's overview of last week's npm worm. (summary from the issue)
- [Electron's December quiet period](https://www.electronjs.org/blog/dec-quiet-period-25) — Electron pauses for December and reviews its 2025 progress. (summary from the issue)
- [Announcing Prisma ORM 7.0.0](https://www.prisma.io/blog/announcing-prisma-orm-7-0-0) — The official post on what Prisma 7 changes and why. (summary from the issue)
- [Node.js 24 runtime now available in AWS Lambda](https://aws.amazon.com/blogs/compute/node-js-24-runtime-now-available-in-aws-lambda/) — AWS's overview of the new runtime and Node 24 changes. (summary from the issue)
- [Introducing AWS Lambda Managed Instances](https://aws.amazon.com/blogs/aws/introducing-aws-lambda-managed-instances-serverless-simplicity-with-ec2-flexibility/) — Run Lambda functions on your own EC2 instances while keeping the serverless workflow. (summary from the issue)
- [Wrangling My Email with Claude Code](https://jlongster.com/wrangling-email-claude-code) — Using Claude agent skills to run a Node app that pulls Gmail for analysis. (summary from the issue)
- [Claude agent skills](https://www.claude.com/blog/skills) — Anthropic's announcement of reusable skills for Claude. (summary from the issue)
- [Improving TTFB and UX with HTTP Streaming](https://calendar.perfplanet.com/2025/improve-ttfb-and-ux-with-http-streaming/) — Using streamed responses to cut time to first byte. (summary from the issue)
- [How does cgroups v2 impact Node.js in OpenShift 4?](https://developers.redhat.com/articles/2025/11/27/how-does-cgroups-v2-impact-java-and-nodejs-openshift-4) — How cgroups v2 affects resource detection for Node in OpenShift. (summary from the issue)
- [Category Theory for JavaScript Developers](https://ibrahimcesar.cloud/blog/category-theory-for-javascript-typescript-developers/) — Category theory concepts explained for JS and TS developers. (summary from the issue)

### Code and tools

- [Voici.js](https://voici.larswaechter.dev/) — Prints large objects as sortable, styled terminal tables, now at 3.0. (summary from the issue)
- [Chokidar](https://github.com/paulmillr/chokidar) — Cross-platform file watching over `fs.watch`; 5.0 is ESM-only. (summary from the issue)
- [readdirp](https://github.com/paulmillr/readdirp) — Recursive `fs.readdir` with a streaming API, now at 5.0. (summary from the issue)
- [binary-parser](https://github.com/keichi/binary-parser) — Declarative, chainable parser builder for binary data, now at 2.3. (summary from the issue)
- [Better Auth](https://www.better-auth.com/) — Framework-agnostic TypeScript auth covering email/password, OAuth and 2FA. (summary from the issue)
- [Better Auth 1.4](https://www.better-auth.com/blog/1-4) — Adds stateless session support. (summary from the issue)
- [Playwright 1.57 release](https://github.com/microsoft/playwright/releases/tag/v1.57.0) — Adds a speedboard tab to HTML reports and switches to Chrome for Testing. (summary from the issue)
- [Chrome for Testing](https://developer.chrome.com/blog/chrome-for-testing/) — The Chrome build designed for automated testing. (summary from the issue)
- [pnpm 10.24](https://pnpm.io/blog/releases/10.24) — Adds adaptive network concurrency for faster downloads. (summary from the issue)
- [Sidequest](https://sidequestjs.com/) — Background job processor for Node, now at 1.13 (LGPL licensed). (summary from the issue)
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite library; 12.5 uses SQLite 3.51.1. (summary from the issue)
- [rate-limiter-flexible](https://github.com/animir/node-rate-limiter-flexible) — Rate limiting library; 9.0 adds Mongoose 9 support. (summary from the issue)
- [Neutralinojs 6.4 release notes](https://neutralino.js.org/docs/release-notes/framework#v640) — A lighter alternative to Electron. (summary from the issue)
- [NodeBB 4.7 release](https://github.com/NodeBB/NodeBB/releases/tag/v4.7.0) — Node-powered forum software. (summary from the issue)
- [ESLint v10.0.0 Alpha 1](https://eslint.org/blog/2025/11/eslint-v10.0.0-alpha.1-released/) — The next ESLint 10 alpha. (summary from the issue)

### Elsewhere in the ecosystem

- [DepX badge generator](https://depx.co/badge) — Makes a badge showing how many dependencies an npm package has. (summary from the issue)
- [Advent of Code](https://adventofcode.com/) — The puzzle event returns, with 12 days this year. (summary from the issue)
- [From 90 to 45 days](https://letsencrypt.org/2025/12/02/from-90-to-45.html) — Let's Encrypt will halve certificate validity over the next two years. (summary from the issue)
- [javascript-algorithms](https://github.com/trekhleb/javascript-algorithms) — Over 150 algorithms and data structures explained in JavaScript. (summary from the issue)
- [Introduction to Asynchronous JavaScript](https://piccalil.li/javascript-for-everyone/lessons/48) — A free chapter from a JavaScript course on async code. (summary from the issue)
- [Brimstone](https://github.com/Hans-Halverson/brimstone) — Small Rust JavaScript engine supporting about 97% of the spec. (summary from the issue)
- [JavaScript Engines Zoo](https://zoo.js.org/) — Directory of JavaScript engines. (summary from the issue)

## Packages and tools

- [tinybench](https://github.com/tinylibs/tinybench) — Small benchmarking library; 6.0 released. · area: testing
- [Watt](https://blog.platformatic.dev/93-faster-nextjs-in-your-kubernetes) — Platformatic application server that speeds up CPU-bound Node apps. · area: web-frameworks
- [AWS Lambda](https://aws.amazon.com/blogs/compute/node-js-24-runtime-now-available-in-aws-lambda/) — Serverless compute; Node 24 runtime and Managed Instances launched. · area: devops-infra
- [express](https://github.com/expressjs/express) — Web framework; 5.2.1 and 4.22.1 revert a breaking security fix. · area: web-frameworks
- [Prisma](https://www.prisma.io/blog/announcing-prisma-orm-7-0-0) — TypeScript ORM; 7.0 announcement post. · area: databases-orms
- [Electron](https://www.electronjs.org/blog/dec-quiet-period-25) — Desktop framework pausing for a December quiet period. · area: frontend-ui
- [voici.js](https://github.com/larswaechter/voici.js) — Terminal table printing; 3.0 released. · area: cli-terminal
- [chokidar](https://github.com/paulmillr/chokidar) — File watcher; 5.0 is ESM-only. · area: utilities
- [readdirp](https://github.com/paulmillr/readdirp) — Recursive streaming readdir; 5.0 released. · area: utilities
- [binary-parser](https://github.com/keichi/binary-parser) — Declarative binary parsing; 2.3 released. · area: utilities
- [better-auth](https://www.better-auth.com/) — TypeScript authentication framework; 1.4 adds stateless sessions. · area: security
- [Playwright](https://github.com/microsoft/playwright) — Browser testing; 1.57 adds a speedboard and Chrome for Testing. · area: testing
- [pnpm](https://pnpm.io/blog/releases/10.24) — Package manager; 10.24 adds adaptive network concurrency. · area: build-tooling
- [Sidequest](https://sidequestjs.com/) — Background jobs for Node; 1.13 released. · area: messaging-queues
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite bindings; 12.5 uses SQLite 3.51.1. · area: databases-orms
- [rate-limiter-flexible](https://github.com/animir/node-rate-limiter-flexible) — Rate limiting; 9.0 supports Mongoose 9. · area: security
- [Neutralinojs](https://neutralino.js.org/docs/release-notes/framework#v640) — Lightweight desktop framework; 6.4 released. · area: frontend-ui
- [NodeBB](https://github.com/NodeBB/NodeBB) — Forum software; 4.7 released. · area: web-frameworks
- [ESLint](https://eslint.org/) — Linter; v10 alpha 1. · area: build-tooling
- [DepX](https://depx.co/badge) — Dependency-count badges for npm packages. · area: utilities
- [Brimstone](https://github.com/Hans-Halverson/brimstone) — Rust JavaScript engine. · area: runtime

## Worth learning next

- Benchmarking arm64 vs x86 for your own Lambda and container workloads, including cost per request.
- How cgroups v2 limits interact with Node heap sizing and `os.availableParallelism()` in Kubernetes.
- Evaluating Better Auth vs hosted auth for a TypeScript backend.

## Source

- Issue on the web: https://nodeweekly.com/issues/603
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ae074ad4dd286a)
