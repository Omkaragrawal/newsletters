---
title: "Node Weekly #453: Using ML to rewrite a test suite to Playwright"
source: "Node Weekly"
date: 2022-09-08
topic: nodejs
tags: [node-weekly, event-loop, playwright, dependabot, postgres]
link: "https://nodeweekly.com/issues/453"
gmail_thread: "1831dae13ccbbe4e"
---

## Summary

Axel Rauschmayer gives a compact technical overview of Node's architecture and event loop, drawn from his upcoming book. Gajus Kuizinas tries moving a Cypress suite to Playwright with Copilot and GPT-3, with partial success, and GitHub's Dependabot now opens PRs for vulnerable transitive npm dependencies. Tools include GradeJS for spotting packages in production webpack bundles, npm-check-updates, Kanel for Postgres-to-TypeScript types and fast-querystring.

## Key takeaways

- Axel's overview covers Node's main parts: V8, libuv, the event loop phases and how async work is scheduled.
- AI-assisted test migration (Copilot, GPT-3) got partway from Cypress to Playwright but needed manual review.
- Dependabot security updates now raise PRs for vulnerable transitive npm dependencies, not just direct ones.
- npm-check-updates bumps package.json to latest versions; `-i` lets you choose upgrades one by one.
- Kanel generates TypeScript types by inspecting a live Postgres database.
- Fly.io, Railway and Render are options for hosting a Node app plus Postgres.

## Links

### Top stories

- [An Overview of Node's Architecture, Event Loop, and More](https://2ality.com/2022/09/nodejs-overview.html) — Dr. Axel Rauschmayer's concise technical tour of Node's key elements, a byproduct of his forthcoming Node book. (summary from the issue)
- [Deep JavaScript](https://exploringjs.com/deep-js/) — Another of Axel's books, mentioned alongside the overview. (summary from the issue)
- [Rewriting Tests from Cypress to Playwright with AI](https://contra.com/p/PWBcPYZc-rewriting-tests-from-cypress-to-playwright-using-gpt-3) — Gajus Kuizinas migrated an integration suite using GitHub Copilot and then GPT-3, with partial success. (summary from the issue)
- [GradeJS](https://gradejs.com/) — Tries to identify the npm packages inside minified or tree-shaken webpack 3-5 production bundles. (summary from the issue)

### Articles

- [Deploying a Node App and Postgres Database to Fly.io](https://simonplend.com/deploying-a-node-app-and-postgres-database-to-fly-io/) — Simon Plenderleith shows how easily a Node app and Postgres can be deployed on Fly.io. (summary from the issue)
- [Fly.io](https://fly.io/) — The app host used in the article. (summary from the issue)
- [Railway](https://railway.app/) — An alternative app host mentioned. (summary from the issue)
- [Render](https://render.com/) — Another alternative host mentioned. (summary from the issue)
- [Dependabot Unlocks Transitive Dependencies for npm Projects](https://github.blog/changelog/2022-09-07-dependabot-unlocks-transitive-dependencies-for-npm-projects/) — Repos with Dependabot security updates now get PRs for vulnerable transitive npm dependencies. (summary from the issue)
- [Containerize your Development with VS Code Dev Containers](https://www.youtube.com/watch?v=cB86HE_HIDc) — An eight-minute video on using Docker containers as reproducible dev environments in VS Code. (summary from the issue)
- [VS Code dev containers docs](https://code.visualstudio.com/docs/remote/containers) — Official documentation for developing inside containers. (summary from the issue)

### Code and tools

- [npm-check-updates](https://github.com/raineorshine/npm-check-updates) — Updates package.json dependencies to the latest versions, with an interactive `-i` mode. (summary from the issue)
- [Sam Selikoff on npm-check-updates](https://twitter.com/samselikoff/status/1566842918941360128) — A post reminding people of the tool. (summary from the issue)
- [ZIPMonster](https://github.com/russo-programmisto/zip-monster) — Wraps US ZIP code data with query functions such as finding neighbouring codes. (summary from the issue)
- [Kanel](https://kristiandupont.github.io/kanel/) — Generates TypeScript types by inspecting a live Postgres database, a sort of reverse ORM. (summary from the issue)
- [Kanel GitHub repo](https://github.com/kristiandupont/kanel) — Source code for Kanel. (summary from the issue)
- [fast-querystring](https://github.com/anonrig/fast-querystring) — A query string parser modestly faster than `node:querystring`. (summary from the issue)
- [Marked 4.1](https://github.com/markedjs/marked) — A fast Markdown parser and compiler for browser and server. (summary from the issue)
- [Marked demo](https://marked.js.org/demo/) — An online demo of the parser. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime whose architecture and event loop the lead article explains. · area: runtime
- [playwright](https://www.npmjs.com/package/playwright) — Browser testing framework a Cypress suite was migrated to. · area: testing
- [cypress](https://www.npmjs.com/package/cypress) — End-to-end testing tool migrated away from in the article. · area: testing
- [GradeJS](https://gradejs.com/) — Detects npm packages in production webpack bundles. · area: build-tooling
- [Fly.io](https://fly.io/) — App host for Node apps and Postgres. · area: devops-infra
- [Railway](https://railway.app/) — App hosting platform. · area: devops-infra
- [Render](https://render.com/) — App hosting platform. · area: devops-infra
- [Dependabot](https://github.blog/changelog/2022-09-07-dependabot-unlocks-transitive-dependencies-for-npm-projects/) — Dependency updater; now fixes vulnerable transitive npm dependencies. · area: security
- [VS Code Dev Containers](https://code.visualstudio.com/docs/remote/containers) — Containerised development environments in VS Code. · area: devops-infra
- [npm-check-updates](https://github.com/raineorshine/npm-check-updates) — Upgrades package.json dependencies to latest versions. · area: build-tooling
- [zip-monster](https://github.com/russo-programmisto/zip-monster) — US ZIP code data and queries. · area: utilities
- [kanel](https://github.com/kristiandupont/kanel) — Generates TypeScript types from a Postgres schema. · area: databases-orms
- [fast-querystring](https://github.com/anonrig/fast-querystring) — Faster query string parser. · area: http-networking
- [marked](https://github.com/markedjs/marked) — Markdown parser and compiler; 4.1 released. · area: utilities

## Worth learning next

- The phases of the Node event loop and where promises, timers and I/O callbacks run.
- Generating DB types from the schema (Kanel) versus ORM-first approaches.

## Source

- Issue on the web: https://nodeweekly.com/issues/453
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1831dae13ccbbe4e)
