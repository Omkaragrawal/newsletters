---
title: "Node Weekly #492: Why Node permissions are experimental for now"
source: "Node Weekly"
date: 2023-06-27
topic: nodejs
tags: [node-weekly, permission-model, security-releases, sql-query-builder, e2e-testing]
link: "https://nodeweekly.com/issues/492"
gmail_thread: "188fdff70c321c77"
---

## Summary

Kysely, a type-safe Knex-inspired SQL query builder, leads the issue, followed by the June 20 security releases for Node 16, 18 and 20, which mostly fix OpenSSL and the experimental permission model. Asides cover npm malware found by Socket, a GitHub tool for least-privilege Actions, NestJS 10 and Eleventy returning to side-project status; articles look at an early SaaS architecture, command injection, multi-region Lambda APIs and PlanetScale with Serverless. Tools include TestCafe 3.0, Shiki, google-spreadsheet 4.0, DerbyJS 2.1 and a VS Code dependency manager.

## Key takeaways

- The June 20, 2023 releases are v20.3.1, v18.16.1 and v16.20.1; several fixes target the `--experimental-permission` model, which is why it is still not a security boundary to rely on.
- Kysely gives a fluent, fully typed SQL builder with strong autocomplete, and runs in Node, Deno and the browser.
- TypeScript 5.2's `using` keyword disposes resources automatically when they leave scope, like Python's `with`.
- GitHub released a tool that watches workflow runs and recommends minimum `GITHUB_TOKEN` permissions.
- Building shell commands from untrusted input leads to command injection; pass arguments as arrays rather than concatenated strings.
- TestCafe 3.0 drives Chromium browsers directly over the Chrome DevTools Protocol instead of WebDriver.

## Links

