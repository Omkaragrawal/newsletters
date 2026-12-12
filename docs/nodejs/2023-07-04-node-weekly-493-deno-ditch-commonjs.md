---
title: "Node Weekly #493: Deno wants us to ditch CommonJS"
source: "Node Weekly"
date: 2023-07-04
topic: nodejs
tags: [node-weekly, es-modules, commonjs, npm-security, test-runner, regex]
link: "https://nodeweekly.com/issues/493"
gmail_thread: "189211a520363df9"
---

## Summary

Deno's team argues that CommonJS is holding JavaScript back and that the ecosystem should move to ES modules, while a Node core member sets expectations for the built-in test runner that went stable in Node 20. The issue also covers RegExp's new `v` flag now usable in Node, a manifest-confusion hole in the npm registry where package metadata can differ from package contents, and a handful of library releases.

## Key takeaways

- RegExp's `v` flag adds set notation and Unicode string properties (for example "Greek letters except π"), and is now available in Node.
- Node's built-in test runner has been stable since Node 20.0; its design aims for a minimal core rather than matching Jest feature for feature.
- npm "manifest confusion": the manifest the registry serves can disagree with the package.json inside the tarball, which attackers can use to hide dependencies or install scripts from some security tools.
- Node 16 reaches end of life on September 11, 2023, so plan upgrades now.
- Tangerine is a drop-in replacement for `dns.promises.Resolver` that does DNS over HTTPS via Undici.
- TypeScript 5.2 beta and Bun 0.6.12 (more Node compatibility) are out.

## Links

