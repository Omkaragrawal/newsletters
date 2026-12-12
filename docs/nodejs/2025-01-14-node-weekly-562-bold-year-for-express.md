---
title: "Node Weekly #562: 2025 is going to be a bold year for Express.js"
source: "Node Weekly"
date: 2025-01-14
topic: nodejs
tags: [node-weekly, express, typescript, type-stripping, permission-model, pnpm]
link: "https://nodeweekly.com/issues/562"
gmail_thread: "19465e552616f0f8"
---

## Summary

The Express technical committee looks back on reviving the project in 2024 (a security audit and the v5 release) and sets out plans for 2025. Node 23.6 shipped with type stripping on by default, with Axel Rauschmayer explaining how it works, and Node 22.13 LTS made the permission model stable. Elsewhere: the new Ecma TC55 committee replaces WinterCG, pnpm 10 stops running dependency lifecycle scripts by default, and a batch of releases from Puppeteer 24 to jsdom 26.

## Key takeaways

- Node 23.6.0 runs `.ts` files directly by stripping types; features that need code generation (enums, namespaces) are not supported without extra flags.
- Node 22.13.0 LTS marks the permission model (`--permission`) as stable.
- pnpm 10 no longer runs dependencies' lifecycle scripts unless you allow them, which can break packages that rely on postinstall.
- WinterCG becomes Ecma TC55, a formal committee for interoperable server runtimes (Node, Deno, Bun, edge runtimes).
- Electron is moving its tooling ecosystem to Node 22.
- Daniel Lemire's benchmark shows MD5 is not actually faster than SHA-256 in JavaScript, so there is no speed reason to pick MD5.

## Links

### Featured

