---
title: "Node Weekly #605: 'Twas the Node before Christmas..."
source: "Node Weekly"
date: 2025-12-16
topic: nodejs
tags: [node-weekly, year-in-review, type-stripping, supply-chain-security, nodejs-releases]
link: "https://nodeweekly.com/issues/605"
gmail_thread: "19b27e4f4520fbdc"
---

## Summary

The last issue of 2025 brings Node 24.12.0 LTS with type stripping marked stable, Deno 2.6 with a `dx` runner and `deno audit`, a delay of the December security releases to December 18, and pnpm 10.26's stricter defaults. It then rounds up the most-clicked items of the year (built-in features replacing npm packages, file I/O, testing best practices, faster `JSON.stringify`) and walks through Node's 2025 month by month, from Node 24 and 25 to the npm supply-chain attacks.

## Key takeaways

- Type stripping is now stable in the active LTS line (24.12.0), so plain `.ts` files with erasable syntax run without a build step on LTS.
- The December security releases for 25.x, 24.x, 22.x and 20.x moved from December 15 to December 18.
- pnpm 10.26 tightens git-hosted dependency defaults, adds `allowBuilds` for per-package script permissions and can block exotic transitive dependencies.
- Mongoose 9 brings async stack traces, cleaner middleware and stricter TypeScript types.
- 2025's big themes: TypeScript in Node, Node 24 LTS and 25, the annual-release proposal, Corepack leaving the default distribution, and repeated npm supply-chain attacks (the Qix compromise and Shai-Hulud).
- Node Weekly moves to Thursdays from January 8, 2026.

## Links

### News

