---
title: "Node Weekly #428: What hides in your node_modules?"
source: "Node Weekly"
date: 2022-03-10
topic: nodejs
tags: [node-weekly, supply-chain-security, nodejs-releases, streams, process-management]
link: "https://nodeweekly.com/issues/428"
gmail_thread: "17f74b75485c5efc"
---

## Summary

Socket launched with a look at how malicious packages abuse node_modules and a scanner that characterises what npm packages actually do. Node 17.7.0 brought nghttp2 and npm 8.5.2 updates and new net.Socket and net.Server options, and the articles cover PM2 process management, streams, and the Fetch API's arrival in Node.

## Key takeaways

- Supply-chain attacks hide in install scripts and dependency code; Socket scans package code for risky behaviour such as network, filesystem or shell access and shows it on package pages.
- Node 17.7.0 updates nghttp2 and npm (8.5.2) and adds new options to net.Socket and net.Server.
- PM2 keeps Node processes running and restarts them on crash; a full guide covers clustering and logs.
- Undici 4.15 continues to mature as Node's HTTP/1.1 client, and Bree 8.0 schedules jobs with cron, dates or human-readable intervals.
- Elasticsearch client 8.1.0 adds compatibility with Elasticsearch 8.1.

## Links

- [What's Really Going On Inside Your node_modules Folder?](https://socket.dev/blog/inside-node-modules) — Explains how malicious packages misuse node_modules and why supply-chain attacks are growing. (summary from the issue)
- [Node v17.7.0 (Current) Released](https://nodejs.org/en/blog/release/v17.7.0/) — Release with nghttp2 and npm 8.5.2 updates and new net.Socket and net.Server options. (summary from the issue)
- [Socket: See Potential Security Issues for npm Packages](https://socket.dev/blog/introducing-socket) — Introduces Socket, which scans npm package code to describe its behaviour on each package page. (summary from the issue)
- [A Case Study on Moving from Next.js to Remix](https://www.adamcollier.co.uk/blog/moving-from-next-to-remix) — A developer describes rewriting a personal site from Next.js to Remix. (summary from the issue)
- [Making a Discord Playlist Bot with Serverless Cloud](https://www.serverless.com/blog/making-a-discord-playlist-bot-with-serverless-cloud) — Builds a Discord bot that adds songs to a shared Spotify playlist on Serverless Cloud. (summary from the issue)

### Articles

- [A Guide to Node Process Management with PM2](https://blog.appsignal.com/2022/03/09/a-complete-guide-to-nodejs-process-management-with-pm2.html) — How to keep Node processes running around the clock with PM2. (summary from the issue)
- [Diving into Node's Streams](https://nodesource.com/blog/dive-into-NodeJs-streams) — Tutorial on Node's streams abstraction. (summary from the issue)
- [USB Reverse Engineering and Writing Drivers](https://www.youtube.com/watch?v=is9wVOKeIjQ) — Low-level video on reverse-engineering USB devices and writing drivers with Node. (summary from the issue)
- [Securing the Open Source Supply Chain with Feross Aboukhadijeh](https://changelog.com/podcast/482) — Changelog episode on supply-chain security and treating dependencies as potentially malicious. (summary from the issue)
- [Deploying Your Node API to AWS Using Elastic Beanstalk](https://vkontech.com/deploying-your-node-api-to-aws-using-elastic-beanstalk-demo-project/) — Walkthrough of deploying a Node API on Elastic Beanstalk. (summary from the issue)
- [The Fetch API is Finally Coming to Node](https://blog.logrocket.com/fetch-api-node-js/) — Overview of the Fetch API landing in Node. (summary from the issue)

### Code & Tools

- [PSD: A Zero-Dependency Photoshop Parser](https://webtoon.github.io/psd/) — Parses PSD and PSB files in browser and Node, including layer and text info. (summary from the issue)
- [PSD on GitHub](https://github.com/webtoon/psd) — Source repository for the PSD parser. (summary from the issue)
- [Undici 4.15](https://github.com/nodejs/undici/releases/tag/v4.15.0) — Release moving the HTTP/1.1 client closer to being Node's best option. (summary from the issue)
- [Bree 8.0](https://jobscheduler.net/) — Job scheduler supporting cron, dates, ms, later and human-friendly syntax. (summary from the issue)
- [exiftool-vendored](https://github.com/photostructure/exiftool-vendored.js) — Fast cross-platform access to ExifTool for reading image metadata. (summary from the issue)
- [elasticsearch-js 8.1.0](https://github.com/elastic/elasticsearch-js) — Official Elasticsearch client, now compatible with Elasticsearch 8.1. (summary from the issue)
- [AVA 4.1](https://github.com/avajs/ava) — Simple, fast Node test runner. (summary from the issue)
- [fastify-websocket](https://github.com/fastify/fastify-websocket) — Plugin adding basic WebSocket support to Fastify. (summary from the issue)
- [Dynamodump 2.0](https://github.com/mifi/dynamodump) — CLI for backing up and restoring DynamoDB schemas and data. (summary from the issue)
- [ssh2 v1.7](https://github.com/mscdex/ssh2) — Pure-JavaScript SSH2 client and server modules. (summary from the issue)

## Packages and tools

- [Socket](https://socket.dev/blog/introducing-socket) — Scanner that flags risky behaviour in npm packages. · area: security
- [Node.js](https://nodejs.org/) — Runtime; 17.7.0 updates nghttp2 and npm. · area: runtime
- [pm2](https://www.npmjs.com/package/pm2) — Production process manager for Node. · area: devops-infra
- [@webtoon/psd](https://github.com/webtoon/psd) — Zero-dependency PSD/PSB parser. · area: utilities
- [undici](https://github.com/nodejs/undici) — HTTP/1.1 client; 4.15 released. · area: http-networking
- [bree](https://jobscheduler.net/) — Job scheduler for Node; 8.0 released. · area: messaging-queues
- [exiftool-vendored](https://github.com/photostructure/exiftool-vendored.js) — ExifTool wrapper for image metadata. · area: utilities
- [@elastic/elasticsearch](https://github.com/elastic/elasticsearch-js) — Official Elasticsearch client; 8.1.0 adds ES 8.1 support. · area: databases-orms
- [ava](https://github.com/avajs/ava) — Test runner; 4.1 released. · area: testing
- [fastify-websocket](https://github.com/fastify/fastify-websocket) — WebSocket support for Fastify. · area: web-frameworks
- [dynamodump](https://github.com/mifi/dynamodump) — DynamoDB backup and restore CLI; 2.0 released. · area: databases-orms
- [ssh2](https://github.com/mscdex/ssh2) — SSH2 client and server; 1.7 released. · area: http-networking

## Worth learning next

- Auditing install scripts and package capabilities before adding dependencies.
- Readable, Writable and Transform streams with pipeline() and backpressure.
- PM2 cluster mode vs container-level scaling.

## Source

- Issue on the web: https://nodeweekly.com/issues/428
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17f74b75485c5efc)