- [A New Chapter for Express.js](https://expressjs.com/2025/01/09/rewind-2024-triumphs-and-2025-vision.html) — The Express TC reviews how the project was revived in 2024 and lays out its vision for 2025 (summary from the issue)
- [Express security audit milestone](https://expressjs.com/2024/10/22/security-audit-milestone-achievement.html) — Post on the completed third-party security audit of Express (summary from the issue)
- [Express v5 release](https://expressjs.com/2024/10/15/v5-release.html) — The announcement of Express 5.0 (summary from the issue)
- [Node v23.6.0 (Current) Released](https://nodejs.org/en/blog/release/v23.6.0) — Marco Ippolito's release that enables type stripping by default so Node runs `.ts` files directly (summary from the issue)
- [Node's New Built-in Support for TypeScript Explained](https://2ality.com/2025/01/nodejs-strip-type.html) — Axel Rauschmayer explains how default type stripping works and its limitations (summary from the issue)

### In brief

- [TC55: Web Interoperable Server Runtimes](https://www.w3.org/blog/2025/collaborating-across-w3c-and-ecma-for-web-interoperable-server-runtimes-through-wintertc/) — A new Ecma committee replaces WinterCG as the forum for aligning server-side runtimes (summary from the issue)
- [Eleventy's 2024 review](https://www.11ty.dev/blog/review-2024/) — The Node-powered static site generator looks back at its year (summary from the issue)
- [Node v22.13.0 (LTS)](https://nodejs.org/en/blog/release/v22.13.0) — LTS release in which the permission model becomes stable (summary from the issue)
- [Node permissions docs](https://nodejs.org/api/permissions.html) — Reference for the permission model (summary from the issue)
- [Electron moves its ecosystem to Node 22](https://www.electronjs.org/blog/ecosystem-node-22) — Electron explains the migration of its ecosystem packages to Node 22 (summary from the issue)

### Articles

- [JavaScript Hashing Speed Comparison: MD5 vs. SHA-256](https://lemire.me/blog/2025/01/11/javascript-hashing-speed-comparison-md5-versus-sha-256/) — Daniel Lemire finds MD5 is not faster than SHA-256 in JavaScript and should be avoided (summary from the issue)
- [Cleaning Up HTML Content with Readability.js](https://www.datastax.com/blog/html-content-retrieval-augmented-generation-readability-js) — Phil Nash extracts the main content from HTML pages, useful for RAG pipelines (summary from the issue)
- [AsyncLocalStorage: Simplify Context Management in Node](https://www.trevorlasn.com/blog/node-async-local-storage) — Trevor Lasn shows how AsyncLocalStorage carries request context without passing it around (summary from the issue)

### Code and tools

- [Node Web Audio API](https://github.com/ircam-ismm/node-web-audio-api) — IRCAM's Node bindings to a Rust Web Audio API implementation, now 1.0 (summary from the issue)
- [pnpm 10.0 release](https://github.com/pnpm/pnpm/releases/tag/v10.0.0) — pnpm 10 stops running dependency lifecycle scripts by default and improves hashing (summary from the issue)
- [Citizen](https://github.com/jaysylvester/citizen) — MVC web framework with routing, caching, sessions and hot module replacement (summary from the issue)
- [PostalMime](https://github.com/postalsys/postal-mime) — Parses raw email source into parts in most JS runtimes (summary from the issue)
- [Simple Redis Mutex](https://github.com/AmrSaber/simple-redis-mutex) — Distributed locking on top of Redis (summary from the issue)
- [Puppeteer](https://pptr.dev/) — High-level API for controlling Chrome or Firefox, now 24.0 (summary from the issue)
- [AWS JWT Verify 5.0 release](https://github.com/awslabs/aws-jwt-verify/releases/tag/v5.0.0) — Verifies Cognito and OIDC JWTs; v5 adds ECDSA and EdDSA (summary from the issue)
- [node-llama-cpp](https://github.com/withcatai/node-llama-cpp) — Run LLMs locally through llama.cpp bindings, now 3.4 (summary from the issue)
- [jsdom](https://github.com/jsdom/jsdom) — Pure-JS implementation of web standards, now 26.0 (summary from the issue)
- [node-pg-migrate](https://github.com/salsita/node-pg-migrate) — Postgres migrations from Node, now 7.9 (summary from the issue)
- [Mineflayer](https://github.com/PrismarineJS/mineflayer) — Build Minecraft bots in JavaScript, now 4.25 (summary from the issue)
- [Octokit.js](https://github.com/octokit/octokit.js) — Batteries-included GitHub SDK, now 4.1 (summary from the issue)
- [Strapi 5.7 release](https://github.com/strapi/strapi/releases/tag/v5.7.0) — Headless CMS release (summary from the issue)
- [ESLint v9.18.0 released](https://eslint.org/blog/2025/01/eslint-v9.18.0-released/) — Release announcement for ESLint 9.18 (summary from the issue)

### Elsewhere in JavaScript

- [The 2024 JavaScript Rising Stars](https://risingstars.js.org/2024/en) — Michael Rambeau's yearly ranking of the JS projects that gained most GitHub stars (summary from the issue)
- [Deno on Oracle's JavaScript trademark fight](https://x.com/deno_land/status/1876728474666217739) — Deno reports Oracle is resisting the petition to withdraw its 'JavaScript' trademark (summary from the issue)
- [TypeScript without Build Tools](https://frontendmasters.com/blog/typescript-without-build-tools/) — Chris Coyier surveys ways to run TypeScript with no build step (summary from the issue)
- [Electrobun](https://electrobun.dev/) — Early Electron-style desktop app framework built on Bun (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 23.6 enables type stripping by default, 22.13 LTS stabilizes the permission model. · area: runtime
- [express](https://expressjs.com/) — Web framework; v5 out and a 2025 roadmap published. · area: web-frameworks
- [Eleventy](https://www.11ty.dev/) — Node static site generator. · area: frontend-ui
- [Electron](https://www.electronjs.org/) — Desktop app framework moving its ecosystem to Node 22. · area: frontend-ui
- [@mozilla/readability](https://www.npmjs.com/package/@mozilla/readability) — Extracts the readable content of an HTML page. · area: utilities
- [node-web-audio-api](https://github.com/ircam-ismm/node-web-audio-api) — Web Audio API for Node via Rust; 1.0. · area: utilities
- [pnpm](https://pnpm.io/) — Package manager; 10.0 blocks dependency lifecycle scripts by default. · area: build-tooling
- [citizen](https://github.com/jaysylvester/citizen) — MVC web framework. · area: web-frameworks
- [postal-mime](https://github.com/postalsys/postal-mime) — Email MIME parser. · area: utilities
- [simple-redis-mutex](https://github.com/AmrSaber/simple-redis-mutex) — Redis-based distributed locks. · area: databases-orms
- [puppeteer](https://pptr.dev/) — Browser automation; 24.0. · area: testing
- [aws-jwt-verify](https://github.com/awslabs/aws-jwt-verify) — JWT verification for Cognito and OIDC; 5.0 adds ECDSA and EdDSA. · area: security
- [node-llama-cpp](https://github.com/withcatai/node-llama-cpp) — Local LLMs via llama.cpp; 3.4. · area: ai-llm
- [jsdom](https://github.com/jsdom/jsdom) — DOM implementation for tests; 26.0. · area: testing
- [node-pg-migrate](https://github.com/salsita/node-pg-migrate) — Postgres migrations; 7.9. · area: databases-orms
- [mineflayer](https://github.com/PrismarineJS/mineflayer) — Minecraft bot API; 4.25. · area: utilities
- [octokit](https://github.com/octokit/octokit.js) — GitHub SDK; 4.1. · area: utilities
- [strapi](https://github.com/strapi/strapi) — Headless CMS; 5.7. · area: web-frameworks
- [eslint](https://eslint.org/) — JavaScript linter; 9.18. · area: build-tooling
- [Electrobun](https://electrobun.dev/) — Bun-based desktop app framework. · area: frontend-ui
- [Bun](https://bun.sh/) — JavaScript runtime that Electrobun builds on. · area: runtime

## Worth learning next

- Try Node's permission model (`--permission`, `--allow-fs-read`) on a real service now that it's stable in 22.x LTS.
- Review which dependencies need lifecycle scripts before upgrading to pnpm 10.
- AsyncLocalStorage for request-scoped logging and tracing.

## Source

- Issue on the web: https://nodeweekly.com/issues/562
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19465e552616f0f8)
