---
title: "Node Weekly #548: Tough cookies"
source: "Node Weekly"
date: 2024-09-17
topic: nodejs
tags: [node-weekly, child-process, deno, javascript-trademark, observability, mongodb]
link: "https://nodeweekly.com/issues/548"
gmail_thread: "192009be7c51eb98"
---

## Summary

Sindre Sorhus released nano-spawn, a small Execa-inspired alternative to `child_process`, a short documentary tells how Deno began, and an open letter asks Oracle to release the JavaScript trademark. Red Hat and IBM's Node.js Reference Architecture is now an e-book, a spreadsheet ranks 5,000 npm packages by traffic, and Eleventy joins Font Awesome. Tools include Chokidar 4, tough-cookie 5 (now TypeScript), Biome 1.9, FarmHash 4 and hot-shots, plus releases of the MongoDB driver 6.9, Express 4.21 and date-fns 4 with time zone support.

## Key takeaways

- nano-spawn offers the core of Execa in a much smaller package and is nicer to use than raw `child_process`; Execa 9.4.0 also shipped.
- The javascript.tm open letter asks Oracle to give up the JavaScript trademark, and readers can sign it.
- One npm package in the ranked spreadsheet accounts for 278 TB of registry traffic a week.
- Biome 1.9 formats and lints CSS, GraphQL and JavaScript with 97% Prettier compatibility.
- MongoDB Node driver 6.9 prepares for MongoDB 8.0, adds explicit resource management and deprecates MongoDB 3.6 support.
- date-fns 4.0 adds first-class time zone support.

## Links

