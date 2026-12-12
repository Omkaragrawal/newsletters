---
title: "ES.next News: EOL of Node.js 12; npm 8.8.0; building bundler; ShadowRealm"
source: "ES.next News"
date: 2022-05-03
topic: nodejs
tags: [esnext-news, nodejs-releases, npm, monorepo, bundlers]
link: ""
gmail_thread: "1808a0f8df03d5cd"
---

## Summary

Node.js 12, the last version without ES module support from the start, has reached end-of-life. The issue also covers npm 8.8.0's `--install-links` option, Google's Wireit for smarter package.json scripts, Christoph Nakazawa's guide to building a JavaScript bundler, and Salesforce's introduction to the stage 3 ShadowRealm proposal.

## Key takeaways

- Node.js 12 is end-of-life; every supported Node version now has ESM support from its first release, a milestone for ESM adoption.
- npm 8.8.0 adds `--install-links`, which installs `file:` dependencies as real copies instead of symlinks.
- Wireit keeps using `npm run` but adds dependencies between scripts (run in parallel), watch mode, skipping fresh scripts, and local or GitHub Actions caching; it works with single packages and workspaces.
- Wireit scripts are configured in a `wireit` section of package.json with `command`, `files`, `output` and `dependencies`.
- A bundler's core steps: find files efficiently, resolve the dependency graph, serialise the bundle, run it with a small runtime, and compile files in parallel.
- ShadowRealm is a stage 3 proposal for evaluating code dynamically in an isolated realm, a safer alternative to `eval()`.

## Links

- [Node.js releases](https://nodejs.org/en/about/releases/) — Node's release schedule page, now listing Node.js 12 as end-of-life. (summary from the issue)
- [npm 8.8.0 release](https://github.com/npm/cli/releases/tag/v8.8.0) — Release notes for npm 8.8.0 with the new `--install-links` option. (summary from the issue)
- [Wireit](https://github.com/google/wireit) — Google's repo for a tool that upgrades npm scripts with dependencies, caching and watch mode. (summary from the issue)
- [Building a JavaScript bundler](https://cpojer.net/posts/building-a-javascript-bundler) — Christoph Nakazawa walks step by step through writing a bundler, from file discovery to parallel compilation. (summary from the issue)
- [Introducing ShadowRealm](https://developer.salesforce.com/blogs/2022/04/introducing-shadowrealm) — Salesforce developers introduce the stage 3 ShadowRealm proposal for isolated code evaluation. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; version 12 reached end-of-life. · area: runtime
- [npm](https://github.com/npm/cli) — Package manager CLI; 8.8.0 adds `--install-links` for `file:` dependencies. · area: build-tooling
- [wireit](https://github.com/google/wireit) — Makes npm scripts incremental, parallel, cached and watchable. · area: build-tooling

## Worth learning next

- Audit services still on Node 12 or 14 and plan upgrades to a supported LTS.
- Try Wireit or a similar task runner to cache builds and tests in a monorepo CI.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1808a0f8df03d5cd)