- [Kysely](https://kysely.dev/) — Sami Koskimäki's type-safe SQL query builder inspired by Knex, with autocomplete across its fluent API. (summary from the issue)
- [Node.js June 20, 2023 security releases](https://nodejs.org/en/blog/vulnerability/june-2023-security-releases) — Rafael Gonzaga explains the fixes for 16.x, 18.x and 20.x, mainly OpenSSL and the experimental permissions feature. (summary from the issue)
- [Node v20.3.1 (Current)](https://nodejs.org/en/blog/release/v20.3.1) — Release notes for the patched Current line. (summary from the issue)
- [Node v18.16.1 (LTS)](https://nodejs.org/en/blog/release/v18.16.1) — Release notes for the patched 18 LTS line. (summary from the issue)
- [Node v16.20.1 (LTS)](https://nodejs.org/en/blog/release/v16.20.1) — Release notes for the patched 16 LTS line. (summary from the issue)
- [Node.js permissions docs](https://nodejs.org/api/permissions.html) — Documentation for the experimental permission model enabled with `--experimental-permission`. (summary from the issue)
- [A Look at TypeScript 5.2's New Keyword: using](https://www.totaltypescript.com/typescript-5-2-new-keyword-using) — Matt Pocock explains explicit resource management with `using`, which cleans up when an object goes out of scope. (summary from the issue)

### Asides

- [npm malware tour](https://twitter.com/feross/status/1672401333893365761) — Feross Aboukhadijeh's thread showing malware that Socket detected on npm. (summary from the issue)
- [Socket](https://socket.dev/) — The supply-chain security service that detected the packages. (summary from the issue)
- [New tool to secure your GitHub Actions](https://github.blog/2023-06-26-new-tool-to-secure-your-github-actions/) — GitHub's tool monitors workflows and recommends the least permissions they need. (summary from the issue)
- [NestJS 10 is now available](https://trilon.io/blog/nestjs-10-is-now-available) — The official post on what's new in NestJS v10. (summary from the issue)
- [Eleventy returns to side-project status](https://www.zachleat.com/web/eleventy-side-project/) — Zach Leatherman says Eleventy goes back to being a side project after Netlify's sponsorship ended. (summary from the issue)

### Articles

- [A Look at the Architecture of an Early Stage SaaS](https://www.feelback.dev/blog/feelback-saas-launch-architecture/) — The Feelback team describes their stack: a Node API on Fly and a React SPA. (summary from the issue)
- [An Intro to Command Injection Vulnerabilities in Node.js](https://www.nodejs-security.com/blog/introduction-command-injection-vulnerabilities-nodejs-javascript) — Liran Tal shows how commands built from untrusted input become exploitable. (summary from the issue)
- [How to Create a Multi-Region Node.js Lambda API](https://thenewstack.io/tutorial-how-to-create-a-multi-region-node-js-lambda-api/) — Paul Scanlon builds one with Serverless Framework and multi-region CockroachDB. (summary from the issue)
- [Using PlanetScale with Serverless Framework Node Apps on AWS](https://planetscale.com/blog/using-planetscale-with-serverless-framework-node-apps-on-aws) — Matthieu Napoli connects Serverless Framework apps on AWS to PlanetScale. (summary from the issue)

### Code and tools

- [TestCafe 3.0 release](https://github.com/DevExpress/testcafe/releases/tag/v3.0.0) — TestCafe now controls Chromium browsers directly over the Chrome DevTools Protocol. (summary from the issue)
- [Shiki](https://github.com/shikijs/shiki) — A syntax highlighter using VS Code themes and grammars, covering 100+ languages. (summary from the issue)
- [google-spreadsheet 4.0](https://theoephraim.github.io/node-google-spreadsheet/) — Theo Ephraim's library for reading and writing Google Sheets documents. (summary from the issue)
- [DerbyJS 2.1](https://derbyjs.com/) — A 12-year-old MVC framework for realtime, collaborative apps. (summary from the issue)
- [Dependency management UI for VS Code](https://npm.kasper.io/) — Kasper Mikiewicz's sidebar extension for managing npm, yarn and pnpm dependencies. (summary from the issue)
- [N|Solid v4.9.4](https://nodesource.com/blog/announcing-NSolid-version-494) — NodeSource's announcement of a new N|Solid runtime release. (summary from the issue)

## Packages and tools

- [Kysely](https://github.com/kysely-org/kysely) — Type-safe SQL query builder for Node, Deno and browsers · area: databases-orms
- [Node.js](https://nodejs.org/) — Runtime; security releases 20.3.1, 18.16.1 and 16.20.1 · area: runtime
- [typescript](https://www.npmjs.com/package/typescript) — 5.2 adds the `using` keyword for resource disposal · area: build-tooling
- [Socket](https://socket.dev/) — Supply-chain security scanner for npm packages · area: security
- [NestJS](https://github.com/nestjs/nest) — Server framework; v10 released · area: web-frameworks
- [Eleventy](https://www.11ty.dev/) — Static site generator, now back to side-project status · area: frontend-ui
- [Nightwatch.js](https://github.com/nightwatchjs/nightwatch) — End-to-end web testing framework; 3.0 adds component testing and test doubles · area: testing
- [TestCafe](https://github.com/DevExpress/testcafe) — End-to-end testing; 3.0 drives Chromium over CDP · area: testing
- [Shiki](https://github.com/shikijs/shiki) — Syntax highlighter using VS Code themes · area: frontend-ui
- [google-spreadsheet](https://github.com/theoephraim/node-google-spreadsheet) — Google Sheets API wrapper; 4.0 released · area: utilities
- [DerbyJS](https://github.com/derbyjs/derby) — Realtime MVC framework; 2.1 released · area: web-frameworks
- [docx](https://github.com/dolanmiu/docx) — Generates Word documents from JavaScript; 8.1 released · area: utilities
- [BullMQ](https://github.com/taskforcesh/bullmq) — Redis-based distributed queue; 4.1 released · area: messaging-queues
- [Octokit.js](https://github.com/octokit/octokit.js) — Batteries-included GitHub SDK; 2.1 released · area: devops-infra
- [PureORM](https://github.com/craigmichaelmartin/pure-orm) — Maps SQL query results to objects; 4.0.1 released · area: databases-orms
- [wallpaper](https://github.com/sindresorhus/wallpaper) — Gets and sets the desktop wallpaper; 7.0 released · area: utilities
- [N|Solid](https://nodesource.com/blog/announcing-NSolid-version-494) — NodeSource's enterprise Node runtime; v4.9.4 released · area: observability
- [serverless](https://www.npmjs.com/package/serverless) — Framework for deploying Lambda APIs, used in two articles · area: devops-infra

## Worth learning next

- Try Kysely on a small service and compare its typed queries with an ORM.
- Follow Node's permission model as it matures, and what it can and can't protect.
- Learn how to call child processes safely with argument arrays.

## Source

- Issue on the web: https://nodeweekly.com/issues/492
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/188fdff70c321c77)
