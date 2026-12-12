---
title: "Node Weekly #628: npm install is (finally) getting safer"
source: "Node Weekly"
date: 2026-06-11
topic: nodejs
tags: [node-weekly, npm, supply-chain-security, esm, node-red, release-schedule]
link: "https://nodeweekly.com/issues/628"
gmail_thread: "19eb6c8c6d3e1049"
---

## Summary

GitHub confirms npm v12 will stop running dependency install scripts by default and will refuse git and remote-URL dependencies unless allowed, with npm 11.16 already warning about what would break. The issue also explains Node's new one-major-a-year release schedule, notes that 38% of popular packages now ship ESM, and flags upcoming security releases and more npm worms. Node-RED 5.0, Bonsai, DepsGuard and Commander.js 15 lead the tools.

## Key takeaways

- npm v12 skips preinstall, install and postinstall scripts unless approved through a new `npm approve-scripts` workflow; run npm 11.16.0 now to see warnings.
- npm v12 also stops resolving git and remote URL dependencies by default; `--allow-git` and `--allow-remote` turn them back on.
- From Node 27, Node ships one major per year plus a new alpha channel for testing.
- 38% of popular npm packages now expose ESM and 16% are ESM-only.
- Security releases for Node 26.x, 24.x and 22.x were scheduled for on or after June 17, top severity HIGH.
- Commander.js 15 is ESM-only (v14 maintained until May 2027); Cucumber.js 13 rebuilds its parallel runner on worker threads.

## Links

### Featured

