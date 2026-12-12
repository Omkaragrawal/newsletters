---
title: "Node Weekly #601: Did you know Node has a 'deprecate' method?"
source: "Node Weekly"
date: 2025-11-18
topic: nodejs
tags: [node-weekly, nodejs-releases, type-stripping, v8, npm]
link: "https://nodeweekly.com/issues/601"
gmail_thread: "19a97fea54c4f1e9"
---

## Summary

Node 25.2.0 marks type stripping as stable, with 25.2.1 reverting a `localStorage` change until Node 26, and Andy Wingo reviews recent years of V8 garbage collector work. The issue compares Electron and Tauri for a desktop app, covers automated npm token rotation after npm's token changes, and highlights `util.deprecate` for formally deprecating functions. Tool releases include Inquirer.js 13 (ESM-only, using Node's `styleText`), Globby 16, node-libcurl 5 with HTTP/3, and Marked 17.

## Key takeaways

- Type stripping is stable as of Node 25.2.0; the docs at `nodejs.org/api/typescript.html` describe what syntax it supports.
- Node 24.11.1 LTS fixes a `Buffer.allocUnsafe` bug.
- `util.deprecate(fn, msg, code)` wraps a function so callers get a one-time deprecation warning; `Error.captureStackTrace` is now a stage 2 TC39 proposal.
- Teams can automate npm token rotation in GitHub Actions if they can't move to trusted publishing yet.
- Inquirer.js 13 drops deprecations and Yoctocolors in favour of Node's built-in `styleText`; Globby 16 supports parent `.gitignore` files.
- node-libcurl 5 ships prebuilt binaries with HTTP/3 enabled on all platforms.

## Links

