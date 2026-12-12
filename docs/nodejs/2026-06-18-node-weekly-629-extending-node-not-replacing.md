---
title: "Node Weekly #629: Extending Node instead of replacing it"
source: "Node Weekly"
date: 2026-06-18
topic: nodejs
tags: [node-weekly, security-releases, nub, babel, supply-chain-security, linting]
link: "https://nodeweekly.com/issues/629"
gmail_thread: "19edbcaee630c593"
---

## Summary

Nub launches as a toolkit that sits on top of your existing Node and package manager, adding fuller TypeScript support, faster and safer installs and better `.env` handling instead of replacing the runtime. Node ships security releases across three lines fixing eleven vulnerabilities, Babel 8.0 goes ESM-only, and a developer describes a backdoored Node project handed over in a fake LinkedIn job offer. The tools section covers Nodemailer 9, zod-compiler, eslint-plugin-unicorn 67 and a long list of releases including Playwright 1.61 and Nx 23.

## Key takeaways

- Node 26.3.1, 24.17.0 and 22.23.0 fix eleven vulnerabilities, two high severity (TLS hostname normalisation and WebCrypto), and bundle Undici 8.5.0 with its own security fixes; upgrade all three lines.
- Babel 8.0 is ESM-only, ships its own TypeScript types and no longer targets ES5/CommonJS by default.
- pnpm no longer expands environment variables in repository-level `.npmrc` files, a change worth checking in CI setups that inject tokens this way.
- A fake recruiter asked a developer to debug a Node repo with a backdoor in its dependencies; never run untrusted take-home projects outside a sandbox.
- Nodemailer 9.0 validates TLS by default when fetching remote content; Playwright 1.61 adds passkey testing and a WebStorage API.
- zod-compiler rewrites Zod schemas at build time into tree-shakeable validators while keeping the Zod API.

## Links

### Featured

