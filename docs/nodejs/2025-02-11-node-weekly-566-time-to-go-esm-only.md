---
title: "Node Weekly #566: Why it's time to go 'ESM only'"
source: "Node Weekly"
date: 2025-02-11
topic: nodejs
tags: [node-weekly, esm, typescript, require-esm, nodejs-releases]
link: "https://nodeweekly.com/issues/566"
gmail_thread: "194f58e94db9466e"
---

## Summary

The issue centres on ES modules: Axel Rauschmayer explains how to publish ESM-based npm packages with TypeScript, Anthony Fu argues packages should now drop CommonJS and go ESM-only, and unflagged `require(esm)` is being backported to Node 20. It also covers two LTS releases (22.14.0 and 20.18.3) and tools such as import-in-the-middle, an experimental FFI library, and ioredis 5.5.

## Key takeaways

- Node 22.14.0 LTS adds TypeScript support for code evaluated from stdin, a `--disable-sigusr1` flag, `assert.register()` and `t.assert.fileSnapshot()` in the test runner.
- Unflagged `require(esm)` is being backported to Node 20, which removes a major reason to keep shipping dual CJS/ESM packages.
- Node 20.18.3 marks import attributes and JSON modules as stable.
- pnpm 10.3 adds `strict-dep-builds`, which fails installs when dependencies have build scripts you haven't reviewed.
- import-in-the-middle (from the Node team) intercepts ES module loading, the ESM counterpart to require-in-the-middle used by APM tools.
- Puppeteer plus fluent-ffmpeg can turn CSS animations into MP4 without screen recording.

## Links

### Featured

