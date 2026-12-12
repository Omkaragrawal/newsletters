---
title: "Node Weekly #593: pnpm adds support for delayed dependency updates"
source: "Node Weekly"
date: 2025-09-16
topic: nodejs
tags: [node-weekly, supply-chain-security, pnpm, nodejs-releases, express]
link: "https://nodeweekly.com/issues/593"
gmail_thread: "1995378faad1f206"
---

## Summary

pnpm 10.16 adds a minimum release age for dependencies, a direct defence against the wave of short-lived malicious npm versions, which this week also hit `@ctrl/tinycolor` and about 40 other packages with a token-stealing payload. Node 24.8.0 lets Chrome DevTools inspect HTTP/2 calls and ships npm 11.6. The issue also covers setting up Express 5 for production, the state of native QUIC in Node, Node's test runner with TypeScript and React, and how `bun install` is so fast.

## Key takeaways

- pnpm 10.16's `minimumReleaseAge` holds back freshly published versions, giving time for malicious releases to be caught and pulled.
- The `@ctrl/tinycolor` compromise spread to about 40 packages and ran a secrets scanner that exfiltrated tokens; rotate CI and npm tokens if affected.
- Node 24.8.0 adds DevTools inspection of outgoing HTTP/2 requests, crypto improvements and npm 11.6.
- Electron 38 moves to Node 22.18 (type stripping on by default) and Chromium 140.
- Native QUIC support in Node may land first in Node 25 after a long effort.
- jsdom 27, Undici 7.16, LogTape 1.1 and Feedsmith 2.0 shipped; openapi-typescript-server generates type-safe servers from OpenAPI.

## Links

