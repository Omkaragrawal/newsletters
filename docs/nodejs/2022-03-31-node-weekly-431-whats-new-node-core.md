---
title: "Node Weekly #431: A roundup of what's new in Node.js core"
source: "Node Weekly"
date: 2022-03-31
topic: nodejs
tags: [node-weekly, nodejs-core, postgres, electron, http-clients]
link: "https://nodeweekly.com/issues/431"
gmail_thread: "17fe0a303031a2b4"
---

## Summary

Simon Plenderleith rounded up recent Node core improvements ahead of Node 18, and Electron 18 moved to Chrome 100, V8 10.0 and Node 16.13.2. Postgres.js 3.0 and Slonik 28 gave two Postgres client options, Undici reached 5.0, and articles covered serverless APIs with AWS SAM, Google Calendar webhooks and writing a linter with tree-sitter.

## Key takeaways

- Node 18 was close, and recent core additions were summarised in a March 2022 roundup.
- Electron 18 upgrades to Chrome 100, V8 10.0 and Node 16.13.2.
- Postgres.js 3.0 is a fast client for Node and Deno with realtime subscriptions and async cursors; Slonik 28 is an alternative.
- Undici 5.0, the Node team's HTTP/1.1 client, is out.
- Calendar push notifications (webhooks) avoid polling when reacting to Google Calendar changes.
- Docker builds for Node can be sped up a lot with layer caching and careful ordering.

## Links

- [What's New in Node Core: March 2022 Edition](https://simonplend.com/whats-new-in-node-js-core-march-2022-edition/) — Roundup of recent Node core improvements, with Node 18 nearly here. (summary from the issue)
- [Electron 18.0.0 Released](https://www.electronjs.org/blog/electron-18-0) — Electron 18 with Chrome 100, V8 10.0 and Node 16.13.2. (summary from the issue)
- [Postgres.js 3.0](https://github.com/porsager/postgres) — Fast, full-featured Postgres client for Node and Deno with realtime subscriptions and async cursors. (summary from the issue)
- [Slonik](https://github.com/gajus/slonik) — Alternative Postgres client mentioned alongside Postgres.js. (summary from the issue)
- [Slonik v28.0.0](https://github.com/gajus/slonik/releases/tag/v28.0.0) — The new Slonik major release. (summary from the issue)

### Articles

- [Build Serverless APIs with Node.js and AWS Lambda](https://blog.appsignal.com/2022/03/23/build-serverless-apis-with-nodejs-and-aws-lambda.html) — Introduction to creating and deploying Lambda functions with Node and AWS SAM. (summary from the issue)
- [Using Google Calendar Webhooks with Node](https://fusebit.io/blog/google-calendar-webhooks/) — Reacting to calendar changes, such as posting to Slack, with push notifications instead of polling. (summary from the issue)
- [Zach Leatherman on Going Full-Time on the Eleventy SSG](https://changelog.com/jsparty/217) — JS Party episode on Zach Leatherman working full time on Eleventy at Netlify. (summary from the issue)
- [How to Write a Linter Using tree-sitter in An Hour](https://siraben.dev/2022/03/22/tree-sitter-linter.html) — Quick walkthrough of building a linter with tree-sitter. (summary from the issue)
- [How to Upload PDF Files to Azure Storage from Node](https://spin.atomicobject.com/2022/03/25/azure-storage-node-js/) — Guide to sending PDFs to Azure Storage from a Node app. (summary from the issue)
- [Creating Node Docker Images That Build in 2 Seconds (Sort Of)](https://xmorse.xyz/blog/creating-node-js-docker-images-that-build-in-2-seconds-c428aec57fd44a9f93957bdf2ebf4f54) — Techniques for much faster Docker image builds for Node apps. (summary from the issue)

### Code & Tools

- [Hackathon Starter](https://github.com/sahat/hackathon-starter) — Recently updated Node web app boilerplate with auth, OAuth, Bootstrap 5 and account management. (summary from the issue)
- [Quickgres 0.4.2](https://github.com/kig/quickgres) — Pure-JavaScript Postgres client that speaks the wire protocol with no dependencies. (summary from the issue)
- [Strom](https://github.com/lewisdiamond/stromjs) — About twenty dependency-free helpers to concat, filter, map and merge streams. (summary from the issue)
- [Venode](https://github.com/Aslemammad/venode) — Experimental Node runner that supports some Deno features. (summary from the issue)
- [Undici 5.0](https://github.com/nodejs/undici/releases/tag/v5.0.0) — New major of the Node team's modern HTTP/1.1 client. (summary from the issue)
- [Nano 10.0](https://github.com/apache/couchdb-nano) — Official Apache CouchDB library for Node. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; recent core additions rounded up ahead of Node 18. · area: runtime
- [Electron](https://www.electronjs.org/) — Desktop framework; 18.0 with Chrome 100 and V8 10.0. · area: frontend-ui
- [postgres](https://github.com/porsager/postgres) — Postgres.js client for Node and Deno; 3.0 released. · area: databases-orms
- [slonik](https://github.com/gajus/slonik) — Postgres client with strict typing; 28.0 released. · area: databases-orms
- [tree-sitter](https://www.npmjs.com/package/tree-sitter) — Parser generator and incremental parsing library used to write a linter. · area: build-tooling
- [hackathon-starter](https://github.com/sahat/hackathon-starter) — Node web app boilerplate. · area: web-frameworks
- [quickgres](https://github.com/kig/quickgres) — Pure-JS Postgres client; 0.4.2. · area: databases-orms
- [strom](https://github.com/lewisdiamond/stromjs) — Dependency-free stream utilities. · area: utilities
- [venode](https://github.com/Aslemammad/venode) — Node runner with some Deno features. · area: runtime
- [undici](https://github.com/nodejs/undici) — HTTP/1.1 client; 5.0 released. · area: http-networking
- [nano](https://github.com/apache/couchdb-nano) — Official CouchDB client; 10.0 released. · area: databases-orms

## Worth learning next

- Postgres.js vs Slonik vs pg: tagged templates, typing and pooling.
- Caching npm installs in multi-stage Docker builds.
- Webhook-driven integrations instead of polling.

## Source

- Issue on the web: https://nodeweekly.com/issues/431
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17fe0a303031a2b4)