- [RegExp v flag with set notation and properties of strings](https://v8.dev/features/regexp-v-flag) — V8 explainer of the new regex flag for Unicode set operations and string properties, written in 2022 and highlighted now that Node supports it (summary from the issue)
- [Setting Expectations for the Node.js Test Runner](https://cjihrig.com/test_runner_expectations) — A Node core and TSC member explains why Node ships its own test runner and how it tries to stay small while still being useful (summary from the issue)
- [CommonJS is Hurting JavaScript](https://deno.com/blog/commonjs-is-hurting-javascript) — Deno's Andy Jiang walks through the history of CommonJS, its drawbacks, and why the ecosystem should switch to ES modules quickly (summary from the issue)
- [Tangerine: DNS over HTTPS for Node.js](https://github.com/forwardemail/nodejs-dns-over-https-tangerine) — Drop-in DNS-over-HTTPS resolver built on Undici with retries, timeouts, caching and abort support (summary from the issue)

### Asides

- [Announcing TypeScript 5.2 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-5-2-beta/) — The TypeScript 5.2 beta is ready to try (summary from the issue)
- [Bun v0.6.12](https://bun.sh/blog/bun-v0.6.12) — Another Bun release with further Node.js compatibility work (summary from the issue)
- [Ways to run cron-style scheduled jobs in Node](https://www.defer.run/blog/nodejs-cron/) — A roundup of options for scheduling recurring jobs in Node, written by a company that also promotes its own service (summary from the issue)
- [Avoid Fastify's reply.raw and reply.hijack](https://www.lirantal.com/blog/avoid-fastify-reply-raw-and-reply-hijack-despite-being-a-powerful-http-streams-tool) — Liran Tal explains why Fastify's raw-response escape hatches cause trouble and suggests a cleaner way to stream (summary from the issue)
- [A Massive Bug at the Heart of the npm Ecosystem?](https://blog.vlt.sh/blog/the-massive-hole-in-the-npm-ecosystem) — Darcy Clarke shows that npm package manifests can differ from the actual package contents, which bad actors can exploit and which fools some scanners (summary from the issue)
- [The Register: npm registry vulnerable](https://www.theregister.com/2023/06/27/javascript_registry_npm_vulnerable/) — A news write-up of the same manifest-confusion story (summary from the issue)
- [IP to Timezone: The 30 Second Way](https://remysharp.com/2023/07/03/ip-to-timezone-the-30-second-way) — Remy Sharp gets a visitor's location and timezone in Netlify Edge Functions with a few lines of code (summary from the issue)
- [How to Add Playwright Tests to Your Pull Request CI with GitHub Actions](https://snyk.io/blog/how-to-add-playwright-tests-pr-ci-github-actions/) — Liran Tal sets up Playwright runs on pull requests in GitHub Actions (summary from the issue)

### Code and tools

- [rrule.js](http://jakubroztocil.github.io/rrule/) — Library for iCalendar recurrence rules, with an interactive playground on its homepage (summary from the issue)
- [Simple Statistics](https://simple-statistics.github.io/) — Readable functions for averages, deviations, correlation and randomness (summary from the issue)
- [Camaro](https://github.com/tuananh/camaro) — Fast XML-to-JSON converter using bindings to the C++ pugixml parser (summary from the issue)
- [Ableton.js](https://github.com/leolabs/ableton-js) — Control Ableton Live from Node; 3.2.5 released (summary from the issue)
- [NodeBB](https://github.com/NodeBB/NodeBB) — Node-based forum software; 3.2 released (summary from the issue)
- [Wretch](https://github.com/elbywan/wretch) — Popular fetch wrapper; 2.6 released (summary from the issue)
- [BullMQ](https://github.com/taskforcesh/bullmq) — Redis-backed message queue; 4.2 released (summary from the issue)
- [icc](https://github.com/lovell/icc) — Parser for ICC colour profiles; 3.0 released (summary from the issue)
- [NocoDB](https://github.com/nocodb/nocodb) — Mature open-source alternative to Airtable's spreadsheet-database service (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; now supports RegExp's v flag and has a stable built-in test runner since 20.0. · area: runtime
- [Deno](https://deno.com/) — Alternative runtime whose team argues for leaving CommonJS behind. · area: runtime
- [tangerine](https://github.com/forwardemail/nodejs-dns-over-https-tangerine) — DNS-over-HTTPS resolver that replaces dns.promises.Resolver. · area: http-networking
- [undici](https://www.npmjs.com/package/undici) — Node HTTP client that Tangerine uses for its requests. · area: http-networking
- [typescript](https://www.npmjs.com/package/typescript) — Typed JavaScript; 5.2 beta released. · area: build-tooling
- [Bun](https://bun.sh/) — Alternative JavaScript runtime; 0.6.12 improves Node compatibility. · area: runtime
- [fastify](https://www.npmjs.com/package/fastify) — Web framework whose reply.raw and reply.hijack are discussed. · area: web-frameworks
- [playwright](https://www.npmjs.com/package/playwright) — Browser testing tool, run in pull-request CI with GitHub Actions. · area: testing
- [rrule](https://www.npmjs.com/package/rrule) — Calendar recurrence-rule library. · area: utilities
- [simple-statistics](https://www.npmjs.com/package/simple-statistics) — Readable statistics functions. · area: utilities
- [camaro](https://github.com/tuananh/camaro) — High-performance XML-to-JSON converter built on pugixml. · area: utilities
- [ableton-js](https://github.com/leolabs/ableton-js) — Control Ableton Live from Node; 3.2.5 released. · area: utilities
- [NodeBB](https://github.com/NodeBB/NodeBB) — Forum software built on Node; 3.2 released. · area: web-frameworks
- [wretch](https://github.com/elbywan/wretch) — Small fetch wrapper; 2.6 released. · area: http-networking
- [bullmq](https://github.com/taskforcesh/bullmq) — Redis-based queue; 4.2 released. · area: messaging-queues
- [icc](https://github.com/lovell/icc) — ICC colour-profile parser; 3.0 released. · area: utilities
- [NocoDB](https://github.com/nocodb/nocodb) — Open-source Airtable alternative. · area: databases-orms

## Worth learning next

- Check your packages and lockfiles for manifest confusion and how your security scanner reads package metadata.
- Try the node:test runner on a small project to see what it covers compared with Jest.
- Plan a CommonJS-to-ESM migration path for one internal library.

## Source

- Issue on the web: https://nodeweekly.com/issues/493
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/189211a520363df9)