- [Node.js v24.8.0 (Current) Released](https://nodejs.org/en/blog/release/v24.8.0) — Adds Chrome DevTools inspection of HTTP/2 calls, crypto improvements and npm 11.6. (summary from the issue)
- [pnpm 10.16](https://pnpm.io/blog/releases/10.16) — Adds a minimum release age setting so newly published dependency versions are not installed straight away. (summary from the issue)

### In brief

- [npm author Qix compromised in major supply chain attack](https://socket.dev/blog/npm-author-qix-compromised-in-major-supply-chain-attack) — Recap of last week's large npm compromise. (summary from the issue)
- [tinycolor supply chain attack affects 40 packages](https://socket.dev/blog/tinycolor-supply-chain-attack-affects-40-packages) — A follow-on attack on `@ctrl/tinycolor` and others that installed a secrets scanner and exfiltrated tokens. (summary from the issue)
- [@ctrl/tinycolor and 40+ npm packages compromised](https://www.stepsecurity.io/blog/ctrl-tinycolor-and-40-npm-packages-compromised) — StepSecurity's technical breakdown of the payload. (summary from the issue)
- [Electron 38](https://www.electronjs.org/blog/electron-38-0) — Upgrades to Node 22.18 and Chromium 140. (summary from the issue)
- [The Node.js Handbook (2025 Edition)](https://flaviocopes.com/the-nodejs-handbook-2025-edition/) — An updated edition of a free Node handbook first published in 2018. (summary from the issue)

### Articles

- [Oh No, Not Again: A Meditation on npm Supply Chain Attacks](https://tane.dev/2025/09/oh-no-not-again...-a-meditation-on-npm-supply-chain-attacks/) — Argues npm has become the easiest way to ship malware and blames its custodian, Microsoft. (summary from the issue)
- [How To Set-Up Express.js 5 for Production in 2025](https://www.reactsquad.io/blog/how-to-set-up-express-5-in-2025) — Express 5 with TypeScript, ESLint, Prettier, a file structure and logging. (summary from the issue)
- [Automating the Release Process for a Desktop App with GitHub Actions](https://www.dolthub.com/blog/2025-09-11-automating-desktop-release-process/) — How DoltHub automated releases of its Electron-based workbench. (summary from the issue)
- [Dolt Workbench workflows](https://github.com/dolthub/dolt-workbench/tree/main/.github/workflows) — The GitHub Actions workflow code behind the article. (summary from the issue)
- [How to Keep package.json Under Control](https://blog.val.town/gardening-dependencies) — Tips and tools for keeping dependencies tidy. (summary from the issue)
- [The State of QUIC Support in Node.js](https://nodevibe.substack.com/p/state-of-quic-in-nodejs) — The long road to native QUIC, which may arrive first in Node 25. (summary from the issue)
- [Using Node's Native Test Runner with TypeScript and React](https://matthewbrown.io/2025/09/04/node-test-runner) — Pairing `node:test` with TypeScript and React components. (summary from the issue)
- [Compiling Multiple CSS Files into One](https://css-tricks.com/compiling-multiple-css-files-into-one/) — Merging CSS files with PostCSS or a dependency-free Node script. (summary from the issue)

### Code and tools

- [Feedsmith](https://feedsmith.dev/) — Parses and generates RSS, Atom, JSON Feed and OPML in browsers or Node, now at 2.0. (summary from the issue)
- [Trash](https://github.com/sindresorhus/trash) — Moves files to the system trash instead of deleting them, now at 10.0. (summary from the issue)
- [openapi-typescript-server](https://github.com/jasonblanchard/openapi-typescript-server) — CLI and runtime for implementing type-safe servers from OpenAPI specs. (summary from the issue)
- [Ow](https://github.com/sindresorhus/ow) — Chainable function argument validation, now at 3.0. (summary from the issue)
- [terminal-image](https://github.com/sindresorhus/terminal-image) — Displays images in the terminal; 4.0 adds the Kitty graphics protocol. (summary from the issue)
- [npm-publish 4.0 release](https://github.com/JS-DevTools/npm-publish/releases/tag/v4.0.0) — GitHub Action for publishing to npm, now on Node 24 and npm 11. (summary from the issue)
- [jsdom 27.0 release](https://github.com/jsdom/jsdom/releases/tag/27.0.0) — Pure JS implementation of the DOM and HTML standards. (summary from the issue)
- [LogTape 1.1 changelog](https://github.com/dahlia/logtape/blob/main/CHANGES.md#version-110) — Logging library for all major JavaScript runtimes. (summary from the issue)
- [Undici 7.16 release](https://github.com/nodejs/undici/releases/tag/v7.16.0) — Node's HTTP client library. (summary from the issue)
- [Hexo](https://github.com/hexojs/hexo) — Blog framework and static site generator, now at 8.0. (summary from the issue)
- [node-soap](https://github.com/vpulim/node-soap) — SOAP client and server library, now at 1.4. (summary from the issue)

### Elsewhere in the ecosystem

- [Behind the Scenes of bun install](https://bun.com/blog/behind-the-scenes-of-bun-install) — How Bun makes installs fast and what makes package installation hard in general. (summary from the issue)
- [Deno 2.5](https://deno.com/blog/v2.5) — Adds permission sets in `deno.json`, testing improvements and a programmatic `deno bundle` API. (summary from the issue)
- [Which npm package has the largest version number?](https://adamhl.dev/blog/largest-number-in-npm-package/) — Digging through registry data, where the answer depends on definitions. (summary from the issue)
- [Hosting a website on a disposable vape](https://bogdanthegeek.github.io/blog/projects/vapeserver/) — A web server running on a disposable vape's microcontroller. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 24.8.0 adds DevTools HTTP/2 inspection and npm 11.6. · area: runtime
- [pnpm](https://pnpm.io/) — Package manager; 10.16 adds minimumReleaseAge for delayed updates. · area: build-tooling
- [@ctrl/tinycolor](https://www.npmjs.com/package/@ctrl/tinycolor) — Colour utility package compromised in a supply-chain attack. · area: security
- [Electron](https://www.electronjs.org/blog/electron-38-0) — Desktop app framework; 38 moves to Node 22.18 and Chromium 140. · area: frontend-ui
- [Express](https://www.npmjs.com/package/express) — Web framework; production setup guide for v5. · area: web-frameworks
- [PostCSS](https://www.npmjs.com/package/postcss) — CSS transformation tool used to merge stylesheets. · area: build-tooling
- [Feedsmith](https://github.com/macieklamberski/feedsmith) — RSS/Atom/JSON Feed/OPML parser and generator; 2.0 released. · area: utilities
- [trash](https://github.com/sindresorhus/trash) — Moves files to the OS trash; 10.0 released. · area: cli-terminal
- [openapi-typescript-server](https://github.com/jasonblanchard/openapi-typescript-server) — Generates type-safe servers from OpenAPI specs. · area: web-frameworks
- [ow](https://github.com/sindresorhus/ow) — Function argument validation; 3.0 released. · area: data-validation
- [terminal-image](https://github.com/sindresorhus/terminal-image) — Images in the terminal; 4.0 adds Kitty protocol support. · area: cli-terminal
- [npm-publish](https://github.com/JS-DevTools/npm-publish) — GitHub Action to publish to npm; 4.0 runs on Node 24. · area: devops-infra
- [jsdom](https://github.com/jsdom/jsdom) — DOM implementation for Node; 27.0 released. · area: testing
- [LogTape](https://github.com/dahlia/logtape) — Cross-runtime logging library; 1.1 released. · area: observability
- [undici](https://github.com/nodejs/undici) — Node's HTTP client; 7.16 released. · area: http-networking
- [Hexo](https://github.com/hexojs/hexo) — Static blog generator; 8.0 released. · area: frontend-ui
- [soap](https://github.com/vpulim/node-soap) — SOAP client and server; 1.4 released. · area: http-networking
- [Bun](https://bun.com/blog/behind-the-scenes-of-bun-install) — JavaScript runtime and fast package installer. · area: runtime
- [Deno](https://deno.com/blog/v2.5) — JavaScript runtime; 2.5 adds permission sets and a bundle API. · area: runtime

## Worth learning next

- Adding release-age cooldowns (pnpm `minimumReleaseAge` or a registry proxy) to production dependency installs.
- Token hygiene after a compromise: rotating npm and CI secrets and moving to OIDC publishing.
- Generating type-safe API servers from OpenAPI specs for a contract-first Node backend.

## Source

- Issue on the web: https://nodeweekly.com/issues/593
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1995378faad1f206)
