---
title: "ES.next News: Vite v2.4.0; pnpm vs. Yarn 2; Global Scope"
source: "ES.next News"
date: 2021-07-13
topic: nodejs
tags: [esnext-news, javascript, build-tools, package-managers, pnpm]
link: ""
gmail_thread: "17aa001f89c5890c"
---

## Summary

A very short issue with two items: the changelog for the Vite 2.4.0 build tool, and Orta Therox explaining why pnpm, not Yarn 2, is his successor to Yarn 1. The rest of the issue is a sponsor slot for an online JavaScript conference.

## Key takeaways

- Vite 2.4.0 shipped on 2021-07-05; the full list of changes is in the Vite package changelog on GitHub.
- Orta picks pnpm as the move from Yarn 1, rather than Yarn 2 (Berry) and its Plug'n'Play model.
- pnpm keeps a classic `node_modules` layout built from symlinks into a shared, content-addressed store, which saves disk space and keeps dependencies strict.
- If you are still on Yarn 1, both pnpm and Yarn 2+ are maintained paths forward; try each on a branch before switching.

## Links

- [Vite v2.4.0 changelog](https://github.com/vitejs/vite/blob/main/packages/vite/CHANGELOG.md#240-2021-07-05) — The Vite changelog entry for the 2.4.0 release of the frontend build tool. (summary from the issue)
- [pnpm is my successor to Yarn 1](https://orta.io/notes/js/pnpm-succeeds-yarn-1) — Orta Therox explains why he moved from Yarn 1 to pnpm instead of Yarn 2. (summary from the issue)

## Packages and tools

- [vite](https://github.com/vitejs/vite) — Frontend build tool and dev server; 2.4.0 released. · area: build-tooling
- [pnpm](https://www.npmjs.com/package/pnpm) — Disk-efficient package manager, proposed as the successor to Yarn 1. · area: build-tooling
- [yarn](https://www.npmjs.com/package/yarn) — Package manager; Yarn 2 is compared with pnpm as a way off Yarn 1. · area: build-tooling

## Worth learning next

- Compare pnpm workspaces with npm and Yarn workspaces for a Node.js monorepo.
- How strict dependency layouts catch phantom dependencies.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17aa001f89c5890c)