- [Node.js v24.12.0 (LTS) Released](https://nodejs.org/en/blog/release/v24.12.0) — Type stripping becomes stable in the active LTS line for the first time. (summary from the issue)
- [Running TypeScript natively](https://nodejs.org/en/learn/typescript/run-natively) — Node's guide to type stripping. (summary from the issue)
- [Deno 2.6](https://deno.com/blog/v2.6) — Adds a `dx` tool for npm and JSR binaries, `deno audit` and more Node compatibility. (summary from the issue)
- [Node.js December 2025 security releases](https://nodejs.org/en/blog/vulnerability/december-2025-security-releases) — The security releases are delayed to December 18 and cover all supported lines. (summary from the issue)
- [Mongoose 9: async stack traces, cleaner middleware, stricter TypeScript](https://thecodebarbarian.com/mongoose-9-async-stack-traces-cleaner-middleware-stricter-typescript.html) — The maintainer's summary of Mongoose 9.0's new features. (summary from the issue)
- [pnpm 10.26](https://pnpm.io/blog/releases/10.26) — Stricter git dependency defaults, `allowBuilds` and a block on exotic transitive dependencies. (summary from the issue)

### The top items of 2025

- [15 Recent Node Features that Replace Popular npm Packages](https://nodesource.com/blog/nodejs-features-replacing-npm-packages) — The year's most-clicked item, on built-ins that make common packages unnecessary. (summary from the issue)
- [A Modern Guide to Reading and Writing Files in Node](https://nodejsdesignpatterns.com/blog/reading-writing-files-nodejs/) — A thorough guide to the ways of working with files in Node. (summary from the issue)
- [Modern Node.js Patterns for 2025](https://kashw1n.com/blog/nodejs-2025/) — A review of ES modules, web APIs, the test runner and the permission model in current Node. (summary from the issue)
- [Node.js Testing Best Practices](https://github.com/goldbergyoni/nodejs-testing-best-practices#readme) — A detailed guide to modern testing practice in Node. (summary from the issue)
- [How V8 Made JSON.stringify More Than Twice as Fast](https://v8.dev/blog/json-stringify) — The V8 optimisation available from V8 13.8, already in Node 25. (summary from the issue)
- [Node Modules Inspector](https://node-modules.dev/) — Runs pnpm in the browser to install a package and analyse its dependency tree. (summary from the issue)
- [Subverting Control with Weak References](https://jlongster.com/weak-refs) — How `WeakMap` and `WeakRef` enable useful abstractions. (summary from the issue)
- [WeakRef on MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakRef) — Reference docs for weak references. (summary from the issue)
- [The Many, Many, Many JavaScript Runtimes of the Last Decade](https://buttondown.com/whatever_jamie/archive/the-many-many-many-javascript-runtimes-of-the-last-decade/) — A well-researched survey of JavaScript runtimes and engines. (summary from the issue)

### Node.js in 2025, month by month

- [TypeScript is coming to Node 23](https://www.totaltypescript.com/typescript-is-coming-to-node-23) — January: native TypeScript support becomes the early-year topic. (summary from the issue)
- [Express: rewind 2024, 2025 vision](https://expressjs.com/2025/01/09/rewind-2024-triumphs-and-2025-vision.html) — January: the Express team's progress update. (summary from the issue)
- [NodeBB v4.0.0](https://community.nodebb.org/topic/18545/nodebb-v4.0.0-federate-good-times-come-on) — January: the forum software's federated 4.0 release. (summary from the issue)
- [Announcing TypeScript 5.8](https://devblogs.microsoft.com/typescript/announcing-typescript-5-8/) — February: a TypeScript release with features useful to Node developers. (summary from the issue)
- [Official Node.js Discord launch](https://nodejs.org/en/blog/announcements/official-discord-launch-announcement) — March: Node launches an official Discord. (summary from the issue)
- [Node.js TSC votes to stop distributing Corepack](https://socket.dev/blog/node-js-tsc-votes-to-stop-distributing-corepack) — March: Corepack will no longer ship with Node by default. (summary from the issue)
- [Express 5.1 latest release](https://expressjs.com/2025/03/31/v5-1-latest-release.html) — March: Express 5.1 becomes the `latest` tag. (summary from the issue)
- [Koa](https://koajs.com/) — April: Koa 3.0 is released. (summary from the issue)
- [Threat actors misuse Node.js to deliver malware](https://www.microsoft.com/en-us/security/blog/2025/04/15/threat-actors-misuse-node-js-to-deliver-malware-and-other-malicious-payloads/) — April: Microsoft warns about Node being used in malware campaigns. (summary from the issue)
- [Collab Summit 2025 Paris](https://nodejs.org/en/blog/events/collab-summit-2025-paris) — April: the Node.js collaboration summit. (summary from the issue)
- [Node.js v24.0.0](https://nodejs.org/en/blog/release/v24.0.0) — May: Node 24 ships. (summary from the issue)
- [Changes are coming to Glitch](https://blog.glitch.com/post/changes-are-coming-to-glitch/) — May: Glitch announces it is winding down hosting. (summary from the issue)
- [Seamlessly blend PHP with Node.js](https://blog.platformatic.dev/seamlessly-blend-php-with-nodejs) — May: Platformatic starts combining PHP and Node. (summary from the issue)
- [Proposal: annual major releases](https://github.com/nodejs/Release/issues/1113) — July: the discussion about annual majors and shorter LTS begins. (summary from the issue)
- [Announcing TypeScript 5.9](https://devblogs.microsoft.com/typescript/announcing-typescript-5-9/) — August: TypeScript 5.9 is released. (summary from the issue)
- [npm author Qix compromised](https://socket.dev/blog/npm-author-qix-compromised-in-major-supply-chain-attack) — September: phishing leads to compromised popular npm packages. (summary from the issue)
- [pnpm 10.16](https://pnpm.io/blog/releases/10.16) — September: pnpm adds delayed dependency updates. (summary from the issue)
- [Bringing Node.js HTTP servers to Cloudflare Workers](https://blog.cloudflare.com/bringing-node-js-http-servers-to-cloudflare-workers/) — September: Workers gains `node:http` server support. (summary from the issue)
- [A year of improving Node.js compatibility in Cloudflare Workers](https://blog.cloudflare.com/nodejs-workers-2025/) — September: Cloudflare's compatibility review. (summary from the issue)
- [Electron apps lagging on macOS Tahoe](https://github.com/electron/electron/issues/48311) — September: Electron apps cause system lag on macOS 26. (summary from the issue)
- [Node.js v25.0.0](https://nodejs.org/en/blog/release/v25.0.0) — October: Node 25 is released. (summary from the issue)
- [Node.js 24 becomes LTS](https://nodesource.com/blog/nodejs-24-becomes-lts) — October: Node 24 moves to active LTS. (summary from the issue)
- [Node.js v25.2.1](https://nodejs.org/en/blog/release/v25.2.1) — November: type stripping becomes stable in the 25 line. (summary from the issue)
- [The summer I shipped type stripping](https://satanacchio.hashnode.dev/the-summer-i-shipped-type-stripping) — November: Marco Ippolito's account of shipping it. (summary from the issue)
- [GitLab discovers widespread npm supply chain attack](https://about.gitlab.com/blog/gitlab-discovers-widespread-npm-supply-chain-attack/) — November: the second Shai-Hulud wave. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v24.12.0) — Runtime; 24.12.0 LTS makes type stripping stable, security releases moved to December 18. · area: runtime
- [Deno](https://deno.com/blog/v2.6) — JavaScript runtime; 2.6 adds dx, deno audit and more Node compatibility. · area: runtime
- [mongoose](https://thecodebarbarian.com/mongoose-9-async-stack-traces-cleaner-middleware-stricter-typescript.html) — MongoDB ODM; 9.0 adds async stack traces and stricter types. · area: databases-orms
- [pnpm](https://pnpm.io/blog/releases/10.26) — Package manager; 10.26 adds allowBuilds and stricter git dependency defaults. · area: build-tooling
- [Node Modules Inspector](https://node-modules.dev/) — In-browser dependency tree analyser built on pnpm. · area: build-tooling
- [nodejs-testing-best-practices](https://github.com/goldbergyoni/nodejs-testing-best-practices) — Guide to modern Node testing practice. · area: testing
- [V8](https://v8.dev/blog/json-stringify) — JavaScript engine with a 2x faster JSON.stringify. · area: runtime
- [TypeScript](https://devblogs.microsoft.com/typescript/announcing-typescript-5-9/) — Typed JavaScript; 5.8 and 5.9 released in 2025. · area: build-tooling
- [Express](https://expressjs.com/2025/03/31/v5-1-latest-release.html) — Web framework; 5.1 became the latest release in 2025. · area: web-frameworks
- [Koa](https://koajs.com/) — Web framework; 3.0 released in 2025. · area: web-frameworks
- [NodeBB](https://community.nodebb.org/topic/18545/nodebb-v4.0.0-federate-good-times-come-on) — Forum software; 4.0 added federation. · area: web-frameworks
- [Corepack](https://socket.dev/blog/node-js-tsc-votes-to-stop-distributing-corepack) — Package manager shim no longer bundled with Node by default. · area: build-tooling
- [Cloudflare Workers](https://blog.cloudflare.com/nodejs-workers-2025/) — Edge runtime with improved Node compatibility. · area: devops-infra
- [Electron](https://github.com/electron/electron/issues/48311) — Desktop framework that had macOS Tahoe lag issues. · area: frontend-ui

## Worth learning next

- Running a Node 24 LTS service with native TypeScript and deciding what still needs a compiler.
- Replacing small npm dependencies with Node built-ins to cut supply-chain exposure.
- A yearly checklist for Node upgrades: LTS moves, security release cadence and deprecations.

## Source

- Issue on the web: https://nodeweekly.com/issues/605
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b27e4f4520fbdc)
