---
title: "Node Weekly #551: Jod only knows what Node v22 LTS will be called"
source: "Node Weekly"
date: 2024-10-15
topic: nodejs
tags: [node-weekly, nodejs-releases, deno, bun, typescript, cli]
link: "https://nodeweekly.com/issues/551"
gmail_thread: "19290be475dc3894"
---

## Summary

Node v20.18.0 is one of the last releases of Node 20 as active LTS and adds experimental network inspection, with Node 22 (probably codenamed "Jod") due to take over. Deno 2 launched with a strong focus on Node and npm compatibility, Bun explains how it supports V8 addon APIs on JavaScriptCore, and TypeScript 5.7 beta can rewrite `.ts` import paths to `.js`. Tools include Inquirer.js 12, NVM Desktop 4, KaibanJS for multi-agent LLM systems, DOCX 9 and Jeasx, plus releases like Express 5.0.1 and Undici 6.20.

## Key takeaways

- Node 20.18.0 adds experimental network inspection; Node 22 becomes the active LTS on schedule, likely as "Jod".
- Deno 2.0 is built around backwards compatibility with Node and npm, which the team saw as the main barrier to adoption.
- Bun runs Node addons that call V8's C++ APIs by emulating those APIs on top of JavaScriptCore.
- TypeScript 5.7 beta can rewrite relative `.ts` imports to `.js` at compile time, which helps with Node's native TypeScript support.
- A Node vs Bun backend benchmark found little difference, though its method is debatable.
- Secretlint 9 helps stop credentials being committed.

## Links

