---
title: "Node Weekly #594: Using Node with Cloudflare Workers"
source: "Node Weekly"
date: 2025-09-30
topic: nodejs
tags: [node-weekly, cloudflare-workers, supply-chain-security, npm, electron]
link: "https://nodeweekly.com/issues/594"
gmail_thread: "1999b843c38f3f10"
---

## Summary

Cloudflare reviews a year of Node.js compatibility work in Workers, covering the standard library, a file system and streams, while Electron ships fixes for apps lagging on macOS 26 Tahoe. GitHub sets out its plan for a more secure npm supply chain, with token and authentication changes coming in the following weeks. Node 24.9.0 and 22.20 LTS ship, AdonisJS turns ten, and tools include Skia Canvas 3.0, Pompelmi upload malware scanning and npm-check-updates 19.

## Key takeaways

- Cloudflare Workers now covers much of the Node standard library, including a file system and stream handling.
- Electron apps must be repackaged with Electron 38.2, 37.6 or 36.9.2 to fix system-wide lag on macOS 26 Tahoe caused by a private API change.
- GitHub will block uploads matching malware patterns, harden publishing, and push trusted publishing; npm token and auth changes roll out over the next few weeks.
- Node 22.20 LTS updates OpenSSL to 3.5.2; 24.9.0 has small `http`, `sqlite` and `worker` improvements.
- pnpm 10.17 lets `minimumReleaseAgeExclude` take patterns; npm-check-updates added a cooldown option in 18.2.
- eBPF can instrument the Node event loop without code changes.
- TypeBox reached 1.0, pg-boss 11 shipped, and GitHub Copilot CLI (a Node app) entered public preview.

## Links

