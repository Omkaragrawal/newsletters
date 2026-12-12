---
title: "Node Weekly #514: V8's garbage collection and three JIT compilers"
source: "Node Weekly"
date: 2023-12-12
topic: nodejs
tags: [node-weekly, v8, garbage-collection, configuration, regex, vscode]
link: "https://nodeweekly.com/issues/514"
gmail_thread: "18c5eb6ecd39568b"
---

## Summary

Matteo Collina explains in two talks why `NODE_ENV=production` is a misleading way to configure apps, and two deep dives cover V8's Maglev optimizing JIT and five years of progress in V8's garbage collector. The issue also notes VS Code 1.85's Node-friendly features, Prettier CLI speedups and ngrok's Node SDK, plus tutorials and tools such as Croner 8, p-map 7 and node-re2 for ReDoS-safe regular expressions.

## Key takeaways

- Relying on `NODE_ENV` to change app behaviour mixes concerns; explicit configuration and proper secret management are safer.
- V8 now has three tiers above the interpreter: Sparkplug, Maglev (the new mid-tier optimizer) and TurboFan.
- VS Code 1.85 adds draggable tabs into new windows, TypeScript 5.3, a V8 heap snapshot visualiser, and excludes node_modules from workspace symbol search by default.
- ngrok's Node SDK can expose a local service through ngrok in one function call.
- node-re2 uses Google's RE2 engine, which avoids exponential backtracking and ReDoS.
- p-map 7.0 works like Promise.all with a concurrency limit and a stop-on-error option.

## Links

### Featured video