- [Node v20.18.0 (LTS) Released](https://nodejs.org/en/blog/release/v20.18.0) — One of Node 20's last active LTS releases, adding experimental network inspection. (summary from the issue)
- [PR: experimental network inspection](https://github.com/nodejs/node/pull/53593) — The pull request behind network inspection support. (summary from the issue)
- [Node.js previous releases and schedule](https://nodejs.org/en/about/previous-releases) — The release schedule showing Node 22 taking over as active LTS. (summary from the issue)
- [Release codename discussion](https://github.com/nodejs/Release/issues/304) — The old issue where LTS codenames were chosen, explaining why "Jod" is likely. (summary from the issue)
- [Announcing Deno 2](https://deno.com/blog/v2.0) — Deno 2.0 focuses on backwards compatibility with Node and npm. (summary from the issue)
- [Announcing Deno 2 video](https://www.youtube.com/watch?v=d35SlRgVxT8) — The team's keynote-style launch video touring modern Deno. (summary from the issue)
- [How Bun Supports V8 APIs Without Using V8](https://bun.sh/blog/how-bun-supports-v8-apis-without-using-v8-part-1) — Ben Grant explains how Bun runs Node addons that depend on V8's API while using JavaScriptCore. (summary from the issue)
- [Announcing TypeScript 5.7 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-5-7-beta/) — The beta's enhancements, led by path rewriting for relative imports. (summary from the issue)
- [TypeScript 5.7: path rewriting for relative paths](https://devblogs.microsoft.com/typescript/announcing-typescript-5-7-beta/#path-rewriting-for-relative-paths) — The section on rewriting `.ts` imports to `.js` at compile time. (summary from the issue)
- [Node vs Bun: No Backend Performance Difference?](https://evertheylen.eu/p/node-vs-bun/) — Evert Heylen benchmarks Node and Bun backends and finds little difference. (summary from the issue)
- [How to Submit an Electron App to the macOS App Store](https://www.dolthub.com/blog/2024-10-02-how-to-submit-an-electron-app-to-mac-app-store/) — DoltHub's walkthrough of App Store submission for an Electron app. (summary from the issue)

### Code and tools

- [Inquirer.js 12.0](https://github.com/SBoudrias/Inquirer.js) — Common interactive CLI prompts: questions, lists, passwords and checkboxes. (summary from the issue)
- [WordPress.org affiliation checkbox story](https://wptavern.com/wordpress-org-login-gets-mandatory-affiliation-checkbox-following-wp-engine-dispute) — The WP Engine dispute checkbox the issue jokes about. (summary from the issue)
- [Node Version Manager Desktop 4.0](https://github.com/1111mp/nvm-desktop) — A Tauri desktop app for managing several installed Node versions on macOS, Windows and Linux. (summary from the issue)
- [Tauri](https://v2.tauri.app/) — The desktop app framework NVM Desktop is built on. (summary from the issue)
- [pretty-print](https://www.npmjs.com/package/@parischap/pretty-print) — String representations of any JS value, like `util.inspect` with tree, color and sorting options. (summary from the issue)
- [KaibanJS](https://www.kaibanjs.com/) — A JavaScript-first framework for building multi-agent LLM systems. (summary from the issue)
- [DOCX 9.0](https://docx.js.org/) — Generate Word `.docx` files from JavaScript; verbose layout code but rich features. (summary from the issue)
- [DOCX CodePen example](https://codepen.io/dolanmiu/pen/RwNeObg) — A live example of the library. (summary from the issue)
- [DOCX GitHub repo](https://github.com/dolanmiu/docx) — Source for DOCX. (summary from the issue)
- [Jeasx](https://www.jeasx.dev/) — A new server-side rendering framework using JSX on top of Fastify. (summary from the issue)
- [ip-address 10.0](https://github.com/beaugunderson/ip-address) — Parse and manipulate IPv4 and IPv6 addresses. (summary from the issue)

### Releases

- [Express.js 5.0.1](https://github.com/expressjs/express) — A patch release; 5.x is still tagged `next` on npm. (summary from the issue)
- [Express versions on npm](https://www.npmjs.com/package/express?activeTab=versions) — The npm versions tab showing the tags. (summary from the issue)
- [milliparsec 5.0](https://github.com/tinyhttp/milliparsec/releases/tag/v5.0.0) — A tiny body parser. (summary from the issue)
- [Secretlint 9.0](https://github.com/secretlint/secretlint) — Prevents committing credentials and secrets. (summary from the issue)
- [Wasp 0.15](https://github.com/wasp-lang/wasp/releases/tag/v0.15.0) — Rails-like framework on Node, React and Prisma. (summary from the issue)
- [pg-promise 11.10](https://github.com/vitaly-t/pg-promise) — Postgres interface for Node. (summary from the issue)
- [Undici 6.20](https://github.com/nodejs/undici) — Node's HTTP/1.1 client. (summary from the issue)
- [ESLint 9.12.0](https://eslint.org/blog/2024/10/eslint-v9.12.0-released/) — ESLint release announcement. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v20.18.0) — Runtime; 20.18.0 adds network inspection as Node 22 prepares for LTS. · area: runtime
- [Deno](https://deno.com/blog/v2.0) — Runtime; 2.0 released with Node compatibility focus. · area: runtime
- [Bun](https://bun.sh/blog/how-bun-supports-v8-apis-without-using-v8-part-1) — Runtime supporting V8 addon APIs on JavaScriptCore. · area: runtime
- [typescript](https://devblogs.microsoft.com/typescript/announcing-typescript-5-7-beta/) — TypeScript 5.7 beta with import path rewriting. · area: build-tooling
- [electron](https://www.dolthub.com/blog/2024-10-02-how-to-submit-an-electron-app-to-mac-app-store/) — Desktop framework; App Store submission guide. · area: frontend-ui
- [inquirer](https://github.com/SBoudrias/Inquirer.js) — Interactive CLI prompts; 12.0 released. · area: cli-terminal
- [nvm-desktop](https://github.com/1111mp/nvm-desktop) — Node version manager desktop app; 4.0 released. · area: devops-infra
- [Tauri](https://v2.tauri.app/) — Desktop app framework. · area: frontend-ui
- [@parischap/pretty-print](https://www.npmjs.com/package/@parischap/pretty-print) — Pretty printing of JS values. · area: utilities
- [kaibanjs](https://www.kaibanjs.com/) — Multi-agent LLM framework. · area: ai-llm
- [docx](https://github.com/dolanmiu/docx) — Word document generation; 9.0 released. · area: utilities
- [jeasx](https://www.jeasx.dev/) — JSX SSR framework on Fastify. · area: web-frameworks
- [ip-address](https://github.com/beaugunderson/ip-address) — IP address parsing; 10.0 released. · area: http-networking
- [express](https://github.com/expressjs/express) — Web framework; 5.0.1 released. · area: web-frameworks
- [milliparsec](https://github.com/tinyhttp/milliparsec/releases/tag/v5.0.0) — Body parser; 5.0 released. · area: http-networking
- [secretlint](https://github.com/secretlint/secretlint) — Secret scanning linter; 9.0 released. · area: security
- [wasp](https://github.com/wasp-lang/wasp/releases/tag/v0.15.0) — Full-stack framework; 0.15 released. · area: web-frameworks
- [pg-promise](https://github.com/vitaly-t/pg-promise) — Postgres interface; 11.10 released. · area: databases-orms
- [undici](https://github.com/nodejs/undici) — HTTP client; 6.20 released. · area: http-networking
- [ESLint](https://eslint.org/blog/2024/10/eslint-v9.12.0-released/) — Linter; 9.12.0 released. · area: build-tooling

## Worth learning next

- Planning the move from Node 20 to Node 22 LTS for production services.
- Building multi-agent LLM workflows in TypeScript (KaibanJS, LangGraph.js).
- Secret scanning in CI and pre-commit hooks with Secretlint or gitleaks.

## Source

- Issue on the web: https://nodeweekly.com/issues/551
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19290be475dc3894)
