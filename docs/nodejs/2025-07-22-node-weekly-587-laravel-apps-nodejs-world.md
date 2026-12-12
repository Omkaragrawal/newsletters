---
title: "Node Weekly #587: Running Laravel apps in the Node.js world"
source: "Node Weekly"
date: 2025-07-22
topic: nodejs
tags: [node-weekly, security-releases, supply-chain-security, npm, native-addons, rust]
link: "https://nodeweekly.com/issues/587"
gmail_thread: "198330e5f4415228"
---

## Summary

Platformatic shows how its php-node integration and the Watt app server can run Laravel apps inside Node.js, and the July 15 security releases patch a Windows path traversal and a V8 hashing issue. The issue also covers the eslint-config-prettier compromise, proxy support coming to Node's `http`/`https`, pnpm locking the Node version in the lockfile, NAPI-RS v3 for Rust addons, and npq for auditing packages before install.

## Key takeaways

- Upgrade to Node 24.4.1, 22.17.1 or 20.19.4 for the July 15 fixes (Windows path traversal and a V8 hash-related issue).
- `eslint-config-prettier` was compromised in a supply-chain attack, and phishing mails on typosquatted npm domains are targeting maintainers.
- Node's `http` and `https` modules are gaining built-in proxy support switched on by an environment variable.
- The next pnpm will record the Node.js version in the lockfile like any other dependency.
- NAPI-RS v3 can target WebAssembly and simplifies cross-compiling Rust addons.
- Multer 2.0.2 fixes CVE-2025-7338; express-rate-limit 8.0 is a new major.
- npq checks a package's vulnerabilities, age, downloads and docs before `npm install`.

## Links

