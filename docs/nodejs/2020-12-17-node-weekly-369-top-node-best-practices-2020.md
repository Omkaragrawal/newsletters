---
title: "Node Weekly #369: The top Node best practices, ORMs, and tools of 2020"
source: "Node Weekly"
date: 2020-12-17
topic: nodejs
tags: [node-weekly, best-practices, year-in-review, orm, browser-automation]
link: "https://nodeweekly.com/issues/369"
gmail_thread: "17671954413a2124"
---

## Summary

The final issue of 2020 is a year-in-review of the most clicked items: the 100+ Node.js best practices guide, Prisma's ORM roundup, "You (Possibly) Don't Need Moment.js" and the CommonJS-versus-ESM explainer. Runners up include async hooks, event loop utilization, memory leaks and CLI best practices, and the top tools were Deno 1.0, Yarn 2, Socket.io 3, Fastify 3 and Playwright, whose 1.7 release adds Apple Silicon support. The next issue was due on January 7, 2021.

## Key takeaways

- The nodebestpractices repo (100+ practices in 8 sections, translated) was the year's most clicked resource.
- Native `Intl` and lighter libraries can replace Moment.js for most date work.
- Mixing CommonJS and ESM remains a common source of confusion; understanding the loading differences helps.
- Playwright 1.7.0 adds Apple Silicon support and a browser storage state API.
- Fastify 3.9.2 was released that week.

## Links

### The most clicked Node Weekly items of 2020

- [A Growing Collection of 100+ Node.js Best Practices](https://github.com/goldbergyoni/nodebestpractices#readme) — Regularly updated guide in eight sections, available in several languages. (summary from the issue)
- [11 Top Node ORMs, Query Builders & Database Libraries in 2020](https://www.prisma.io/dataguide/database-tools/top-nodejs-orms-query-builders-and-database-libraries-in-2020) — Prisma's roundup of Mongoose, Knex.js, Sequelize, Prisma and others, with natural bias. (summary from the issue)
- [You (Possibly) Don't Need Moment.js](https://github.com/you-dont-need/You-Dont-Need-Momentjs) — Cheat sheet of native and alternative replacements for Moment.js. (summary from the issue)
- [Node Modules at 'War': Why CommonJS and ES Modules Can't Get Along](https://redfin.engineering/node-modules-at-war-why-commonjs-and-es-modules-cant-get-along-9617135eeca1) — Why the two module systems clash and how to handle both. (summary from the issue)
- [How I Build Backends for Webapps](https://github.com/fpereiro/backendlore) — Opinionated guide to building and deploying Node apps, from architecture to SSL, storage and notifications. (summary from the issue)

### Runners up

- [Exploring Node.js Async Hooks](https://blog.appsignal.com/2020/09/30/exploring-nodejs-async-hooks.html) — Examples of tracking async resources with async hooks. (summary from the issue)
- [An Introduction to Event Loop Utilization](https://nodesource.com/blog/event-loop-utilization-nodejs) — Trevor Norris on measuring event loop activity. (summary from the issue)
- [A Practical Guide to Memory Leaks in Node](https://www.arbazsiddiqui.me/a-practical-guide-to-memory-leaks-in-nodejs/) — Hands-on guide to finding and fixing leaks. (summary from the issue)
- [The Largest Collection of Node.js CLI Apps Best Practices](https://github.com/lirantal/nodejs-cli-apps-best-practices) — Liran Tal's best practices for command line apps. (summary from the issue)
- [Google Sheets for Developers](https://www.youtube.com/watch?v=77toMO9-kQc) — Video on using Google Sheets from Node. (summary from the issue)

### Most clicked Node tools and projects of 2020

- [Deno 1.0: What You Need to Know](https://blog.logrocket.com/deno-1-0-what-you-need-to-know/) — Overview of Deno 1.0, Ryan Dahl's newer runtime. (summary from the issue)
- [Introducing Yarn 2](https://dev.to/arcanis/introducing-yarn-2-4eh1) — Yarn 2's fundamental changes, which drew mixed reactions. (summary from the issue)
- [Socket.io 3.0 Released](https://socket.io/blog/socket-io-3-release/) — Release notes on why to use Socket.io and alternatives. (summary from the issue)
- [Playwright](https://github.com/microsoft/playwright) — Automation for Chromium, Firefox and WebKit; 1.7.0 adds Apple Silicon support and a storage API. (summary from the issue)
- [Fastify 3.0: A Fast 'Low-Overhead' Web Framework for Node](https://medium.com/@fastifyjs/fastify-v3-released-da4601d79a5) — The v3 release post, with 3.9.2 out that week. (summary from the issue)

## Packages and tools

- [nodebestpractices](https://github.com/goldbergyoni/nodebestpractices) — Node.js best practices guide. · area: utilities
- [prisma](https://www.npmjs.com/package/prisma) — Database toolkit behind the ORM roundup. · area: databases-orms
- [moment](https://www.npmjs.com/package/moment) — Date library that the cheat sheet suggests replacing. · area: utilities
- [Deno](https://blog.logrocket.com/deno-1-0-what-you-need-to-know/) — Alternative JavaScript and TypeScript runtime; 1.0 released in 2020. · area: runtime
- [yarn](https://dev.to/arcanis/introducing-yarn-2-4eh1) — Package manager; Yarn 2 released in 2020. · area: build-tooling
- [socket.io](https://socket.io/blog/socket-io-3-release/) — Realtime framework; 3.0 released. · area: http-networking
- [playwright](https://github.com/microsoft/playwright) — Browser automation; 1.7.0 adds Apple Silicon support. · area: testing
- [fastify](https://www.npmjs.com/package/fastify) — Web framework; 3.9.2 released. · area: web-frameworks

## Worth learning next

- Work through the nodebestpractices sections on error handling and production practices.
- Memory leak hunting with heap snapshots and allocation timelines.

## Source

- Issue on the web: https://nodeweekly.com/issues/369
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17671954413a2124)