- [How to Publish ESM-Based npm Packages with TypeScript](https://2ality.com/2025/02/typescript-esm-packages.html) — Axel Rauschmayer's guide to packaging ESM code for npm with TypeScript, with helpful tools (summary from the issue)
- [Node v22.14.0 (LTS) Released](https://nodejs.org/en/blog/release/v22.14.0) — LTS release with TypeScript for stdin code, `--disable-sigusr1`, `assert.register()` and file snapshots (summary from the issue)
- [PR: TypeScript support for stdin](https://github.com/nodejs/node/pull/56359) — Node PR enabling type stripping for code piped via stdin (summary from the issue)
- [PR: --disable-sigusr1](https://github.com/nodejs/node/pull/56441) — Node PR adding a flag to stop SIGUSR1 from starting the inspector (summary from the issue)
- [PR: assert.register()](https://github.com/nodejs/node/pull/56434) — Node PR for registering custom assertions (summary from the issue)
- [PR: t.assert.fileSnapshot()](https://github.com/nodejs/node/pull/56459) — Node PR adding file-based snapshots to the test runner (summary from the issue)

### In brief

- [Headless HTML-to-video gist](https://gist.github.com/peterc/8a8ac6e25904c9aee28a325c0f24d392) — Uses Puppeteer and fluent-ffmpeg to render CSS animations on a page into MP4 (summary from the issue)
- [Monaspace v1.200 release](https://github.com/githubnext/monaspace/releases/tag/v1.200) — GitHub's coding font family adds Nerd Fonts support, glyphs and ligatures (summary from the issue)
- [Monaspace](https://monaspace.githubnext.com/) — Site for the Monaspace font family (summary from the issue)
- [PR: unflagged require(esm) backport to Node 20](https://github.com/nodejs/node/pull/56927) — Backports `require()` of ES modules without a flag to Node 20 (summary from the issue)
- [Why to Move On to 'ESM-Only'](https://antfu.me/posts/move-on-to-esm-only) — Anthony Fu argues it's time for packages to drop CommonJS (summary from the issue)
- [Node v20.18.3 (LTS) Released](https://nodejs.org/en/blog/release/v20.18.3) — Import attributes and JSON modules become stable on Node 20 (summary from the issue)

### Articles

- [A Checklist for Your tsconfig.json](https://2ality.com/2025/01/tsconfig-json.html) — Axel Rauschmayer's list of settings to review in a tsconfig (summary from the issue)
- [Do I Need This Node Dependency?](https://brianmuenzenmeyer.com/posts/2024-do-i-need-this-node-dependency/) — Brian Muenzenmeyer on judging whether a dependency is worth adding, given what Node now has built in (summary from the issue)
- [How to Write Cypress Tests That Don't Suck](https://spin.atomicobject.com/write-cypress-tests-that-dont-suck/) — Jonathan Chaffer's practical advice for maintainable Cypress tests (summary from the issue)

### Code and tools

- [import-in-the-middle](https://github.com/nodejs/import-in-the-middle) — Node team's interceptor for ES module loading (summary from the issue)
- [ffast](https://github.com/just-js/ffast) — Experimental FFI library for Node that doesn't need libffi (summary from the issue)
- [Human Regex](https://github.com/rajibola/human-regex) — Builds regular expressions with an English-like fluent API (summary from the issue)
- [Magic Regexp](https://regexp.dev/) — Alternative readable regex builder mentioned alongside (summary from the issue)
- [Super Expressive](https://github.com/francisrstokes/super-expressive) — Another readable regex builder (summary from the issue)
- [Pundit-TS](https://github.com/fatihky/pundit-ts) — Type-safe RBAC and ABAC authorization inspired by Ruby's Pundit (summary from the issue)
- [Pundit (Ruby)](https://github.com/varvet/pundit) — The Ruby library that inspired Pundit-TS (summary from the issue)
- [web-worker](https://github.com/developit/web-worker) — Consistent Web Workers across browser and Node (on worker_threads); 1.5 (summary from the issue)
- [fast-folder-size](https://github.com/simoneb/fast-folder-size) — CLI and module for calculating directory sizes (summary from the issue)
- [ioredis](https://github.com/redis/ioredis) — Full-featured Redis client; 5.5 (summary from the issue)
- [remove-unused-vars](https://github.com/webpro-nl/remove-unused-vars) — Lars Kappert's experimental tool for removing unused variables (summary from the issue)
- [pnpm 10.3 release](https://github.com/pnpm/pnpm/releases/tag/v10.3.0) — Adds `strict-dep-builds` to fail on unreviewed dependency build scripts (summary from the issue)
- [Express Zod API](https://github.com/RobinTail/express-zod-api) — Express APIs with Zod schema validation and middleware; 22.8 (summary from the issue)
- [Mongoose 8.10 release](https://github.com/Automattic/mongoose/releases/tag/8.10.0) — MongoDB object modeling release (summary from the issue)
- [Typegoose](https://github.com/typegoose/typegoose) — Define Mongoose models as TypeScript classes; 12.11 (summary from the issue)
- [Jasmine 5.6 release notes](https://github.com/jasmine/jasmine/blob/main/release_notes/5.6.0.md) — Testing framework for browsers and Node (summary from the issue)
- [Globby](https://github.com/sindresorhus/globby) — User-friendly glob matching; 14.1 (summary from the issue)

### Elsewhere in JavaScript

- [Seven ways to break up long tasks](https://macarthur.me/posts/long-tasks/) — Alex MacArthur surveys techniques for splitting long-running JavaScript work (summary from the issue)
- [Beej's Guide to Git](https://beej.us/guide/bggit/) — Free guide taking you from Git beginner to expert (summary from the issue)
- [New Nx experience for TypeScript monorepos](https://nx.dev/blog/new-nx-experience-for-typescript-monorepos) — Faster Nx workspaces with better TypeScript editor support (summary from the issue)
- [Angular: The Documentary](https://www.youtube.com/watch?v=cRC9DlH45lA) — Documentary on Angular from the makers of the Node.js documentary (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 22.14.0 and 20.18.3 LTS releases, require(esm) backported to 20. · area: runtime
- [TypeScript](https://www.npmjs.com/package/typescript) — Used to publish ESM packages. · area: build-tooling
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Browser automation used for HTML-to-video. · area: testing
- [fluent-ffmpeg](https://www.npmjs.com/package/fluent-ffmpeg) — ffmpeg wrapper used to encode the video. · area: utilities
- [Monaspace](https://github.com/githubnext/monaspace) — Coding font family; v1.200 adds Nerd Fonts. · area: utilities
- [Cypress](https://www.npmjs.com/package/cypress) — End-to-end test framework. · area: testing
- [import-in-the-middle](https://github.com/nodejs/import-in-the-middle) — ESM load interceptor. · area: observability
- [require-in-the-middle](https://www.npmjs.com/package/require-in-the-middle) — CommonJS load interceptor. · area: observability
- [ffast](https://github.com/just-js/ffast) — Experimental FFI for Node. · area: runtime
- [human-regex](https://github.com/rajibola/human-regex) — English-like regex builder. · area: utilities
- [magic-regexp](https://regexp.dev/) — Readable regex builder. · area: utilities
- [super-expressive](https://github.com/francisrstokes/super-expressive) — Readable regex builder. · area: utilities
- [pundit-ts](https://github.com/fatihky/pundit-ts) — Type-safe authorization policies. · area: security
- [web-worker](https://github.com/developit/web-worker) — Cross-environment Web Workers; 1.5. · area: runtime
- [fast-folder-size](https://github.com/simoneb/fast-folder-size) — Directory size calculation. · area: cli-terminal
- [ioredis](https://github.com/redis/ioredis) — Redis client; 5.5. · area: databases-orms
- [remove-unused-vars](https://github.com/webpro-nl/remove-unused-vars) — Removes unused variables. · area: build-tooling
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 10.3 adds strict-dep-builds. · area: build-tooling
- [express-zod-api](https://github.com/RobinTail/express-zod-api) — Zod-validated Express APIs; 22.8. · area: web-frameworks
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 8.10. · area: databases-orms
- [@typegoose/typegoose](https://github.com/typegoose/typegoose) — Mongoose models as classes; 12.11. · area: databases-orms
- [jasmine](https://github.com/jasmine/jasmine) — Test framework; 5.6. · area: testing
- [globby](https://github.com/sindresorhus/globby) — Glob matching; 14.1. · area: utilities
- [Nx](https://nx.dev/) — Monorepo build system. · area: build-tooling

## Worth learning next

- Plan an ESM-only release for an internal package now that require(esm) covers Node 20 and 22.
- How APM agents hook modules with import-in-the-middle and the ESM loader hooks.
- pnpm's build-script allowlisting for safer CI installs.

## Source

- Issue on the web: https://nodeweekly.com/issues/566
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/194f58e94db9466e)