- [Laravel and Node.js: PHP in Watt Runtime](https://blog.platformatic.dev/laravel-nodejs-php-in-watt-runtime) — Platformatic runs Laravel apps inside Node.js using php-node and its Watt app server. (summary from the issue)
- [Seamlessly blend PHP with Node.js](https://blog.platformatic.dev/seamlessly-blend-php-with-nodejs) — Introduction to php-node, the piece that embeds PHP in Node. (summary from the issue)
- [The Node.js July 15 Security Releases](https://nodejs.org/en/blog/vulnerability/july-2025-security-releases) — Fixes for a Windows path traversal issue and a V8 hashing issue. (summary from the issue)
- [Node v24.4.1](https://nodejs.org/en/blog/release/v24.4.1/) — Security release for the 24.x line. (summary from the issue)
- [Node v22.17.1](https://nodejs.org/en/blog/release/v22.17.1/) — Security release for the 22.x LTS line. (summary from the issue)
- [Node v20.19.4](https://nodejs.org/en/blog/release/v20.19.4/) — Security release for the 20.x LTS line. (summary from the issue)

### In brief

- [eslint-config-prettier supply chain hack](https://safedep.io/eslint-config-prettier-major-npm-supply-chain-hack/) — Analysis of how the popular package was compromised and what the payload did. (summary from the issue)
- [PR: proxy support for http and https](https://github.com/nodejs/node/pull/58980) — Node's built-in HTTP clients gain proxy support enabled through an environment variable. (summary from the issue)
- [Bun v1.2.19](https://bun.sh/blog/bun-v1.2.19) — Adds a pnpm-style isolated node_modules option, an interactive updater, VS Code Test Explorer integration and a faster Postgres client. (summary from the issue)
- [pnpm will lock the Node.js version in the lockfile](https://bsky.app/profile/pnpm.io/post/3lud4fkjfes2j) — The pnpm team's announcement that Node versions can be pinned like dependencies. (summary from the issue)

### Articles

- [How to Create an NPM Package in 2025](https://www.totaltypescript.com/how-to-create-an-npm-package) — Matt Pocock's current best practices for building npm packages, now without CommonJS. (summary from the issue)
- [Endor: Add Services (Like Postgres) as Node Dependencies](https://endor.dev/blog/node-postgres) — Run Postgres, MariaDB or Valkey via `npm install` and `endor run`. (summary from the issue)
- [We Migrated Our Site to Eleventy and Increased Performance by 24%](https://etch.co/blog/we-migrated-our-site-to-eleventy-and-increased-performance-by-24-percent) — A migration to the Node-based static site generator and the performance gain it brought. (summary from the issue)
- [Build Your Own Font Search Engine](https://lui.ie/guides/semantic-search-fonts) — Uses vision language models to index and search fonts. (summary from the issue)
- [A Full Code Agent in 200 Lines](https://cthiriet.com/blog/nano-claude-code) — Walkthrough of a minimal coding agent in about 200 lines. (summary from the issue)

### Code and tools

- [npq](https://github.com/lirantal/npq) — Audits packages before install using Snyk's vulnerability data, package age, downloads and docs. (summary from the issue)
- [Announcing NAPI-RS v3](https://napi.rs/blog/announce-v3) — The Rust addon framework adds WebAssembly targets and easier cross-compilation. (summary from the issue)
- [Node-API docs](https://nodejs.org/api/n-api.html#node-api) — Node's stable ABI for native addons that NAPI-RS builds on. (summary from the issue)
- [YouTube.js 15.0.0 release](https://github.com/LuanRT/YouTube.js/releases/tag/v15.0.0) — Unofficial InnerTube API client for Node, Deno and browsers; v15 drops CommonJS. (summary from the issue)
- [stripe-sync-engine as a standalone library](https://supabase.com/blog/stripe-engine-as-sync-library) — Supabase releases its Stripe-to-Postgres sync engine as a library. (summary from the issue)
- [NeutralinoJS 6.2 release](https://github.com/neutralinojs/neutralinojs/releases/tag/v6.2.0) — Lightweight cross-platform desktop app framework. (summary from the issue)
- [node-oidc-provider 9.4 release](https://github.com/panva/node-oidc-provider/releases/tag/v9.4.0) — Certified OAuth 2.0/OpenID server, now with experimental attestation-based client authentication. (summary from the issue)
- [Corepack](https://github.com/nodejs/corepack) — Package manager shim; 0.34 drops Node 18 and 23. (summary from the issue)
- [ESLint Markdown plugin](https://github.com/eslint/markdown) — Lints Markdown and its embedded code, now at 7.0. (summary from the issue)
- [Multer](https://github.com/expressjs/multer) — Multipart upload middleware; 2.0.2 fixes a security bug. (summary from the issue)
- [CVE-2025-7338](https://www.cve.org/CVERecord?id=CVE-2025-7338) — The vulnerability record fixed in Multer 2.0.2. (summary from the issue)
- [on-headers](https://github.com/jshttp/on-headers) — Runs a listener just before a response writes headers, now at 1.1. (summary from the issue)
- [express-rate-limit](https://github.com/express-rate-limit/express-rate-limit) — Basic rate limiting for Express, now at 8.0. (summary from the issue)
- [Jasmine 5.9 release notes](https://github.com/jasmine/jasmine/blob/main/release_notes/5.9.0.md) — Testing framework for browsers and Node. (summary from the issue)
- [node-oracledb 6.9](https://medium.com/@sharad-chandran/node-oracledb-6-9-66cd38deadff) — What's new in the Oracle Database driver for Node. (summary from the issue)
- [Undici 7.12 release](https://github.com/nodejs/undici/releases/tag/v7.12.0) — New release of Node's HTTP client. (summary from the issue)
- [node-soap](https://github.com/vpulim/node-soap) — SOAP client and server library, now at 1.2. (summary from the issue)

### Elsewhere in the ecosystem

- [The state of WebAssembly](https://queue.acm.org/detail.cfm?id=3746171) — Andy Wingo surveys WebAssembly in browsers and on servers for ACM Queue. (summary from the issue)
- [A brief history of JavaScript (video)](https://www.youtube.com/watch?v=TYsPrXWgNS8) — The Deno team's eight-minute video on JavaScript's history. (summary from the issue)
- [A Brief History of JavaScript](https://deno.com/blog/history-of-javascript) — The timeline the video is based on. (summary from the issue)
- [git-quick-stats.sh](https://git-quick-stats.sh/) — Shell tool that reports many statistics about a Git repository. (summary from the issue)
- [Phishers are now targeting npm package developers](https://socket.dev/blog/npm-phishing-email-targets-developers-with-typosquatted-domain) — Warning about phishing mails sent from a typosquatted npm domain. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 24.4.1, 22.17.1 and 20.19.4 are security releases, and http/https gain proxy support. · area: runtime
- [php-node](https://blog.platformatic.dev/seamlessly-blend-php-with-nodejs) — Embeds PHP in Node.js processes. · area: runtime
- [wattpm](https://www.npmjs.com/package/wattpm) — Platformatic's Watt application server for Node. · area: web-frameworks
- [eslint-config-prettier](https://www.npmjs.com/package/eslint-config-prettier) — ESLint config that disables formatting rules; was compromised in a supply-chain attack. · area: security
- [Bun](https://bun.sh/) — JavaScript runtime; 1.2.19 adds isolated installs, an interactive updater and a faster Postgres client. · area: runtime
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; next version locks the Node version in the lockfile. · area: build-tooling
- [Endor](https://endor.dev/blog/node-postgres) — Runs services like Postgres and Valkey as npm dependencies. · area: devops-infra
- [Eleventy](https://www.11ty.dev/) — Node-based static site generator. · area: frontend-ui
- [npq](https://github.com/lirantal/npq) — Audits npm packages before installing them. · area: security
- [NAPI-RS](https://github.com/napi-rs/napi-rs) — Framework for Rust Node addons; v3 adds Wasm targets and easier cross-compiling. · area: build-tooling
- [YouTube.js](https://github.com/LuanRT/YouTube.js) — Unofficial YouTube InnerTube client; 15.0 is ESM-only. · area: http-networking
- [stripe-sync-engine](https://supabase.com/blog/stripe-engine-as-sync-library) — Syncs Stripe data into Postgres as a standalone library. · area: databases-orms
- [NeutralinoJS](https://github.com/neutralinojs/neutralinojs) — Lightweight desktop app framework; 6.2 released. · area: frontend-ui
- [oidc-provider](https://github.com/panva/node-oidc-provider) — OpenID Connect / OAuth 2.0 server; 9.4 adds attestation-based client auth. · area: security
- [Corepack](https://github.com/nodejs/corepack) — Package manager manager; 0.34 drops Node 18 and 23. · area: build-tooling
- [@eslint/markdown](https://github.com/eslint/markdown) — ESLint language plugin for Markdown; 7.0 released. · area: build-tooling
- [multer](https://github.com/expressjs/multer) — Multipart form-data middleware; 2.0.2 security fix. · area: web-frameworks
- [on-headers](https://github.com/jshttp/on-headers) — Hook for when response headers are written; 1.1 released. · area: http-networking
- [express-rate-limit](https://github.com/express-rate-limit/express-rate-limit) — Rate limiting middleware for Express; 8.0 released. · area: security
- [Jasmine](https://github.com/jasmine/jasmine) — Testing framework; 5.9 released. · area: testing
- [node-oracledb](https://www.npmjs.com/package/oracledb) — Oracle Database driver; 6.9 released. · area: databases-orms
- [undici](https://github.com/nodejs/undici) — Node's HTTP client; 7.12 released. · area: http-networking
- [soap](https://github.com/vpulim/node-soap) — SOAP client and server; 1.2 released. · area: http-networking
- [git-quick-stats](https://git-quick-stats.sh/) — Git repository statistics in the shell. · area: cli-terminal

## Worth learning next

- npm supply-chain defences: pre-install auditing, lockfile review and maintainer 2FA/phishing awareness.
- Building Rust native addons with NAPI-RS for CPU-heavy Node paths.
- Configuring outbound HTTP proxies for Node services in corporate or Kubernetes networks.

## Source

- Issue on the web: https://nodeweekly.com/issues/587
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/198330e5f4415228)