- [Upcoming breaking changes for npm v12](https://github.blog/changelog/2026-06-09-upcoming-breaking-changes-for-npm-v12/) — GitHub explains that npm v12 will skip install scripts unless approved and stop resolving git and remote URLs by default. (summary from the issue)
- [npm 11.16.0 release](https://github.com/npm/cli/releases/tag/v11.16.0) — The release that warns about what npm v12 would block. (summary from the issue)
- [Node's New Release Schedule and Version Numbers Explained](https://nodejsdesignpatterns.com/blog/nodejs-release-schedule-changes/) — Luciano Mammino explains the move to one major a year from Node 27 and the new alpha channel. (summary from the issue)
- [ESM vs CJS in popular npm packages](https://github.com/wooorm/npm-esm-vs-cjs#data) — Titus Wormer's twice-yearly survey: 38% of popular packages expose ESM and 16% are ESM-only. (summary from the issue)

### In brief

- [June 2026 security releases](https://nodejs.org/en/blog/vulnerability/june-2026-security-releases) — Advance notice of fixes for Node 26.x, 24.x and 22.x, the worst rated HIGH. (summary from the issue)
- [IronWorm malware hits 36 npm packages](https://www.bleepingcomputer.com/news/security/new-ironworm-malware-hits-36-packages-in-npm-supply-chain-attack/) — BleepingComputer on the latest worm in the npm supply-chain attacks. (summary from the issue)
- [CERT vulnerability note VU#319816](https://www.kb.cert.org/vuls/id/319816) — A 2016 report that anticipated these npm worm problems. (summary from the issue)
- [Drizzle ORM can't publish to npm](https://x.com/DrizzleORM/status/2062629339556921581) — The Drizzle team is blocked by the registry's 100 MB package metadata limit. (summary from the issue)
- [drizzle-orm versions on npm](https://www.npmjs.com/package/drizzle-orm?activeTab=versions) — The versions tab showing about 1,400 published versions that need cleaning up. (summary from the issue)
- [npm tooling single-character bug](https://socket.dev/blog/npm-tooling-single-character-bug) — Socket on a bug that briefly flagged several one-character package names as security holders, now being rolled back. (summary from the issue)

### Articles

- [Uncovering the Magic Behind Playwright's Fixtures API](https://ivakin.dev/blog/how-playwright-fixtures-work) — Vladimir Ivakin explains how Playwright works out which fixtures a test needs from its function signature. (summary from the issue)
- [I Wish Deno Would Keep Doing What It Does Best](https://hackers.pub/@hongminhee/2026/i-wish-deno-would-keep-doing-what-it-does-best) — Hong Minhee argues Deno now follows the ecosystem instead of setting its agenda. (summary from the issue)
- [Creating a VS Code Agent Hook to Respond to File Changes](https://humanwhocodes.com/blog/2026/05/vscode-agent-hooks/) — Nicholas C. Zakas builds a VS Code agent hook that reacts when files change. (summary from the issue)

### Code and tools

- [Node-RED 5.0 released](https://nodered.org/blog/2026/06/09/version-5-0-released) — Nick O'Leary on the biggest editor overhaul yet: new sidebars, a dark theme, pausable debug output and Link calls from Function nodes. (summary from the issue)
- [Bonsai](https://danfry1.github.io/bonsai-js/) — Daniel Fry's sandboxed expression language for evaluating user-defined rules without `eval`. (summary from the issue)
- [Bonsai playground](https://danfry1.github.io/bonsai-js/playground) — Try Bonsai expressions in the browser. (summary from the issue)
- [DepsGuard](https://depsguard.com/) — Arnica's Rust tool that audits and rewrites npm, pnpm, Yarn and Bun configs to disable install scripts, enforce cooldowns and block provenance downgrades. (summary from the issue)
- [Commander.js 15.0 release](https://github.com/tj/commander.js/releases/tag/v15.0.0) — The CLI framework goes ESM-only, with v14 maintained until May 2027. (summary from the issue)
- [NodeAV 6.0](https://seydx.github.io/node-av/) — Direct access to FFmpeg's C APIs with minimal abstraction. (summary from the issue)
- [Neutralinojs 6.8 release notes](https://neutralino.js.org/docs/release-notes/framework#v680) — Better native drag and drop and a new default policy for `target="_blank"` links. (summary from the issue)
- [Juice 12.1](https://github.com/Automattic/juice) — Inlines CSS into HTML, mostly for email. (summary from the issue)
- [Projects using Juice](https://github.com/Automattic/juice/blob/master/PROJECTS.md) — List of projects built on Juice, such as MJML. (summary from the issue)
- [Cucumber.js 13.0 release](https://github.com/cucumber/cucumber-js/releases/tag/v13.0.0) — The parallel runtime is rebuilt on worker threads. (summary from the issue)
- [Kanel 4.0](https://github.com/kristiandupont/kanel) — Generates TypeScript types from a live Postgres database. (summary from the issue)
- [Envalid 8.2](https://github.com/af/envalid) — A library for validating environment variables. (summary from the issue)

### node_modules in 3D

- [Wander Around a Heap of Packages in node_modules](https://nesbitt.io/heap) — Andrew Nesbitt's interactive first-person browser walk through a node_modules folder. (summary from the issue)

## Packages and tools

- [npm](https://github.com/npm/cli) — Package manager; v12 disables install scripts and git/remote dependencies by default, 11.16 warns ahead of it. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; moving to one major a year from Node 27, security releases for 26.x, 24.x and 22.x. · area: runtime
- [drizzle-orm](https://www.npmjs.com/package/drizzle-orm) — TypeScript ORM blocked from publishing by npm's metadata size limit. · area: databases-orms
- [Playwright](https://www.npmjs.com/package/playwright) — Browser automation and testing; fixtures API explained. · area: testing
- [Deno](https://deno.com/) — JavaScript runtime discussed in an opinion piece. · area: runtime
- [Node-RED](https://nodered.org/) — Low-code flow programming tool; 5.0 overhauls the editor. · area: utilities
- [Bonsai](https://danfry1.github.io/bonsai-js/) — Sandboxed expression language for user-defined rules. · area: security
- [DepsGuard](https://depsguard.com/) — Hardens package manager configs against supply-chain attacks. · area: security
- [commander](https://github.com/tj/commander.js) — CLI framework; 15.0 is ESM-only. · area: cli-terminal
- [node-av](https://seydx.github.io/node-av/) — FFmpeg C API bindings for Node; 6.0 released. · area: utilities
- [Neutralinojs](https://neutralino.js.org/) — Lightweight desktop app framework; 6.8 released. · area: frontend-ui
- [juice](https://github.com/Automattic/juice) — Inlines CSS into HTML for email; 12.1 released. · area: utilities
- [@cucumber/cucumber](https://github.com/cucumber/cucumber-js) — BDD test runner; 13.0 runs parallel tests on worker threads. · area: testing
- [kanel](https://github.com/kristiandupont/kanel) — Generates TypeScript types from Postgres; 4.0 released. · area: databases-orms
- [envalid](https://github.com/af/envalid) — Environment variable validation; 8.2 released. · area: data-validation

## Worth learning next

- Prepare CI and Docker builds for npm v12: find which dependencies need install scripts and approve only those.
- Publishing dual or ESM-only packages as ESM adoption passes a third of popular packages.

## Source

- Issue on the web: https://nodeweekly.com/issues/628
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eb6c8c6d3e1049)