- [Node.js Configurations Masterclass](https://www.youtube.com/watch?v=kVnh_tNYqxk) — Matteo Collina on how much Node code depends on environment variables such as NODE_ENV and how secrets fit in (summary from the issue)
- [NODE_ENV = production is a lie](https://www.youtube.com/watch?v=HMM7GJC5E2o) — A shorter talk by Matteo covering similar ground more broadly (summary from the issue)

### Articles

- [Maglev: V8's Fastest Optimizing JIT](https://v8.dev/blog/maglev) — Deep dive into Maglev, the compiler between Sparkplug and TurboFan that speeds up V8 (summary from the issue)
- [The last 5 years of V8's garbage collector](https://wingolog.org/archives/2023/12/07/the-last-5-years-of-v8s-garbage-collector) — Andy Wingo reviews how V8's GC has changed (summary from the issue)

### In brief

- [VS Code 1.85 release notes](https://code.visualstudio.com/updates/v1_85) — Floating editor windows, TypeScript 5.3, a V8 heap snapshot viewer and node_modules excluded from symbol search (summary from the issue)
- [Node.js November security progress report](https://openjsf.org/blog/nodejs-november-progress-report) — OpenJS Foundation update on recent Node security work (summary from the issue)
- [Prettier CLI deep dive](https://prettier.io/blog/2023/11/30/cli-deep-dive.html) — How the Prettier team made its CLI much faster while staying in JavaScript (summary from the issue)
- [State of JavaScript 2023 survey](https://survey.devographics.com/en-US/survey/state-of-js/2023) — The annual JavaScript survey in its final week (summary from the issue)
- [ngrok-js](https://ngrok.com/blog-post/ngrok-js) — ngrok's new Node SDK for exposing a service with one function call (summary from the issue)

### Articles and tutorials

- [The Complete Puppeteer Cheatsheet](https://proxiesapi.com/articles/the-complete-puppeteer-cheatsheet) — Reference for controlling headless Chrome from Node with Puppeteer (summary from the issue)
- [Deploying Node.js with Google's Duet AI](https://www.youtube.com/watch?v=t_gy2V1ofv0) — Video on using Duet AI with Node in the IDE and on Google Cloud (summary from the issue)
- [Get Started with Node.js 20 on Red Hat OpenShift](https://developers.redhat.com/blog/2023/12/01/get-started-nodejs-20-red-hat-openshift) — Red Hat's fully supported Node 20 container image and how to use it (summary from the issue)
- [Job Scheduling in Node with Agenda](https://betterstack.com/community/guides/scaling-nodejs/node-scheduled-tasks/) — Beginner's guide to scheduling jobs with Agenda (summary from the issue)
- [Node.js, TypeScript and ESM: It Doesn't Have to Be Painful](https://dev.to/a0viedo/nodejs-typescript-and-esm-it-doesnt-have-to-be-painful-438e) — Making Node, TypeScript and ES modules work together smoothly (summary from the issue)

### Code and tools

- [Name Checker](https://namechecker.vercel.app/) — Checks whether a project name is free on npm, GitHub, GitLab, PyPI, Maven, RubyGems, crates and more (summary from the issue)
- [Croner](https://croner.56k.guru/) — Cron-syntax scheduler for Node, Deno, Bun and browsers with time zones and overrun protection; 8.0 released (summary from the issue)
- [Rockpack](https://github.com/AlexSergey/rockpack) — Create React App alternative with SSR, linting and testing built in; 4.2 released (summary from the issue)
- [npm-check-extras](https://www.npmjs.com/package/npm-check-extras) — CLI to find outdated and unused dependencies and update or remove the ones you pick (summary from the issue)
- [p-map](https://github.com/sindresorhus/p-map) — Map over promises with a concurrency limit; 7.0 released (summary from the issue)
- [node-re2](https://github.com/uhop/node-re2) — Bindings to Google's RE2 finite-state regex engine, immune to ReDoS (summary from the issue)
- [ReDoS demo script](https://gist.github.com/watson/7682ee718b9cf4aa2a5a605a3fb4a552) — Shows a regex that hangs the native engine but finishes quickly with RE2 (summary from the issue)
- [istextorbinary](https://github.com/bevry/istextorbinary) — Text or binary detection; 9.3 released (summary from the issue)
- [SendGrid Node.js client](https://github.com/sendgrid/sendgrid-nodejs) — Official Twilio SendGrid API client; 8.1 released (summary from the issue)
- [Marked](https://github.com/markedjs/marked) — Markdown parser and compiler; 11.1 released (summary from the issue)
- [SVGO](https://github.com/svg/svgo) — Node-based SVG optimiser; 3.1 released (summary from the issue)
- [NestJS Throttler](https://github.com/nestjs/throttler) — Rate-limiting module for NestJS; 5.1 released (summary from the issue)
- [Article Extractor](https://github.com/extractus/article-extractor) — Extracts article text from web pages; 8.0.4 released (summary from the issue)
- [pnpm](https://github.com/pnpm/pnpm) — Fast, efficient package manager; 8.12 released (summary from the issue)
- [ws](https://github.com/websockets/ws) — Fast WebSocket library for Node; 8.15 released (summary from the issue)
- [np](https://github.com/sindresorhus/np) — A better npm publish; 9.2 released (summary from the issue)
- [OpenComic](https://github.com/ollm/OpenComic) — Node-powered comic and manga reader; 1.0 released (summary from the issue)

## Packages and tools

- [V8](https://v8.dev/blog/maglev) — JavaScript engine with the Maglev mid-tier JIT. · area: runtime
- [VS Code](https://code.visualstudio.com/updates/v1_85) — Editor; 1.85 adds a V8 heap snapshot viewer and floating windows. · area: build-tooling
- [prettier](https://prettier.io/blog/2023/11/30/cli-deep-dive.html) — Formatter with a much faster CLI. · area: build-tooling
- [@ngrok/ngrok](https://ngrok.com/blog-post/ngrok-js) — ngrok's Node SDK. · area: devops-infra
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome control, with a cheatsheet. · area: testing
- [agenda](https://www.npmjs.com/package/agenda) — Job scheduling library. · area: messaging-queues
- [Name Checker](https://namechecker.vercel.app/) — Project name availability checker. · area: utilities
- [croner](https://croner.56k.guru/) — Cron scheduler; 8.0 released. · area: utilities
- [rockpack](https://github.com/AlexSergey/rockpack) — React app builder; 4.2 released. · area: build-tooling
- [npm-check-extras](https://www.npmjs.com/package/npm-check-extras) — Outdated and unused dependency checker. · area: build-tooling
- [p-map](https://github.com/sindresorhus/p-map) — Concurrent promise mapping; 7.0 released. · area: utilities
- [re2](https://github.com/uhop/node-re2) — RE2 regex bindings for Node. · area: security
- [istextorbinary](https://github.com/bevry/istextorbinary) — Text or binary detection; 9.3 released. · area: utilities
- [@sendgrid/mail](https://github.com/sendgrid/sendgrid-nodejs) — SendGrid API client; 8.1 released. · area: http-networking
- [marked](https://github.com/markedjs/marked) — Markdown parser; 11.1 released. · area: utilities
- [svgo](https://github.com/svg/svgo) — SVG optimiser; 3.1 released. · area: build-tooling
- [@nestjs/throttler](https://github.com/nestjs/throttler) — NestJS rate limiting; 5.1 released. · area: security
- [@extractus/article-extractor](https://github.com/extractus/article-extractor) — Article extraction; 8.0.4 released. · area: utilities
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 8.12 released. · area: build-tooling
- [ws](https://github.com/websockets/ws) — WebSocket library; 8.15 released. · area: http-networking
- [np](https://github.com/sindresorhus/np) — Better npm publish; 9.2 released. · area: build-tooling
- [OpenComic](https://github.com/ollm/OpenComic) — Comic reader app; 1.0 released. · area: frontend-ui

## Worth learning next

- Replace NODE_ENV checks with explicit config options in one service.
- Learn how V8's tiered compilation (Ignition, Sparkplug, Maglev, TurboFan) affects warm-up.
- Move user-supplied regex patterns to RE2 to avoid ReDoS.

## Source

- Issue on the web: https://nodeweekly.com/issues/514
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18c5eb6ecd39568b)
