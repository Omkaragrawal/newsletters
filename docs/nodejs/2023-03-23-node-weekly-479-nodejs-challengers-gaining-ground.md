---
title: "Node Weekly #479: Node.js challengers gaining ground"
source: "Node Weekly"
date: 2023-03-23
topic: nodejs
tags: [node-weekly, npm-security, supply-chain-security, deno, authentication]
link: "https://nodeweekly.com/issues/479"
gmail_thread: "1870f7d02644d4b4"
---

## Summary

npm's granular access tokens are now generally available, with Tim Perry showing how to use them for automated publishing from GitHub Actions. The "challengers" are Deno 1.32, which expands package.json and npm compatibility (with Ryan Dahl explaining why), and Bun, which John Reilly migrates a ts-node app to. Other items cover Socket's "safe npm", framework security in Express, Fastify and NestJS, and tools such as OTPAuth, DOCX 8.0, the Malibu CSRF middleware, pg-anonymizer and AWS JWT Verify.

## Key takeaways

- npm granular access tokens can be limited to specific packages, given an expiry date and restricted to IP ranges; use them instead of broad automation tokens.
- Publishing from GitHub Actions with a narrowly scoped token cuts the blast radius if CI secrets leak.
- Deno 1.32 ships TypeScript 5 and better package.json support, narrowing the gap with Node's ecosystem.
- Socket's safe npm wraps the npm CLI to flag malware, typosquats and risky install scripts before they run.
- pg-anonymizer dumps a Postgres database with sensitive columns replaced by fake data, useful for realistic dev and staging data.
- AWS JWT Verify validates Cognito-signed JWTs in Node and the browser.

## Links

