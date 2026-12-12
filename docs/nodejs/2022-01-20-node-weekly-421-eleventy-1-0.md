---
title: "Node Weekly #421: Eleventy 1.0"
source: "Node Weekly"
date: 2022-01-20
topic: nodejs
tags: [node-weekly, static-site-generators, nodejs-releases, http-clients, sqlite]
link: "https://nodeweekly.com/issues/421"
gmail_thread: "17e7872800b98a21"
---

## Summary

Eleventy, the Node-based static site generator, reached 1.0, and the Remix team published its own comparison of Remix and Next.js. Node 17.4.0 shipped with libuv and npm upgrades, Faker.js restarted under a community team, and the tools section covers better-sqlite3 7.5, Dynamoose and Discord.js.

## Key takeaways

- Eleventy 1.0 is out: it turns a folder of templates into a static HTML site and is a Node alternative to Jekyll.
- Node 17.4.0 upgrades libuv and npm, adds small stream additions, and lets child_process.fork() take a URL.
- Faker.js has been revived by a new team at fakerjs.dev after its author wiped the original.
- Node 17+ has a built-in structuredClone() for deep-cloning values, so you can drop ad-hoc deep-clone helpers.
- Undici's design means common HTTP mocking approaches (patching http) don't apply; use its own mocking tools instead.
- better-sqlite3 7.5 moves to SQLite 3.37, removes a dependency and shrinks the install.

## Links

- [Remix vs Next.js](https://remix.run/blog/remix-vs-next) — The Remix team's comparison of the two React frameworks, written with an open methodology. (summary from the issue)
- [Eleventy v1.0: The Node-Powered Static Site Generator](https://www.11ty.dev/) — Home of Eleventy, which builds static HTML sites from a directory of templates. (summary from the issue)
- [Eleventy v1.0.0 release notes](https://github.com/11ty/eleventy/releases/tag/v1.0.0) — The GitHub release notes for Eleventy 1.0. (summary from the issue)
- [Node v17.4.0 (Current) Released](https://nodejs.org/en/blog/release/v17.4.0/) — Release with many small fixes, libuv and npm upgrades, minor stream additions and URL support in child_process.fork. (summary from the issue)

### In brief

- [The Faker project has had a fresh start](https://fakerjs.dev/update.html) — Update from the new team that has taken over Faker.js, with its plans. (summary from the issue)
- [Next 10](https://github.com/nodejs/next-10) — Node project group planning the next ten years of Node. (summary from the issue)
- [Next 10 mini summit issue](https://github.com/nodejs/next-10/issues/108) — Details of the January 27 mini summit aimed at people interested in HTTP or documentation. (summary from the issue)
- [Reminder about structuredClone()](https://twitter.com/simonplend/status/1483789097734918152) — Simon Plenderleith points out that Node 17 and later ship structuredClone() for deep copies. (summary from the issue)

### Articles

- [Mocking With Undici Like a Pro](https://fusebit.io/blog/undici-mocking/) — Explains why Undici needs a different approach to HTTP mocking and shows how to do it. (summary from the issue)
- [Creating an AWS Lambda Function with nbb](https://blog.michielborkent.nl/aws-lambda-nbb.html) — Guide to running nbb, a ClojureScript scripting environment on Node, as a Lambda function. (summary from the issue)
- [Create An Open Graph Image Generator with Node](https://blog.logrocket.com/create-open-graph-image-generator-node-js/) — Tutorial building a Node server that renders Open Graph images on the fly. (summary from the issue)
- [How to Set Up a Node Project with TypeScript](https://blog.appsignal.com/2022/01/19/how-to-set-up-a-nodejs-project-with-typescript.html) — Step-by-step setup of a basic Node project written in TypeScript. (summary from the issue)

### Code & Tools

- [NodeBB 1.19.0](https://github.com/NodeBB/NodeBB) — Mature GPL-licensed forum software built on Node. (summary from the issue)
- [better-sqlite3 7.5](https://github.com/JoshuaWise/better-sqlite3) — Fast synchronous SQLite3 library; this release moves to SQLite 3.37 and trims the install. (summary from the issue)
- [Dynamoose 2.8](https://github.com/dynamoose/dynamoose) — Mongoose-style modelling library for Amazon DynamoDB. (summary from the issue)
- [Rockpack 2.0](https://github.com/AlexSergey/rockpack) — React app builder focused on quick setup, now with server-side rendering. (summary from the issue)
- [Discord.js 13.6.0](https://github.com/discordjs/discord.js) — Library for building Discord bots against Discord's API. (summary from the issue)

## Packages and tools

- [Remix](https://remix.run/) — Full-stack React framework compared with Next.js. · area: web-frameworks
- [next](https://www.npmjs.com/package/next) — React framework for server-rendered and static apps. · area: web-frameworks
- [Eleventy](https://www.11ty.dev/) — Static site generator; 1.0 released. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; 17.4.0 upgrades libuv and npm and adds URL support to child_process.fork. · area: runtime
- [Faker](https://fakerjs.dev/) — Fake data generator, now community maintained. · area: testing
- [undici](https://www.npmjs.com/package/undici) — HTTP/1.1 client for Node with its own mocking support. · area: http-networking
- [nbb](https://www.npmjs.com/package/nbb) — ClojureScript scripting on Node, usable on AWS Lambda. · area: runtime
- [typescript](https://www.npmjs.com/package/typescript) — Typed JavaScript, used to set up a Node project. · area: build-tooling
- [NodeBB](https://github.com/NodeBB/NodeBB) — Forum software built on Node; 1.19.0 released. · area: web-frameworks
- [better-sqlite3](https://github.com/JoshuaWise/better-sqlite3) — SQLite3 driver; 7.5 updates to SQLite 3.37 and drops a dependency. · area: databases-orms
- [dynamoose](https://github.com/dynamoose/dynamoose) — DynamoDB modelling tool; 2.8 released. · area: databases-orms
- [rockpack](https://github.com/AlexSergey/rockpack) — React app builder; 2.0 adds SSR. · area: build-tooling
- [discord.js](https://github.com/discordjs/discord.js) — Discord API library; 13.6.0 released. · area: utilities

## Worth learning next

- Undici's MockAgent for testing code that makes HTTP calls.
- When a static generator like Eleventy beats a full framework like Next.js or Remix.

## Source

- Issue on the web: https://nodeweekly.com/issues/421
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17e7872800b98a21)
