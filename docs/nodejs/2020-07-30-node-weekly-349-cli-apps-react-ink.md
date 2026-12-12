---
title: "Node Weekly #349: Building command line apps with React, Node and Ink"
source: "Node Weekly"
date: 2020-07-30
topic: nodejs
tags: [node-weekly, cli-tools, react, mongodb, benchmarking]
link: "https://nodeweekly.com/issues/349"
gmail_thread: "173a0d6407ff686d"
---

## Summary

Ink 3 lets you build terminal UIs with React components, and Node 14.7.0 is a small release that bumps npm to 6.14.7. Google Cloud Functions adds Node 12 and Cloudflare announces Workers Unbound for longer-running functions. The issue closes with an interview with Valeri Karpov (The Code Barbarian) about MongoDB, Mongoose and writing technical books, alongside tools like AutoCannon, Hexo 5 and macintosh.js.

## Key takeaways

- Ink 3.0 brings React's component model to command line apps.
- Node 14.7.0 is minor: npm 6.14.7 plus small core tweaks.
- Google Cloud Functions now runs Node 12; Cloudflare Workers Unbound targets longer execution times.
- Git 2.28 adds `init.defaultBranch` so new repos can use a branch name other than `master`.
- AutoCannon is a wrk-style HTTP/1.1 benchmark tool in Node with pipelining and HTTPS support.
- Karpov's view: Mongoose adds middleware, plugins, change tracking and validation on top of the native MongoDB driver.

## Links

- [Ink 3 Released: Yep, You Can Build CLI Apps with React Too](https://vadimdemedes.com/posts/ink-3) — Vadim Demedes announces Ink 3.0 for building command line interfaces with React components. (summary from the issue)
- [Node v14.7.0 (Current) Released](https://nodejs.org/en/blog/release/v14.7.0/) — Minor release upgrading npm to 6.14.7 with a few core tweaks. (summary from the issue)
- [How to Build a Discord Bot with Node.js](https://www.digitalocean.com/community/tutorials/how-to-build-a-discord-bot-with-node-js) — DigitalOcean tutorial creating a Discord bot from scratch with discord.js. (summary from the issue)

### Quick bytes

- [Google Cloud Functions Node.js runtime](https://cloud.google.com/functions/docs/concepts/nodejs-runtime) — Docs for the Cloud Functions Node runtime, which now includes Node 12. (summary from the issue)
- [Introducing Workers Unbound](https://blog.cloudflare.com/introducing-workers-unbound/) — Cloudflare's extension of Workers for functions that need longer execution times. (summary from the issue)

### Tutorials

- [Building Desktop Apps with Electron and Vue](https://www.smashingmagazine.com/2020/07/desktop-apps-electron-vue-javascript/) — What to consider when building a Vue.js desktop app with the Vue CLI Electron Builder plugin. (summary from the issue)
- [Working with the Slack API in Node](http://thecodebarbarian.com/working-with-the-slack-api-in-node-js.html) — Valeri Karpov covers the basics of sending Slack messages from Node. (summary from the issue)
- [How I Built a REST API Using Google Sheets](https://medium.com/better-programming/how-i-built-a-rest-api-using-google-sheets-5bbf356b01f0) — Uses Google Cloud Run with a Google Sheet as lightweight data storage behind an API. (summary from the issue)
- [Advice to Myself When Starting Out as a Software Developer](https://blog.pragmaticengineer.com/advice-to-myself-when-starting-as-a-software-developer/) — Gergely Orosz's career advice: keep learning, get comfortable with refactoring and testing, and teach others. (summary from the issue)
- [Working with Zip Files in Node](http://thecodebarbarian.com/working-with-zip-files-in-node-js.html) — Valeri Karpov's guide to reading and writing zip files in Node. (summary from the issue)

### Tools, Resources and Libraries

- [macintosh.js](https://github.com/felixrieseberg/macintosh.js) — Felix Rieseberg's Electron app emulating a 1991 Macintosh Quadra 900 running System 8. (summary from the issue)
- [Git 2.28 Released: A Look at What's New](https://github.blog/2020-07-27-highlights-from-git-2-28/) — GitHub's highlights of Git 2.28, led by the `init.defaultBranch` setting. (summary from the issue)
- [SheetSQL](https://github.com/joway/sheetsql) — Library for using Google Sheets as a simple database. (summary from the issue)
- [png-img 3.0](https://github.com/gemini-testing/png-img) — Yandex's light libpng wrapper, tested on Linux, macOS and Windows. (summary from the issue)
- [AutoCannon](https://github.com/mcollina/autocannon) — Matteo Collina's HTTP/1.1 benchmarking tool inspired by wrk, with pipelining and HTTPS. (summary from the issue)
- [Hexo 5.0](https://hexo.io/) — Major release of the Node-powered static blog framework. (summary from the issue)
- [Hexo 5.0.0 changelog](https://github.com/hexojs/hexo/releases/tag/5.0.0) — Release notes for Hexo 5.0. (summary from the issue)

### Interview

- [Valeri Karpov interview](https://superhighway.dev/valeri-karpov-interview) — The MEAN-coining author talks MongoDB's developer experience versus JSON-capable relational databases, what Mongoose adds, documentation style and self-publishing books. (summary from the issue)

## Packages and tools

- [ink](https://www.npmjs.com/package/ink) — React renderer for command line apps; 3.0 released. · area: cli-terminal
- [Node.js](https://nodejs.org/) — Runtime; 14.7.0 upgrades npm to 6.14.7. · area: runtime
- [discord.js](https://www.npmjs.com/package/discord.js) — Library for building Discord bots. · area: utilities
- [Google Cloud Functions](https://cloud.google.com/functions/docs/concepts/nodejs-runtime) — Serverless functions; adds Node 12. · area: devops-infra
- [Cloudflare Workers Unbound](https://blog.cloudflare.com/introducing-workers-unbound/) — Workers variant for longer-running functions. · area: devops-infra
- [electron](https://www.npmjs.com/package/electron) — Desktop app framework used with Vue in a tutorial. · area: frontend-ui
- [@slack/web-api](https://www.npmjs.com/package/@slack/web-api) — Slack's Node client for sending messages. · area: utilities
- [macintosh.js](https://github.com/felixrieseberg/macintosh.js) — Virtual Macintosh in Electron. · area: utilities
- [Git](https://github.blog/2020-07-27-highlights-from-git-2-28/) — Version control; 2.28 adds init.defaultBranch. · area: devops-infra
- [sheetsql](https://github.com/joway/sheetsql) — Google Sheets as a simple database. · area: databases-orms
- [png-img](https://github.com/gemini-testing/png-img) — libpng wrapper; 3.0 released. · area: utilities
- [autocannon](https://github.com/mcollina/autocannon) — HTTP/1.1 benchmarking tool. · area: testing
- [hexo](https://github.com/hexojs/hexo) — Static blog framework; 5.0 major release. · area: frontend-ui
- [mongoose](https://www.npmjs.com/package/mongoose) — MongoDB ODM discussed in the interview. · area: databases-orms

## Worth learning next

- Load-testing Node HTTP services with autocannon and reading latency percentiles.
- When an ODM like Mongoose helps versus the raw MongoDB driver.

## Source

- Issue on the web: https://nodeweekly.com/issues/349
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/173a0d6407ff686d)