- [A Year of Improving Node.js Compatibility in Cloudflare Workers](https://blog.cloudflare.com/nodejs-workers-2025/) — James Snell on standard library support, a Workers file system and stream handling. (summary from the issue)
- [Bringing Node.js HTTP servers to Cloudflare Workers](https://blog.cloudflare.com/bringing-node-js-http-servers-to-cloudflare-workers/) — Cloudflare's earlier announcement of `node:http` server support. (summary from the issue)
- [Electron apps causing system-wide lag on macOS 26 Tahoe](https://github.com/electron/electron/issues/48311) — The issue tracking lag from a macOS private API change, fixed in 38.2, 37.6 and 36.9.2. (summary from the issue)
- [Electron releases](https://releases.electronjs.org/) — Release notes for the fixed Electron versions. (summary from the issue)

### In brief

- [Node v24.9.0 (Current)](https://nodejs.org/en/blog/release/v24.9.0) — A small release with minor `http`, `sqlite` and `worker` improvements. (summary from the issue)
- [Node v22.20.0 (LTS)](https://nodejs.org/en/blog/release/v22.20.0) — An LTS release focused on updating OpenSSL to 3.5.2. (summary from the issue)
- [A decade of AdonisJS and the future](https://adonisjs.com/blog/a-decade-of-adonisjs-and-the-future) — The full-featured Node framework marks its tenth birthday. (summary from the issue)
- [State of JS 2025 survey](https://survey.devographics.com/en-US/survey/state-of-js/2025) — The annual JavaScript survey is open. (summary from the issue)
- [Our plan for a more secure npm supply chain](https://github.blog/security/supply-chain-security/our-plan-for-a-more-secure-npm-supply-chain/) — GitHub's steps after recent attacks: malware-pattern blocking, hardened publishing and trusted publishing. (summary from the issue)
- [npm trusted publishers docs](https://docs.npmjs.com/trusted-publishers) — How to publish from CI with OIDC instead of tokens. (summary from the issue)
- [Ongoing supply chain attack targets CrowdStrike npm packages](https://socket.dev/blog/ongoing-supply-chain-attack-targets-crowdstrike-npm-packages) — Socket's report on the attacks that prompted GitHub's plan. (summary from the issue)
- [Strengthening npm security: authentication and token changes](https://github.blog/changelog/2025-09-29-strengthening-npm-security-important-changes-to-authentication-and-token-management/) — Timeline of upcoming npm publishing and authentication changes. (summary from the issue)
- [Mastering npx: A Cheatsheet for npm and Node Power Users](https://www.nodejs-security.com/blog/mastering-npx-cheatsheet-npm-nodejs-power-users) — Options and features of `npx` beyond running a package. (summary from the issue)

### Short reads

- [Stop Using .reverse().find(): Meet findLast()](https://allthingssmitty.com/2025/09/22/stop-using-reverse-find-meet-findlast/) — `findLast()` as a cleaner way to search from the end of an array. (summary from the issue)
- [Storing Unwise Amounts of Data in JavaScript BigInts](https://jonathan-frere.com/posts/bigints-are-cool/) — How far `BigInt` can be pushed to hold huge amounts of data. (summary from the issue)
- [Instrumenting the Node.js Event Loop with eBPF](https://coroot.com/blog/instrumenting-the-node-js-event-loop-with-ebpf/) — Observing event loop behaviour from outside the process using eBPF. (summary from the issue)

### Code and tools

- [Skia Canvas](https://skia-canvas.org/) — GPU-accelerated canvas for Node on Google's Skia engine, output close to Chrome's; now 3.0. (summary from the issue)
- [Pompelmi](https://pompelmi.github.io/pompelmi/) — Malware scanning for file uploads, including inside ZIPs, with Express, Koa and Next.js adapters and optional YARA. (summary from the issue)
- [YARA](https://virustotal.github.io/yara/) — Pattern-matching tool for identifying malware that Pompelmi can integrate. (summary from the issue)
- [npm-check-updates](https://github.com/raineorshine/npm-check-updates) — Upgrades dependencies to latest versions with an interactive mode; 19.0 released, cooldown added in 18.2. (summary from the issue)
- [GitHub Copilot CLI is now in public preview](https://github.blog/changelog/2025-09-25-github-copilot-cli-is-now-in-public-preview/) — A Node-based command-line version of Copilot. (summary from the issue)
- [modern-tar](https://github.com/ayuhito/modern-tar) — Zero-dependency streaming tar parser and writer. (summary from the issue)
- [ffetch](https://github.com/fetch-kit/ffetch) — TypeScript-first `fetch` wrapper with retries, circuit breaking, hooks and in-flight monitoring. (summary from the issue)
- [pnpm 10.17](https://pnpm.io/blog/releases/10.17) — `minimumReleaseAgeExclude` now accepts patterns. (summary from the issue)
- [TypeBox](https://github.com/sinclairzx81/typebox) — Runtime type system producing JSON Schema that infers TypeScript types, now 1.0. (summary from the issue)
- [openai-node](https://github.com/openai/openai-node) — Official OpenAI library; 5.23.1 supports the Codex variant of GPT-5. (summary from the issue)
- [pretty-bytes](https://github.com/sindresorhus/pretty-bytes) — Turns byte counts into readable strings, now at 7.1. (summary from the issue)
- [Wasp 0.18 release](https://github.com/wasp-lang/wasp/releases/tag/v0.18.0) — Rails-like framework on Node, React and Prisma. (summary from the issue)
- [MongoDB Node.js Driver 6.20 release](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.20.0) — Latest official MongoDB driver. (summary from the issue)
- [pg-boss 11.0 release](https://github.com/timgit/pg-boss/releases/tag/11.0.0) — Postgres-backed job queue for Node. (summary from the issue)
- [Verdaccio](https://github.com/verdaccio/verdaccio) — Lightweight private npm registry, now at 6.2. (summary from the issue)

### Elsewhere in the ecosystem

- [TC39 September 2025 agenda](https://github.com/tc39/agendas/blob/main/2025/09.md) — The meeting agenda where several proposals advanced. (summary from the issue)
- [Import Bytes proposal](https://github.com/tc39/proposal-import-bytes) — Proposal to import a file's raw bytes as a module. (summary from the issue)
- [Iterator Chunking proposal](https://github.com/tc39/proposal-iterator-chunking/) — Proposal for splitting iterators into chunks or windows. (summary from the issue)
- [Array.prototype.pushAll slides](https://danielrosenwasser.github.io/tc39-slides-2025-09-array-push-all/1) — Slides presenting a method to push many items at once. (summary from the issue)
- [Bun v1.2.23](https://bun.com/blog/bun-v1.2.23) — Smaller features and Node compatibility improvements ahead of Bun 1.3. (summary from the issue)
- [IINA plugins](https://iina.io/plugins/) — The macOS media player now supports JavaScript plugins. (summary from the issue)
- [Ion](https://github.com/alshdavid/ion) — A JavaScript runtime for embedding a JS engine into Rust programs. (summary from the issue)

## Packages and tools

- [Cloudflare Workers](https://blog.cloudflare.com/nodejs-workers-2025/) — Edge runtime with growing Node.js API compatibility. · area: devops-infra
- [Electron](https://releases.electronjs.org/) — Desktop framework; 38.2, 37.6 and 36.9.2 fix macOS Tahoe lag. · area: frontend-ui
- [Node.js](https://nodejs.org/) — Runtime; 24.9.0 and 22.20.0 (OpenSSL 3.5.2) released. · area: runtime
- [AdonisJS](https://adonisjs.com/) — Full-featured Node web framework turning ten. · area: web-frameworks
- [npm](https://docs.npmjs.com/trusted-publishers) — Registry adding malware blocking, token changes and trusted publishing. · area: security
- [skia-canvas](https://github.com/samizdatco/skia-canvas) — GPU-accelerated Canvas for Node; 3.0 released. · area: utilities
- [pompelmi](https://github.com/pompelmi/pompelmi) — Upload malware scanning for Express, Koa and Next.js. · area: security
- [npm-check-updates](https://github.com/raineorshine/npm-check-updates) — Upgrades package.json dependencies; 19.0 released. · area: build-tooling
- [GitHub Copilot CLI](https://github.blog/changelog/2025-09-25-github-copilot-cli-is-now-in-public-preview/) — Terminal AI coding assistant built on Node, in public preview. · area: ai-llm
- [modern-tar](https://github.com/ayuhito/modern-tar) — Zero-dependency streaming tar parser and writer. · area: utilities
- [ffetch](https://github.com/fetch-kit/ffetch) — fetch wrapper with retries and circuit breaker. · area: http-networking
- [pnpm](https://pnpm.io/blog/releases/10.17) — Package manager; 10.17 supports patterns in minimumReleaseAgeExclude. · area: build-tooling
- [TypeBox](https://github.com/sinclairzx81/typebox) — JSON Schema type builder with TS inference; 1.0 released. · area: data-validation
- [openai](https://github.com/openai/openai-node) — Official OpenAI SDK; 5.23.1 released. · area: ai-llm
- [pretty-bytes](https://github.com/sindresorhus/pretty-bytes) — Human-readable byte sizes; 7.1 released. · area: utilities
- [Wasp](https://wasp-lang.dev/) — Full-stack framework on Node, React and Prisma; 0.18 released. · area: web-frameworks
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 6.20 released. · area: databases-orms
- [pg-boss](https://github.com/timgit/pg-boss) — Postgres-based job queue; 11.0 released. · area: messaging-queues
- [Verdaccio](https://github.com/verdaccio/verdaccio) — Private npm registry; 6.2 released. · area: devops-infra
- [Bun](https://bun.com/blog/bun-v1.2.23) — JavaScript runtime; 1.2.23 improves Node compatibility. · area: runtime
- [Ion](https://github.com/alshdavid/ion) — Embeddable JavaScript runtime for Rust programs. · area: runtime

## Worth learning next

- Postgres-backed job queues (pg-boss) vs Redis-backed ones for Node services.
- Scanning user uploads for malware in an Express or Nest backend.
- eBPF-based observability for Node event-loop latency in Kubernetes.

## Source

- Issue on the web: https://nodeweekly.com/issues/594
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1999b843c38f3f10)