- [Node.js v25.2.1 (Current) Released](https://nodejs.org/en/blog/release/v25.2.1) — Reverts a `localStorage` spec-compliance change, deferring it to Node 26. (summary from the issue)
- [Node.js v25.2.0](https://nodejs.org/en/blog/release/v25.2.0) — The release that marked type stripping stable. (summary from the issue)
- [Node.js TypeScript docs](https://nodejs.org/api/typescript.html) — Reference for running TypeScript in Node with type stripping. (summary from the issue)
- [Comparing Electron vs. Tauri](https://www.dolthub.com/blog/2025-11-13-electron-vs-tauri/) — A team's evaluation of Rust-based Tauri as an Electron alternative, mostly positive. (summary from the issue)

### In brief

- [OpenJS security update, October 2025](https://openjsf.org/blog/openjs-security-update-oct-2025) — The foundation's security update, mostly about Node.js. (summary from the issue)
- [NestJS is bad, change my mind](https://www.reddit.com/r/node/comments/1ov6xrd/nestjs_is_bad_change_my_mind/) — A heated /r/node debate on NestJS's pros and cons. (summary from the issue)
- [Comparing programming language communities on Reddit](https://strzibny.name/blog/comparing-programming-language-communities-on-reddit) — Engagement figures show r/node doing well, even ahead of r/javascript. (summary from the issue)
- [Error.captureStackTrace docs](https://nodejs.org/api/errors.html#errorcapturestacktracetargetobject-constructoropt) — The Node API, dating to Node 4, for attaching stack traces to objects. (summary from the issue)
- [Error.captureStackTrace proposal](https://github.com/tc39/proposal-error-capturestacktrace) — The TC39 proposal, now at stage 2, to standardise it. (summary from the issue)
- [Node.js v24.11.1 (LTS)](https://nodejs.org/en/blog/release/v24.11.1) — Fixes a bug in `Buffer.allocUnsafe`. (summary from the issue)

### Articles

- [The last couple years in V8's garbage collector](https://wingolog.org/archives/2025/11/13/the-last-couple-years-in-v8s-garbage-collector) — A technical review of major V8 GC developments. (summary from the issue)
- [Automated npm secret rotation in GitHub Actions](https://michaelheap.com/rotate-all-npm-tokens-github-actions/) — Keeping npm publishing automation working after the token changes without trusted publishing. (summary from the issue)
- [npm classic token creation disabled](https://github.blog/changelog/2025-11-05-npm-security-update-classic-token-creation-disabled-and-granular-token-changes/) — The npm token changes that prompted the rotation approach. (summary from the issue)
- [How to 'Officially' Deprecate Methods with Node.js Utilities](https://www.stefanjudis.com/today-i-learned/deprecate-method-in-node-js/) — Using `util.deprecate` to mark functions as deprecated. (summary from the issue)
- [util.deprecate docs](https://nodejs.org/docs/latest/api/util.html#utildeprecatefn-msg-code-options) — API reference for the deprecation helper. (summary from the issue)
- [Tinyglobby: a success story in modernization and performance](https://e18e.dev/blog/tinyglobby-migration.html) — How migrating to tinyglobby modernised projects and improved performance. (summary from the issue)
- [The IndonesianFoods TEA Theft](https://www.endorlabs.com/learn/the-great-indonesian-tea-theft-analyzing-a-npm-spam-campaign) — Analysis of a large npm spam campaign. (summary from the issue)
- [Secure coding in JavaScript](https://stackoverflow.blog/2025/10/15/secure-coding-in-javascript/) — Practical tips for writing secure JavaScript. (summary from the issue)

### Code and tools

- [Inquirer.js](https://github.com/SBoudrias/Inquirer.js) — Interactive CLI prompts; 13.0 is ESM-only and uses Node's `styleText` instead of Yoctocolors. (summary from the issue)
- [Globby 16.0 release](https://github.com/sindresorhus/globby/releases/tag/v16.0.0) — Glob matching that adds negation-only patterns and parent `.gitignore` support. (summary from the issue)
- [node-libcurl](https://github.com/JCMais/node-libcurl) — libcurl bindings; 5.0 moves to libcurl 8.17 and enables HTTP/3 in prebuilt binaries. (summary from the issue)
- [node-libcurl changelog](https://github.com/JCMais/node-libcurl/blob/develop/CHANGELOG.md#500---2025-01-13) — Release notes for 5.0. (summary from the issue)
- [Ackee](https://ackee.electerious.com/) — Long-running self-hosted Node web analytics, now at 3.5. (summary from the issue)
- [Marked](https://marked.js.org/) — Fast Markdown parser and compiler, now at 17.0. (summary from the issue)
- [pnpm 10.22 release](https://github.com/pnpm/pnpm/releases/tag/v10.22.0) — Adds `trustPolicyExclude` to allow chosen packages despite trust policy. (summary from the issue)
- [MikroORM 6.6 released](https://mikro-orm.io/blog/mikro-orm-6-6-released) — More control over relation filters and private property accessors. (summary from the issue)
- [openai-node](https://github.com/openai/openai-node) — Official OpenAI library; 6.9 adds GPT-5.1. (summary from the issue)
- [GPT-5.1](https://openai.com/index/gpt-5-1/) — OpenAI's announcement of the model the SDK now supports. (summary from the issue)
- [ESLint v10.0.0 Alpha 0](https://eslint.org/blog/2025/11/eslint-v10.0.0-alpha.0-released/) — An early preview of ESLint 10's breaking changes. (summary from the issue)
- [LogTape 1.2 changelog](https://github.com/dahlia/logtape/blob/main/CHANGES.md#version-120) — Cross-runtime logging library release notes. (summary from the issue)
- [pg-boss 12.2 release](https://github.com/timgit/pg-boss/releases/tag/12.2.0) — Postgres-based job queue. (summary from the issue)
- [Mercurius](https://github.com/mercurius-js/mercurius) — GraphQL servers on Fastify, now at 16.6. (summary from the issue)
- [FoalTS 5.1 release notes](https://foalts.org/blog/2025/11/09/version-5.1-release-notes/) — Full-featured Node application framework. (summary from the issue)

### Elsewhere in the ecosystem

- [Visual Studio Code v1.106](https://code.visualstudio.com/updates/v1_106) — Selectable deleted code in diffs, inline suggestion snoozing and stable terminal IntelliSense. (summary from the issue)
- [Highlights from Git 2.52](https://github.blog/open-source/git/highlights-from-git-2-52/) — A small set of features including `git last-modified`. (summary from the issue)
- [Scripting LibreOffice with JavaScript](https://bojidar-bg.dev/blog/2025-11-11-wordle-libreoffice/) — Building a Wordle clone inside LibreOffice with JavaScript. (summary from the issue)
- [JavaScript Engines Zoo](https://zoo.js.org/) — A data grid of more than 100 JavaScript engines. (summary from the issue)
- [Visual Types](https://types.kitlangton.com/) — A visual guide to TypeScript's types. (summary from the issue)
- [UK homes hosting datacenters](https://www.bbc.co.uk/news/articles/c0rpy7envr5o) — A scheme placing small datacenters in homes to use their heat. (summary from the issue)
- [Rate limiting with Nginx](https://joshtronic.com/2025/11/09/rate-limiting-nginx/) — A quick recipe for request rate limiting in Nginx. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 25.2.0 marks type stripping stable, 24.11.1 fixes Buffer.allocUnsafe. · area: runtime
- [Electron](https://www.npmjs.com/package/electron) — Desktop framework compared with Tauri. · area: frontend-ui
- [Tauri](https://www.dolthub.com/blog/2025-11-13-electron-vs-tauri/) — Rust-based desktop app framework evaluated against Electron. · area: frontend-ui
- [NestJS](https://nestjs.com/) — Opinionated Node server framework debated on Reddit. · area: web-frameworks
- [tinyglobby](https://www.npmjs.com/package/tinyglobby) — Small, fast glob library many projects migrated to. · area: utilities
- [Inquirer.js](https://github.com/SBoudrias/Inquirer.js) — Interactive CLI prompts; 13.0 is ESM-only and uses styleText. · area: cli-terminal
- [yoctocolors](https://github.com/sindresorhus/yoctocolors) — Terminal colours library that Inquirer dropped. · area: cli-terminal
- [globby](https://github.com/sindresorhus/globby) — Glob matching; 16.0 adds negation-only patterns and parent .gitignore. · area: utilities
- [node-libcurl](https://github.com/JCMais/node-libcurl) — libcurl bindings; 5.0 enables HTTP/3. · area: http-networking
- [Ackee](https://github.com/electerious/Ackee) — Self-hosted Node analytics; 3.5 released. · area: observability
- [Umami](https://github.com/umami-software/umami) — Self-hosted analytics mentioned alongside Ackee. · area: observability
- [marked](https://marked.js.org/) — Markdown parser; 17.0 released. · area: utilities
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 10.22 adds trustPolicyExclude. · area: build-tooling
- [MikroORM](https://mikro-orm.io/) — TypeScript ORM; 6.6 adds relation filter control. · area: databases-orms
- [openai](https://github.com/openai/openai-node) — Official OpenAI SDK; 6.9 supports GPT-5.1. · area: ai-llm
- [ESLint](https://eslint.org/) — Linter; v10.0.0 alpha 0 released. · area: build-tooling
- [LogTape](https://github.com/dahlia/logtape) — Cross-runtime logging; 1.2 released. · area: observability
- [pg-boss](https://github.com/timgit/pg-boss) — Postgres job queue; 12.2 released. · area: messaging-queues
- [mercurius](https://github.com/mercurius-js/mercurius) — GraphQL adapter for Fastify; 16.6 released. · area: web-frameworks
- [FoalTS](https://foalts.org/) — Node application framework; 5.1 released. · area: web-frameworks

## Worth learning next

- Deprecation strategy for internal libraries: `util.deprecate`, deprecation codes and removal timelines.
- How V8's GC (generational, concurrent marking) affects latency in long-running Node services.
- Choosing between token rotation and trusted publishing for npm releases from CI.

## Source

- Issue on the web: https://nodeweekly.com/issues/601
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19a97fea54c4f1e9)