- [nano-spawn](https://github.com/sindresorhus/nano-spawn) — A tiny Execa-inspired process runner and a better choice than plain `child_process`. (summary from the issue)
- [Execa](https://github.com/sindresorhus/execa) — Sindre Sorhus's full-featured process execution library. (summary from the issue)
- [Execa vs nano-spawn docs](https://github.com/sindresorhus/execa/blob/main/docs/small.md) — Docs comparing Execa with the smaller nano-spawn. (summary from the issue)
- [From Node.js to Deno: How It All Began](https://www.youtube.com/watch?v=zxitJn9MwYs) — A nine-minute documentary on Deno's origins with Ryan Dahl and Bert Belder. (summary from the issue)
- [JavaScript™: A Plea for Oracle to Release the JavaScript Trademark](https://javascript.tm/) — An open letter, open for signatures, asking Oracle to release the trademark. (summary from the issue)

### In brief

- [The Node.js Reference Architecture](https://developers.redhat.com/blog/2021/03/08/introduction-to-the-node-js-reference-architecture-part-1-overview) — Red Hat and IBM's collection of practices for building Node apps. (summary from the issue)
- [Node.js Reference Architecture e-book](https://developers.redhat.com/e-books/developers-guide-nodejs-reference-architecture) — The same guidance as an e-book (needs a Red Hat login). (summary from the issue)
- [npm package traffic spreadsheet](https://docs.google.com/spreadsheets/d/1oYJxQgMA7lQ6-wNaBKNNDz6vr3Yaa1EDsI_Hakr4ROg/edit?gid=1891857584#gid=1891857584) — 5,000 npm packages ranked by size, weekly downloads and traffic; one package serves 278 TB a week. (summary from the issue)
- [Eleventy](https://www.11ty.dev/) — The Node-powered static site generator. (summary from the issue)
- [Eleventy joins Font Awesome](https://www.11ty.dev/blog/eleventy-font-awesome/) — Announcement that the project is joining Font Awesome. (summary from the issue)

### Articles

- [A GitHub Trick to Find the Commit That Deleted a File](https://devblogs.microsoft.com/oldnewthing/20240909-00/?p=110234) — Raymond Chen's tip for locating the commit that removed a file. (summary from the issue)
- [Top 5 HTTP Request Libraries for Node.js](https://blog.appsignal.com/2024/09/11/top-5-http-request-libraries-for-nodejs.html) — AppSignal compares popular HTTP client libraries. (summary from the issue)

### Code and tools

- [Chokidar 4.0](https://github.com/paulmillr/chokidar) — Cross-platform file watching that normalizes `fs.watch` and `fs.watchFile` events. (summary from the issue)
- [tough-cookie 5.0](https://github.com/salesforce/tough-cookie) — Salesforce's RFC6265 cookie and CookieJar library, rewritten in TypeScript with API changes. (summary from the issue)
- [tough-cookie v5 discussion](https://github.com/salesforce/tough-cookie/discussions/452) — Notes on the 5.0 changes. (summary from the issue)
- [Biome v1.9](https://biomejs.dev/blog/biome-v1-9/) — Biome turns one and can now format and lint CSS, GraphQL and JavaScript with 97% Prettier compatibility. (summary from the issue)
- [Announcing Biome](https://biomejs.dev/blog/annoucing-biome/) — The original announcement of Biome as a Rome fork. (summary from the issue)
- [Prettier compatibility challenge](https://console.algora.io/challenges/prettier) — The bounty that pushed Biome's Prettier compatibility. (summary from the issue)
- [FarmHash 4.0](https://github.com/lovell/farmhash) — Node bindings to Google's fast non-cryptographic string hash functions. (summary from the issue)
- [Google FarmHash](https://github.com/google/farmhash) — The original C++ hash function family. (summary from the issue)
- [hot-shots](https://github.com/brightcove/hot-shots) — A StatsD, DogStatsD and Telegraf client that started as a modernized fork of node-statsd. (summary from the issue)
- [node-statsd](https://github.com/sivy/node-statsd) — The older client hot-shots forked from. (summary from the issue)

### Releases

- [MongoDB Node.js Driver 6.9](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.9.0) — Prepares for MongoDB 8.0, adds explicit resource management, deprecates MongoDB 3.6. (summary from the issue)
- [MongoDB version history](https://www.mongodb.com/resources/products/mongodb-version-history) — MongoDB's release timeline. (summary from the issue)
- [Express.js 4.21](https://github.com/expressjs/express/releases/tag/4.21.0) — Continued maintenance of the 4.x branch. (summary from the issue)
- [date-fns 4.0](https://blog.date-fns.org/v40-with-time-zone-support/) — The date utility library adds first-class time zone support. (summary from the issue)
- [Middy 5.5](https://github.com/middyjs/middy) — Middleware engine for AWS Lambda. (summary from the issue)
- [serve-static 2.1](https://github.com/expressjs/serve-static) — Serve static files from Node. (summary from the issue)
- [ssh2 1.16](https://github.com/mscdex/ssh2) — Pure JavaScript SSH2 client and server. (summary from the issue)
- [MikroORM 6.3.10](https://github.com/mikro-orm/mikro-orm) — TypeScript ORM release. (summary from the issue)
- [Wretch 2.10](https://github.com/elbywan/wretch) — A tiny fluent wrapper around `fetch`. (summary from the issue)
- [milliparsec 4.0](https://github.com/tinyhttp/milliparsec) — A tiny body parser. (summary from the issue)

## Packages and tools

- [nano-spawn](https://github.com/sindresorhus/nano-spawn) — Small process execution library. · area: cli-terminal
- [execa](https://github.com/sindresorhus/execa) — Process execution; 9.4.0 released. · area: cli-terminal
- [@11ty/eleventy](https://www.11ty.dev/) — Static site generator joining Font Awesome. · area: frontend-ui
- [chokidar](https://github.com/paulmillr/chokidar) — File watcher; 4.0 released. · area: utilities
- [tough-cookie](https://github.com/salesforce/tough-cookie) — Cookie jar library; 5.0 moves to TypeScript. · area: http-networking
- [@biomejs/biome](https://biomejs.dev/blog/biome-v1-9/) — Formatter and linter; 1.9 adds CSS and GraphQL. · area: build-tooling
- [farmhash](https://github.com/lovell/farmhash) — Fast non-cryptographic hashing; 4.0 released. · area: utilities
- [hot-shots](https://github.com/brightcove/hot-shots) — StatsD/DogStatsD/Telegraf client. · area: observability
- [mongodb](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.9.0) — MongoDB driver; 6.9 released. · area: databases-orms
- [express](https://github.com/expressjs/express/releases/tag/4.21.0) — Web framework; 4.21 released. · area: web-frameworks
- [date-fns](https://blog.date-fns.org/v40-with-time-zone-support/) — Date utilities; 4.0 adds time zones. · area: utilities
- [@middy/core](https://github.com/middyjs/middy) — Lambda middleware engine; 5.5 released. · area: devops-infra
- [serve-static](https://github.com/expressjs/serve-static) — Static file serving; 2.1 released. · area: http-networking
- [ssh2](https://github.com/mscdex/ssh2) — SSH2 client and server; 1.16 released. · area: http-networking
- [@mikro-orm/core](https://github.com/mikro-orm/mikro-orm) — TypeScript ORM; 6.3.10 released. · area: databases-orms
- [wretch](https://github.com/elbywan/wretch) — Fetch wrapper; 2.10 released. · area: http-networking
- [milliparsec](https://github.com/tinyhttp/milliparsec) — Body parser; 4.0 released. · area: http-networking

## Worth learning next

- Running subprocesses safely from Node: argument escaping, timeouts and stream handling with Execa or nano-spawn.
- Emitting service metrics to StatsD or Datadog with hot-shots.
- Moving from ESLint plus Prettier to Biome in a Node monorepo.

## Source

- Issue on the web: https://nodeweekly.com/issues/548
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/192009be7c51eb98)
