---
title: "Node Weekly #356: Important Node security releases for 10.x, 12.x, and 14.x"
source: "Node Weekly"
date: 2020-09-17
topic: nodejs
tags: [node-weekly, security-releases, browser-automation, express, oauth]
link: "https://nodeweekly.com/issues/356"
gmail_thread: "1749d0086c1111ed"
---

## Summary

Node ships security releases for every supported line (10.22.1, 12.18.4, 14.11.0) fixing request smuggling, a Node 14 DoS and buffer overflows. Playwright 1.4 adds a recording CLI, and Telegraf is highlighted for Telegram bots. Talks and tutorials include Dan Shaw's Node history, Express performance advice and serverless OAuth with Grant, and tools include chrome-aws-lambda and the Braintree Node library 3.0.

## Key takeaways

- Upgrade to 10.22.1, 12.18.4 or 14.11.0: they fix HTTP request smuggling, a DoS on 14.x and buffer overflows via `fs.realpath.native`.
- Playwright 1.4's CLI records interactions to generate scripts, takes screenshots and can experimentally record video.
- Express's own performance guide splits advice into code changes (compression, no sync calls, proper logging) and ops changes (NODE_ENV, clustering, restarts).
- Grant's OAuth proxy now runs on Lambda, Azure Functions, Cloud Functions and Vercel.
- chrome-aws-lambda packages headless Chromium for AWS Lambda.

## Links

- [Node.js September 2020 Security Releases](https://nodejs.org/en/blog/vulnerability/september-2020-security-releases/) — Details of the three fixed vulnerabilities and the patched versions. (summary from the issue)
- [Playwright 1.4](https://github.com/microsoft/playwright/releases/tag/v1.4.0) — Release adding a recording CLI, screenshots and experimental video capture. (summary from the issue)
- [Telegraf](https://telegraf.js.org/) — Docs for a modern Telegram bot framework for Node. (summary from the issue)
- [How I Built a Serverless Recipe App with FaunaDB and Vue.js](https://ttntm.me/blog/serverless-recipes-app-faunadb-vuejs/) — A serverless CRUD recipe app with FaunaDB and Vue instead of Express and a traditional database. (summary from the issue)

### Tutorials and Stories

- [What I Didn't Do and Why: A Node Story with Dan Shaw](https://www.youtube.com/watch?v=0Kjp7d-P-kk) — Hour-long talk by a Node.js Foundation and NodeSource founder on his history with Node. (summary from the issue)
- [Performance Best Practices When Using Express in Production](https://expressjs.com/en/advanced/best-practice-performance.html) — Express's guide to code-level and operations-level performance. (summary from the issue)
- [Running a Serverless OAuth Proxy with Grant](https://dev.to/simov/serverless-oauth-proxy-1h84) — Grant now works out of the box on major serverless platforms. (summary from the issue)
- [Working with OAuth in Node.js CLI Apps](http://thecodebarbarian.com/oauth-in-nodejs-cli-apps.html) — How to implement OAuth flows in command line apps. (summary from the issue)
- [How to Debug a Node App Deployed with Jenkins X using Rookout](https://www.rookout.com/blog/how-to-debug-a-node-js-application-deployed-with-jenkins-x) — Debugging a Node app on the Kubernetes-focused Jenkins X with Rookout. (summary from the issue)

### Tools, Resources and Libraries

- [npm v7.0.0 Beta 11 Released](https://blog.npmjs.org/post/629438943993200641/release-v700-beta11) — Another beta, as a few issues delayed the release candidate. (summary from the issue)
- [chrome-aws-lambda](https://github.com/alixaxel/chrome-aws-lambda) — Frequently updated Chromium binary for AWS Lambda. (summary from the issue)
- [Gemini 4](https://github.com/Gabe-H/Gemini) — Electron app showing what's playing on Spotify. (summary from the issue)
- [The Braintree Node.js Library 3.0](https://github.com/braintree/braintree_node) — First major update in years to Braintree's payments client. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; security releases 10.22.1, 12.18.4 and 14.11.0. · area: runtime
- [playwright](https://github.com/microsoft/playwright) — Cross-browser automation; 1.4 adds a recorder CLI. · area: testing
- [telegraf](https://telegraf.js.org/) — Telegram bot framework. · area: utilities
- [faunadb](https://www.npmjs.com/package/faunadb) — FaunaDB JavaScript driver used in the recipe app. · area: databases-orms
- [express](https://expressjs.com/en/advanced/best-practice-performance.html) — Web framework; production performance guide. · area: web-frameworks
- [grant](https://www.npmjs.com/package/grant) — OAuth proxy, now serverless-ready. · area: security
- [Rookout](https://www.rookout.com/blog/how-to-debug-a-node-js-application-deployed-with-jenkins-x) — Live debugging tool for deployed apps. · area: observability
- [npm](https://www.npmjs.com/package/npm) — Package manager; v7 beta 11. · area: build-tooling
- [chrome-aws-lambda](https://github.com/alixaxel/chrome-aws-lambda) — Chromium for Lambda. · area: devops-infra
- [Gemini](https://github.com/Gabe-H/Gemini) — Spotify now-playing viewer. · area: utilities
- [braintree](https://github.com/braintree/braintree_node) — Braintree payments client; 3.0 released. · area: utilities

## Worth learning next

- HTTP request smuggling: how it works and how proxies and Node parsers defend against it.
- Running Node behind a process manager or cluster for multi-core production use.

## Source

- Issue on the web: https://nodeweekly.com/issues/356
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1749d0086c1111ed)