- [Nub: An All-in-One Toolkit That Augments Node](https://nubjs.com/blog/introducing-nub) — Colin McDonnell and others introduce Nub, which adds fuller TypeScript support, faster and safer installs and better `.env` handling on top of your existing Node. (summary from the issue)
- [Node.js 26.3.1 security release](https://nodejs.org/en/blog/release/v26.3.1) — Security releases across three Node lines fix eleven vulnerabilities, two of them high severity. (summary from the issue)
- [Node.js 24.17.0 (LTS)](https://nodejs.org/en/blog/release/v24.17.0) — The LTS line's security release. (summary from the issue)
- [Node.js 22.23.0 (LTS)](https://nodejs.org/en/blog/release/v22.23.0) — The older LTS line's security release. (summary from the issue)
- [June 2026 security releases](https://nodejs.org/en/blog/vulnerability/june-2026-security-releases) — The advisory listing the vulnerabilities fixed. (summary from the issue)
- [Commit: TLS hostname normalisation fix](https://github.com/nodejs/node/commit/ebda73470d) — The fix for one of the two high-severity bugs. (summary from the issue)
- [WebCrypto docs](https://nodejs.org/api/webcrypto.html) — Node's Web Crypto API reference, area of the other high-severity bug. (summary from the issue)
- [Undici 8.5.0 release](https://github.com/nodejs/undici/releases/tag/v8.5.0) — The bundled HTTP client release with its own security advisories, included in these Node releases. (summary from the issue)

### In brief

- [Upcoming breaking changes for npm v12](https://github.blog/changelog/2026-06-09-upcoming-breaking-changes-for-npm-v12/) — npm is preparing to disable install scripts by default. (summary from the issue)
- [Install script allowlists](https://nesbitt.io/2026/06/05/install-script-allowlists.html) — Andrew Nesbitt compares how other tools and ecosystems allow-list install scripts. (summary from the issue)
- [Iroh 1.0](https://www.iroh.computer/blog/v1) — A Rust peer-to-peer encrypted networking stack that traverses NAT and firewalls. (summary from the issue)
- [Iroh JavaScript bindings](https://docs.iroh.computer/languages/javascript) — Docs for Iroh's official Node bindings. (summary from the issue)
- [Babel 8.0.0 released](https://babeljs.io/blog/2026/06/16/8.0.0/) — A modernisation release: ESM-only, bundled TypeScript types, and no ES5/CommonJS output by default. (summary from the issue)

### Articles

- [Shipping psql Without psql](https://neon.com/blog/shipping-psql-without-psql) — Neon's Vadim Kharitonov on building a pure-TypeScript psql-like client into its Node CLI with AI, a conformance harness and a security review. (summary from the issue)
- [A Backdoor in a LinkedIn Job Offer](https://roman.pt/posts/linkedin-backdoor/) — Roman Imankulov describes a fake recruiter whose Node debugging task hid a backdoor in its dependencies, using real people's identities. (summary from the issue)
- [What are Git Worktrees, And Why Should I Use Them?](https://github.blog/ai-and-ml/github-copilot/what-are-git-worktrees-and-why-should-i-use-them/) — Cassidy Williams explains git worktrees and why AI agent workflows have revived them. (summary from the issue)
- [Setting Node and pnpm Versions in Cloudflare Workers Programmatically](https://senhongo.com/blog/cloudflare-workers-node-pnpm/) — Sen Hongo lists the pitfalls of pinning Node and pnpm versions in Cloudflare Workers builds. (summary from the issue)
- [Wasp TypeScript spec](https://wasp.sh/blog/2026/06/15/wasp-typescript-spec) — Wasp replaces its `.wasp` DSL with a TypeScript-based spec for full-stack logic. (summary from the issue)
- [Why pnpm No Longer Expands Environment Variables in .npmrc](https://pnpm.io/blog/2026/06/11/env-variables-in-repository-npmrc) — Zoltan Kochan explains why pnpm stopped expanding env vars in repository-level `.npmrc` files. (summary from the issue)

### Code and tools

- [Nodemailer 9.0](https://nodemailer.com/) — The long-standing email library for SMTP, SES or Sendmail now validates TLS by default when fetching remote content. (summary from the issue)
- [zod-compiler](https://github.com/gajus/zod-compiler) — A build-time plugin for Vite, webpack and others that compiles Zod schemas into optimised, tree-shakeable validators. (summary from the issue)
- [Node Telegram Bot API releases](https://github.com/yagop/node-telegram-bot-api/releases) — 1.0/1.1 rewrite the library in TypeScript, go ESM-only and support Bot API 10.1. (summary from the issue)
- [eslint-plugin-unicorn 67.0](https://github.com/sindresorhus/eslint-plugin-unicorn) — 200+ ESLint rules from Sindre Sorhus and others. (summary from the issue)
- [unicorn rule: comment-content](https://github.com/sindresorhus/eslint-plugin-unicorn/blob/main/docs/rules/comment-content.md) — A new rule for checking comment text. (summary from the issue)
- [unicorn rule: max-nested-calls](https://github.com/sindresorhus/eslint-plugin-unicorn/blob/main/docs/rules/max-nested-calls.md) — A new rule limiting nested call depth. (summary from the issue)
- [unicorn rule: prefer-temporal](https://github.com/sindresorhus/eslint-plugin-unicorn/blob/main/docs/rules/prefer-temporal.md) — A new rule that prefers Temporal over Date. (summary from the issue)
- [XO 3.0 release](https://github.com/xojs/xo/releases/tag/v3.0.0) — The zero-config opinionated ESLint wrapper, which includes eslint-plugin-unicorn. (summary from the issue)
- [Playwright 1.61 release notes](https://playwright.dev/docs/release-notes#version-161) — Adds passkey registration and testing and a WebStorage API. (summary from the issue)
- [Playwright WebStorage API](https://playwright.dev/docs/api/class-webstorage) — Reference for reading and writing `localStorage` and `sessionStorage` in tests. (summary from the issue)
- [ESLint v10.5.0 released](https://eslint.org/blog/2026/06/eslint-v10.5.0-released/) — Five core rules now report narrower code ranges so they don't hide other problems. (summary from the issue)
- [Axios 1.18.0 release](https://github.com/axios/axios/releases/tag/v1.18.0) — Security fixes and hardening for the HTTP client. (summary from the issue)
- [node-gyp 13.0](https://github.com/nodejs/node-gyp) — The cross-platform native addon build tool. (summary from the issue)
- [graphql-js 17.0](https://github.com/graphql/graphql-js) — The reference GraphQL implementation for JavaScript. (summary from the issue)
- [Faker 10.5](https://github.com/faker-js/faker) — Generates realistic fake data for tests and development. (summary from the issue)
- [Nx 23.0 release](https://github.com/nrwl/nx/releases/tag/23.0.0) — The build system for TypeScript and polyglot monorepos. (summary from the issue)
- [BSON Parser 7.3](https://github.com/mongodb/js-bson) — MongoDB's BSON parser library. (summary from the issue)

## Packages and tools

- [Nub](https://nubjs.com/) — Toolkit that augments Node with TypeScript, install and .env features. · area: runtime
- [Node.js](https://nodejs.org/) — Runtime; 26.3.1, 24.17.0 and 22.23.0 fix eleven vulnerabilities. · area: runtime
- [undici](https://github.com/nodejs/undici) — Node's HTTP client; 8.5.0 fixes security advisories. · area: http-networking
- [npm](https://github.com/npm/cli) — Package manager preparing to disable install scripts by default. · area: build-tooling
- [Iroh](https://www.iroh.computer/) — Rust peer-to-peer encrypted networking with Node bindings; 1.0 released. · area: http-networking
- [@babel/core](https://babeljs.io/) — JavaScript compiler; 8.0 is ESM-only with built-in types. · area: build-tooling
- [Neon](https://neon.com/) — Serverless Postgres whose Node CLI gained a pure-TypeScript psql client. · area: databases-orms
- [pnpm](https://pnpm.io/) — Package manager that no longer expands env vars in repository .npmrc. · area: build-tooling
- [Wasp](https://wasp.sh/) — Full-stack framework now specified in TypeScript. · area: web-frameworks
- [nodemailer](https://nodemailer.com/) — Email sending library; 9.0 validates TLS by default. · area: messaging-queues
- [zod-compiler](https://github.com/gajus/zod-compiler) — Compiles Zod schemas into fast validators at build time. · area: data-validation
- [node-telegram-bot-api](https://github.com/yagop/node-telegram-bot-api) — Telegram Bot API client; 1.0 rewrite in TypeScript, ESM-only. · area: utilities
- [eslint-plugin-unicorn](https://github.com/sindresorhus/eslint-plugin-unicorn) — Large ESLint rule set; 67.0 adds comment, nesting and Temporal rules. · area: build-tooling
- [xo](https://github.com/xojs/xo) — Zero-config ESLint wrapper; 3.0 released. · area: build-tooling
- [Playwright](https://playwright.dev/) — Browser testing; 1.61 adds passkeys and WebStorage API. · area: testing
- [eslint](https://www.npmjs.com/package/eslint) — Linter; 10.5 narrows reported ranges for five rules. · area: build-tooling
- [axios](https://github.com/axios/axios) — HTTP client; 1.18.0 security hardening. · area: http-networking
- [node-gyp](https://github.com/nodejs/node-gyp) — Native addon build tool; 13.0 released. · area: build-tooling
- [graphql](https://github.com/graphql/graphql-js) — GraphQL reference implementation; 17.0 released. · area: web-frameworks
- [@faker-js/faker](https://github.com/faker-js/faker) — Fake data generator; 10.5 released. · area: testing
- [nx](https://github.com/nrwl/nx) — Monorepo build system; 23.0 released. · area: build-tooling
- [bson](https://github.com/mongodb/js-bson) — BSON parser; 7.3 released. · area: databases-orms

## Worth learning next

- How Node's security release process works and how to roll patches through several LTS lines quickly.
- Safe handling of untrusted repos (containers, dev VMs) given job-offer malware campaigns.
- Babel 8 migration for projects still relying on CommonJS output.

## Source

- Issue on the web: https://nodeweekly.com/issues/629
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19edbcaee630c593)