- [npm Granular Access Tokens Now Generally Available](https://github.blog/changelog/2023-03-21-general-availability-of-granular-access-token-on-npm/) — GitHub's changelog entry: tokens can be scoped to packages, given expiry dates and restricted by IP range. (summary from the issue)
- [Automatic npm Publishing with GitHub Actions and Granular Tokens](https://httptoolkit.com/blog/automatic-npm-publish-gha/) — Tim Perry explains why granular tokens matter for publishers and sets up automated publishing from Actions. (summary from the issue)
- [Deno 1.32 Released with Enhanced Node Compatibility](https://deno.com/blog/v1.32) — Deno 1.32 brings TypeScript 5 and broader package.json support. (summary from the issue)
- [Why We Added package.json Support to Deno](https://deno.com/blog/package-json-support) — Ryan Dahl explains the reasoning behind Deno's package.json support and its Node and npm compatibility goals. (summary from the issue)
- [Hacker News discussion of Deno's package.json support](https://news.ycombinator.com/item?id=35233413) — A thread joking that Deno is drifting back toward Node. (summary from the issue)
- [Migrating from ts-node to Bun](https://johnnyreilly.com/migrating-from-ts-node-to-bun) — John Reilly ports a console app from ts-node to Bun and reports how it went. (summary from the issue)
- [Create a CLI Chatbot with the ChatGPT API and Node](https://philna.sh/blog/2023/03/13/create-a-cli-chatbot-with-chatgpt-api-and-node-js/) — Phil Nash builds a command-line chatbot on the ChatGPT API. (summary from the issue)
- [What's New in Eleventy 2](https://www.sitepoint.com/eleventy-2/) — Craig Buckler covers what improved in Eleventy 2. (summary from the issue)

### In brief

- [Introducing safe npm](https://socket.dev/blog/introducing-safe-npm) — Socket's transparent npm wrapper that guards against malware, typosquatting and malicious install scripts. (summary from the issue)
- [Fixing a poor Node Dockerfile](https://twitter.com/sidpalas/status/1634194026500096000) — Sid Palas takes a badly written Dockerfile for a Node app and improves it step by step. (summary from the issue)
- [Comparing how Express, Fastify and NestJS secure themselves](https://snyk.io/blog/comparing-node-js-web-frameworks/) — Vivek Maskara looks at how three popular Node frameworks handle common security concerns. (summary from the issue)
- [Build semantic search in an afternoon? Yep](https://swizec.com/blog/build-semantic-search-in-an-afternoon-yep/) — Swizec Teller builds a semantic search system quickly and concludes it can be done in an afternoon. (summary from the issue)

### Quick releases

- [Playwright 1.32.0 release](https://github.com/microsoft/playwright/releases/tag/v1.32.0) — New release of the browser automation and testing framework. (summary from the issue)
- [js-bson 5.1 release](https://github.com/mongodb/js-bson/releases/tag/v5.1.0) — The BSON library adds support for `Map`. (summary from the issue)
- [express-mysql-session 3.0 release](https://github.com/chill117/express-mysql-session/releases/tag/v3.0.0) — Major release of the MySQL session store for Express. (summary from the issue)
- [Hexo 7.0 RC1](https://github.com/hexojs/hexo/releases/tag/v7.0.0-rc1) — Release candidate of the Node blogging framework. (summary from the issue)
- [Fastify 4.15 release](https://github.com/fastify/fastify/releases/tag/v4.15.0) — New minor release of Fastify. (summary from the issue)
- [Electron 23.2 release](https://github.com/electron/electron/releases/tag/v23.2.0) — Update to the desktop app framework. (summary from the issue)
- [pnpm 7.30.1 release](https://github.com/pnpm/pnpm/releases/tag/v7.30.1) — Patch release of pnpm. (summary from the issue)

### Code and tools

- [OTPAuth: One Time Password (HOTP/TOTP) Library](https://github.com/hectorm/otpauth) — Generates and validates HOTP and TOTP codes in Node, Deno, Bun and browsers. (summary from the issue)
- [DOCX 8.0: Generate Word .docx Files from Node or Browser](https://docx.js.org/) — Dolan Miu's library for building Word documents with many built-in features. (summary from the issue)
- [DOCX 8.0.0 release](https://github.com/dolanmiu/docx/releases/tag/8.0.0) — Release notes for DOCX 8. (summary from the issue)
- [DOCX CodePen example](https://codepen.io/dolanmiu/pen/RwNeObg) — A runnable example of generating a document in the browser. (summary from the issue)
- [Malibu: Framework-Agnostic CSRF Middleware](https://github.com/tinyhttp/malibu) — ESM-only, dependency-free CSRF protection for Express, tinyhttp and similar frameworks. (summary from the issue)
- [pg-anonymizer 0.7.0](https://github.com/rap2hpoutre/pg-anonymizer) — Exports a Postgres database with sensitive data replaced by fake values. (summary from the issue)
- [eslint-formatter-pretty 5.0](https://github.com/sindresorhus/eslint-formatter-pretty) — A nicer ESLint output formatter with severity sorting and styled inline code. (summary from the issue)
- [Express-Ts-Auth-Service](https://github.com/Louis3797/express-ts-auth-service) — A ready-made authentication server using Express, JWTs, TypeScript and MySQL via Prisma. (summary from the issue)
- [AWS JWT Verify](https://github.com/awslabs/aws-jwt-verify) — Verifies JWTs signed by Amazon Cognito in Node and the browser. (summary from the issue)

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — Package manager and registry; granular access tokens now GA. · area: security
- [Deno](https://deno.com/) — JavaScript runtime; 1.32 adds TypeScript 5 and more package.json support. · area: runtime
- [Bun](https://bun.sh/) — Runtime replacing ts-node in the migration write-up. · area: runtime
- [ts-node](https://www.npmjs.com/package/ts-node) — TypeScript execution for Node, migrated away from in the article. · area: build-tooling
- [Eleventy](https://www.npmjs.com/package/@11ty/eleventy) — Static site generator; version 2 covered. · area: frontend-ui
- [Socket safe npm](https://socket.dev/blog/introducing-safe-npm) — npm wrapper that blocks malware, typosquats and risky install scripts. · area: security
- [Playwright](https://github.com/microsoft/playwright) — Browser automation and testing; 1.32.0 released. · area: testing
- [js-bson](https://github.com/mongodb/js-bson) — BSON parser; 5.1 supports Map. · area: databases-orms
- [express-mysql-session](https://github.com/chill117/express-mysql-session) — MySQL session store for Express; 3.0 released. · area: web-frameworks
- [Hexo](https://github.com/hexojs/hexo) — Node blogging framework; 7.0 RC1. · area: frontend-ui
- [Slonik](https://github.com/gajus/slonik) — Type-safe Postgres client; 33.1.3 released. · area: databases-orms
- [Fastify](https://github.com/fastify/fastify) — Web framework; 4.15 released. · area: web-frameworks
- [node-cache-manager](https://github.com/node-cache-manager/node-cache-manager) — Flexible caching module with pluggable stores; 5.2 released. · area: databases-orms
- [Electron](https://github.com/electron/electron) — Desktop app framework; 23.2 released. · area: frontend-ui
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 7.30.1 released. · area: build-tooling
- [OTPAuth](https://github.com/hectorm/otpauth) — HOTP and TOTP generation and validation. · area: security
- [docx](https://github.com/dolanmiu/docx) — Generates Word .docx files; 8.0 released. · area: utilities
- [Malibu](https://github.com/tinyhttp/malibu) — Framework-agnostic CSRF middleware. · area: security
- [pg-anonymizer](https://github.com/rap2hpoutre/pg-anonymizer) — Anonymized Postgres dumps; 0.7.0 released. · area: databases-orms
- [eslint-formatter-pretty](https://github.com/sindresorhus/eslint-formatter-pretty) — Pretty ESLint formatter; 5.0 released. · area: build-tooling
- [express-ts-auth-service](https://github.com/Louis3797/express-ts-auth-service) — Ready-to-use Express and TypeScript auth service with JWTs and Prisma. · area: security
- [aws-jwt-verify](https://github.com/awslabs/aws-jwt-verify) — Verifies Amazon Cognito JWTs. · area: security

## Worth learning next

- Hardening npm publishing: granular tokens, provenance and CI-only publishing.
- CSRF protection and session handling for Express APIs that use cookies.

## Source

- Issue on the web: https://nodeweekly.com/issues/479
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1870f7d02644d4b4)
