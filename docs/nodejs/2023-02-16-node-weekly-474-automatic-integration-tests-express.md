---
title: "Node Weekly #474: Automatic integration tests for Express apps"
source: "Node Weekly"
date: 2023-02-16
topic: nodejs
tags: [node-weekly, testing, express, scalability, timeouts]
link: "https://nodeweekly.com/issues/474"
gmail_thread: "1865b6d8a80e4630"
---

## Summary

This issue leads with a DigitalOcean guide to scaling Node with the cluster module and Pythagora, an early tool that records Express traffic and turns it into integration tests. Node's February security releases slipped by two days, and other pieces cover RxDB as an embedded database, Git notes, timeouts in Node and local Cloudflare Worker development with Miniflare. Tools include binary-parser, Execa 7.0, Devalue and python-shell 5.0, plus Express Admin 2.0 and Fastify 4.13.

## Key takeaways

- The cluster module runs one worker per CPU core behind a shared port, which helps CPU-bound Node apps on multi-core machines.
- Pythagora generates integration tests for an Express app by recording real requests after adding one line of setup.
- Set explicit timeouts on outgoing requests, servers and promises; Node defaults can leave requests hanging.
- The WebContainers API, which runs Node in the browser, is now public.
- Execa 7.0 improves on `child_process` with bigger buffers, cleanup of child processes and output, and clearer errors.
- Devalue serializes what `JSON.stringify` can't: cycles, RegExps, Maps and Sets.

## Links

- [How To Scale Node Apps with Clustering](https://www.digitalocean.com/community/tutorials/how-to-scale-node-js-applications-with-clustering) — Stanley Ulili shows how to use the cluster module to run several app instances and when that pays off. (summary from the issue)
- [Pythagora: Generate Integration Tests by Recording App Activity](https://github.com/Pythagora-io/pythagora) — An early tool that captures Express app usage after a one-line change and generates integration tests from it. (summary from the issue)
- [Pythagora screencast](https://www.youtube.com/watch?v=Be9ed-JHuQg) — A video demo of Pythagora generating tests. (summary from the issue)
- [Those Node.js Security Releases are... Today](https://nodejs.org/en/blog/vulnerability/february-2023-security-releases/) — The February security releases were delayed by two days and were due to appear on this page. (summary from the issue)
- [Using RxDB as a Database in Node.js](https://rxdb.info/nodejs-database.html) — How to use the reactive RxDB as an embedded local database in a Node app. (summary from the issue)
- [Git Notes: Git's Coolest, Most Unloved Feature?](https://ikiwiki.tylercipriani.com/blog/2022/11/19/git-notes-gits-coolest-most-unloved-feature/) — Tyler Cipriani explains attaching notes to commits beyond the commit message. (summary from the issue)
- [A Complete Guide to Timeouts in Node.js](https://betterstack.com/community/guides/scaling-nodejs/nodejs-timeouts/) — Better Stack's guide to setting timeouts across Node code. (summary from the issue)
- [A Better Way to Set Up a Cloudflare Worker Project Locally with Miniflare](https://hrishikeshpathak.com/blog/cloudflare-worker-local-setup-miniflare-wrangler/) — Hrishikesh Pathak sets up local Cloudflare Worker development with Miniflare and Wrangler. (summary from the issue)

### In brief

- [WebContainers](https://webcontainers.io/) — StackBlitz's technology for running Node directly in the browser. (summary from the issue)
- [The WebContainer API is here](https://blog.stackblitz.com/posts/webcontainer-api-is-here/) — Announcement that the WebContainers API is now publicly available. (summary from the issue)
- [Heroku accounts deactivated without reason](https://twitter.com/dannypostmaa/status/1625098298465087488) — A report of paid Heroku accounts being shut off unexpectedly, a reminder to check your backups. (summary from the issue)
- [The future (and the past) of the web is server-side rendering](https://deno.com/blog/the-future-and-past-is-server-side-rendering) — The Deno team argues that server-side rendering is where the web is heading. (summary from the issue)

### Code and tools

- [binary-parser: Declarative Parser Builder for Binary Data](https://github.com/keichi/binary-parser) — Keichi Takahashi's library for describing binary structures with chained methods and parsing data with them. (summary from the issue)
- [Execa 7.0: A Better child_process](https://github.com/sindresorhus/execa) — Adds larger buffers, cleanup of processes and output, and clearer errors for running external commands. (summary from the issue)
- [Devalue: Like JSON.stringify, But...](https://github.com/Rich-Harris/devalue) — Rich Harris's serializer for values JSON can't represent, such as cycles, RegExps, Maps and Sets. (summary from the issue)
- [python-shell 5.0: Run Python Scripts From Node.js](https://www.npmjs.com/package/python-shell) — Simplifies running Python from Node and passing data and errors between them. (summary from the issue)
- [JPEG Autorotate](https://github.com/johansatge/jpeg-autorotate) — Rotates JPEGs according to the EXIF orientation that cameras store. (summary from the issue)

## Packages and tools

- [Pythagora](https://github.com/Pythagora-io/pythagora) — Records Express app activity to generate integration tests. · area: testing
- [RxDB](https://www.npmjs.com/package/rxdb) — Offline-first reactive database usable embedded in Node. · area: databases-orms
- [Miniflare](https://www.npmjs.com/package/miniflare) — Local simulator for Cloudflare Workers. · area: devops-infra
- [Wrangler](https://www.npmjs.com/package/wrangler) — Cloudflare Workers CLI. · area: devops-infra
- [WebContainers](https://webcontainers.io/) — Runs Node in the browser; API now public. · area: runtime
- [binary-parser](https://github.com/keichi/binary-parser) — Declarative builder for binary data parsers. · area: utilities
- [Execa](https://github.com/sindresorhus/execa) — Better `child_process` for running commands; 7.0 released. · area: cli-terminal
- [Devalue](https://github.com/Rich-Harris/devalue) — Serializes cycles, RegExps, Maps and Sets. · area: utilities
- [python-shell](https://www.npmjs.com/package/python-shell) — Runs Python scripts from Node with messaging and error handling; 5.0 released. · area: utilities
- [jpeg-autorotate](https://github.com/johansatge/jpeg-autorotate) — Rotates JPEGs based on EXIF orientation. · area: utilities
- [Express Admin](https://github.com/simov/express-admin) — Admin UI for MySQL, Postgres or SQLite data; 2.0 released. · area: web-frameworks
- [zip-it-and-ship-it](https://github.com/netlify/zip-it-and-ship-it) — Bundles Node functions for Lambda; 8.6 released. · area: devops-infra
- [oclif](https://github.com/oclif/oclif) — Node CLI framework; 3.6.5 released. · area: cli-terminal
- [graphql-constraint-directive](https://github.com/confuser/graphql-constraint-directive) — Validates GraphQL fields via directives; 5.0 released. · area: data-validation
- [mojo.js](https://github.com/mojolicious/mojo.js) — Real-time web framework for Node from the Mojolicious project; 1.20 released. · area: web-frameworks
- [Fastify](https://github.com/fastify/fastify) — Fast web framework; 4.13 released. · area: web-frameworks

## Worth learning next

- Cluster module versus multiple containers behind a load balancer for scaling Node on Kubernetes.
- A timeout strategy for Node services: server timeouts, `AbortSignal.timeout()` on fetch and DB query limits.

## Source

- Issue on the web: https://nodeweekly.com/issues/474
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1865b6d8a80e4630)
