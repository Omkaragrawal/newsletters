---
title: "ES.next News: WebGPU in Chrome 113; ESLint v8.40.0; Node v20.1.0; npm package signatures; Nx 16"
source: "ES.next News"
date: 2023-05-09
topic: nodejs
tags: [esnext-news, nodejs-releases, npm-security, monorepos, webgpu]
link: ""
gmail_thread: "18800ab121013322"
---

## Summary

Chrome 113 turns on WebGPU, and Node 20.1.0 adds recursive `readdir`/`opendir` and several test-runner improvements. npm has stopped signing packages with PGP in favour of ECDSA registry signatures, and Nx 16 moves its packages from the `@nrwl` scope to `@nx`; ESLint 8.40 rounds it out.

## Key takeaways

- WebGPU in Chrome 113 exposes modern GPU rendering and general-purpose compute, beyond what WebGL offers; at the time only Chrome and Edge had it on by default.
- Node 20.1.0 adds a `recursive` option to `fs.readdir` and `fs.opendir` and a mode flag for `fs.cp` copy behaviour.
- The Node test runner gains `testNamePatterns` in the run API, before hooks per test and merged coverage reports.
- Since 2 May 2023 npm no longer adds PGP registry signatures; verify packages with the ECDSA signatures used since July 2022 (for example `npm audit signatures`).
- Nx 16 renames its npm scope to `@nx`, adds Deno standalone apps and edge deployment, Cypress feature testing and better project and task graph views.
- ESLint 8.40.0 adds the `omitLastInOneLineClassBody` option to the `semi` rule.

## Links

- [New in Chrome 113: WebGPU API](https://developer.chrome.com/en/blog/new-in-chrome-113/#webgpu) — Chrome's release post introducing WebGPU for GPU rendering and compute on the web. (summary from the issue)
- [Can I use: WebGPU](https://caniuse.com/webgpu) — Browser support table for WebGPU. (summary from the issue)
- [ESLint v8.40.0 released](https://eslint.org/blog/2023/05/eslint-v8.40.0-released/) — Release post; the highlight is a new option for the `semi` rule. (summary from the issue)
- [Node v20.1.0 (Current)](https://nodejs.org/en/blog/release/v20.1.0) — Release notes with recursive readdir/opendir, cp mode flags and test-runner additions. (summary from the issue)
- [npm packages are no longer signed with PGP signatures](https://github.blog/changelog/2023-05-02-npm-packages-are-no-longer-signed-with-pgp-signatures/) — GitHub changelog on retiring PGP registry signatures in favour of ECDSA. (summary from the issue)
- [Nx 16 is here](https://blog.nrwl.io/nx-16-is-here-69584ec87053#68c6) — Nrwl's release post on the scope rename, Deno and edge support, Cypress feature testing and graph tooling. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 20.1.0 adds recursive readdir/opendir and test-runner features. · area: runtime
- [eslint](https://www.npmjs.com/package/eslint) — Linter; 8.40.0 adds a new semi rule option. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Registry stops PGP signing; ECDSA signatures remain for verification. · area: security
- [Nx](https://github.com/nrwl/nx) — Monorepo build system; 16 renames the scope to @nx and adds Deno and edge support. · area: build-tooling
- [cypress](https://www.npmjs.com/package/cypress) — End-to-end test tool, now with feature testing support in Nx 16. · area: testing

## Worth learning next

- Add `npm audit signatures` to CI to verify registry signatures.
- Use the Node 20 recursive `readdir` in place of glob helpers for simple tree walks.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18800ab121013322)
