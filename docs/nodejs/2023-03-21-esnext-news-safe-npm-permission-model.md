---
title: "ES.next News: Safe npm install; Vite 4.2.0; Turbowatch (Nodemon alternative); Node.js permission model; optimizing npm scripts"
source: "ES.next News"
date: 2023-03-21
topic: nodejs
tags: [esnext-news, npm-security, permission-model, npm-scripts, vite]
link: ""
gmail_thread: "187048859d1c8da1"
---

## Summary

Socket launches "safe npm", a wrapper that checks packages during `npm install`, and the OpenJS Foundation reports that the Node.js permission model has been merged. The issue also covers Vite 4.2.0, Turbowatch as a Nodemon alternative for complex monorepos, and how npm script overhead was cut from about 400 ms to about 22 ms.

## Key takeaways

- Socket's safe npm wraps the `npm` command and screens installs for 11 kinds of risk, including malware, typosquats, install scripts, protestware and telemetry.
- The Node.js permission model, eight months in the making, lets you restrict access to resources such as the file system; details were promised for v19.9.0.
- Vite 4.2.0 replaces env variables in HTML files, supports ESM subpath imports and TypeScript 5, moves to esbuild 0.17 and exposes Rollup types from the vite package.
- Turbowatch is a TypeScript file watcher and task orchestrator with a Node.js API, aimed at monorepos with many dependent build steps rather than simple projects.
- npm scripts add roughly 400 ms of overhead per run; Marvin Hagemeister's optimisations brought that to about 22 ms.

## Links

- [Introducing "safe npm"](https://socket.dev/blog/introducing-safe-npm) — Socket's announcement of an npm wrapper that blocks risky packages at install time. (summary from the issue)
- [Vite 4.2.0 changelog](https://github.com/vitejs/vite/blob/main/packages/vite/CHANGELOG.md#420-2023-03-16) — Changelog entry for Vite 4.2.0 with HTML env replacement, sourcemap fixes, subpath imports and TypeScript 5 support. (summary from the issue)
- [Turbowatch](https://github.com/gajus/turbowatch/) — Repo for a fast file-change detector and task orchestrator for Node.js, positioned as a Nodemon alternative for complex workspaces. (summary from the issue)
- [Node.js security progress report: permission model merged](https://openjsf.org/blog/2023/03/13/node-js-security-progress-report-permission-model-merged/) — OpenJS update on February's Node security work, led by the merge of the permission model. (summary from the issue)
- [Speeding up the JavaScript ecosystem – npm scripts](https://marvinh.dev/blog/speeding-up-javascript-ecosystem-part-4/) — Part four of the series, cutting npm script startup overhead from about 400 ms to 22 ms. (summary from the issue)

## Packages and tools

- [Socket safe npm](https://socket.dev/) — npm wrapper that screens installs for malware, typosquats, install scripts and more. · area: security
- [vite](https://www.npmjs.com/package/vite) — Frontend build tool; 4.2.0 adds HTML env replacement, subpath imports and TS 5 support. · area: build-tooling
- [turbowatch](https://github.com/gajus/turbowatch/) — File watcher and task orchestrator with a Node.js API for monorepos. · area: build-tooling
- [nodemon](https://www.npmjs.com/package/nodemon) — Restarts Node apps on file changes; the baseline Turbowatch is compared with. · area: cli-terminal
- [Node.js](https://nodejs.org/) — Runtime; permission model merged to restrict file system and other resources. · area: runtime

## Worth learning next

- Try the Node permission model flags on a service to limit file-system access.
- Supply-chain checks in CI for npm installs.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/187048859d1c8da1)
