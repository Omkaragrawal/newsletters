---
title: "ES.next News: Node v18.11.0; Rollup 3; Lerna v6; nvm v0.39.2; pnpm"
source: "ES.next News"
date: 2022-10-18
topic: nodejs
tags: [esnext-news, nodejs-releases, watch-mode, rollup, monorepos, package-managers]
link: ""
gmail_thread: "183eb3c35ecd2f4c"
---

## Summary

Node.js 18.11.0 leads the issue with a built-in `--watch` mode that reruns the entry point when files change. The rest is tooling releases: Rollup 3 with import assertions and better Node ESM defaults, Lerna 6 under Nrwl with caching and task pipelines, nvm 0.39.2, and an explainer on what makes pnpm fast and space-efficient.

## Key takeaways

- Node 18.11.0 adds `node --watch index.js` (restarts on file changes, like nodemon) and `--watch-path=./src` to choose watched paths; `--watch-path` only works on macOS and Windows.
- Node 18.11.0 also adds `FileHandle.readLines()` and default values for options in `util.parseArgs()`.
- Rollup 3 supports import assertions first-class and has better defaults for ESM interop on Node; there is a migration guide.
- Lerna 6 caches by default, supports remote caching, distributed task execution and task pipelines, adds pnpm support, `lerna add-caching`, `lerna repair` and a VS Code extension.
- nvm 0.39.2 is faster, supports Apple M1 and OpenBSD better, and `nvm install-latest-npm` works with npm 9.

## Links

- [Node v18.11.0](https://nodejs.org/en/blog/release/v18.11.0/) — Release notes for Node 18.11.0 with the new watch mode, `FileHandle.readLines()` and `util.parseArgs()` defaults. (summary from the issue)
- [util.parseArgs() (Shell scripting with Node.js)](https://exploringjs.com/nodejs-shell-scripting/ch_node-util-parseargs.html) — Book chapter explaining Node's built-in command-line argument parser. (summary from the issue)
- [Rollup 3.0.0 release](https://github.com/rollup/rollup/releases/tag/v3.0.0) — Release notes for Rollup 3 with import assertions and improved Node ESM interop defaults. (summary from the issue)
- [Migrating to Rollup 3](https://rollupjs.org/guide/en/#migration) — Rollup guide section on upgrading to version 3. (summary from the issue)
- [Lerna reborn – what's new in v6?](https://blog.nrwl.io/lerna-reborn-whats-new-in-v6-10aec6e9091c) — Nrwl's post on Lerna 6: caching by default, remote caching, task pipelines, pnpm support and new repair and caching commands. (summary from the issue)
- [nvm v0.39.2 release](https://github.com/nvm-sh/nvm/releases/tag/v0.39.2) — nvm release with performance work, better M1 and OpenBSD support and npm 9 compatibility. (summary from the issue)
- [What is pnpm and is it really so fast and space-efficient?](https://dev.to/stackblitz/what-is-pnpm-and-is-it-really-so-fast-and-space-efficient-29la) — StackBlitz post on why package managers exist and what sets pnpm apart. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 18.11.0 adds --watch, --watch-path, FileHandle.readLines() and parseArgs defaults. · area: runtime
- [nodemon](https://www.npmjs.com/package/nodemon) — File-watching restarter that Node's new watch mode resembles. · area: cli-terminal
- [rollup](https://github.com/rollup/rollup) — Module bundler; v3 adds import assertions and better Node ESM interop. · area: build-tooling
- [lerna](https://www.npmjs.com/package/lerna) — Monorepo tool; v6 adds default caching, remote caching, task pipelines and pnpm support. · area: build-tooling
- [prettier](https://www.npmjs.com/package/prettier) — Code formatter, now supported out of the box by Lerna 6. · area: build-tooling
- [nvm](https://github.com/nvm-sh/nvm) — Node version manager; 0.39.2 improves speed and platform support. · area: devops-infra
- [pnpm](https://pnpm.io/) — Fast, disk-efficient package manager explained in the pnpm article. · area: build-tooling

## Worth learning next

- Try `node --watch` in place of nodemon for local development of a Node service.
- Learn how pnpm's content-addressable store and symlinked node_modules save disk space.
- Evaluate Lerna 6 or Nx task caching for a backend monorepo.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/183eb3c35ecd2f4c)
