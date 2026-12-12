---
title: "Node Weekly #355: Node resiliency concepts, Node 14.10, and surviving a heatwave"
source: "Node Weekly"
date: 2020-09-10
topic: nodejs
tags: [node-weekly, http-client, resiliency, nodejs-releases, orm]
link: "https://nodeweekly.com/issues/355"
gmail_thread: "174791609d03e21e"
---

## Summary

Undici, an HTTP/1.1 client written from scratch under the Node.js org, promises much faster outbound HTTP than the core client. The issue also covers resiliency patterns with Docker, pm2 and supervisor, Node 14.10.0 and 14.10.1, and a heads-up that security releases for all lines are due on September 15. Tutorials range from a heatwave reminder bot on Cloud Functions to CSV handling, and tools include MikroORM 4, ngrok for VS Code and Neon.

## Key takeaways

- Undici is a faster replacement for the core HTTP client, aimed at cutting the cost of remote HTTP calls.
- Node 14.10.0 adds `crypto.randomInt` for unbiased random integers; 14.10.1 fixes a streams regression with async generators.
- Security releases were scheduled for all supported lines on or after September 15, with one critical issue affecting only 14.x.
- Self-healing services rely on process managers or container restarts to recover from crashes.
- npm 7 beta 10 was expected to be the last beta before release candidates.
- MikroORM 4 is a TypeScript ORM using Data Mapper, Unit of Work and Identity Map, supporting MongoDB, MySQL, MariaDB, Postgres and SQLite.

## Links

- [Undici: An HTTP/1.1 Client, Written From Scratch for Node](https://github.com/nodejs/undici) — Repo for the new HTTP/1.1 client in the Node.js org, pitched as much faster than the core API. (summary from the issue)
- [Node Resiliency Concepts: Recovery and Self-Healing](https://blog.appsignal.com/2020/09/09/nodejs-resiliency-concepts-recovery-and-self-healing.html) — Process and server management for resilience with Docker, pm2 and supervisor. (summary from the issue)
- [Node v14.10.0 (Current) Released](https://nodejs.org/en/blog/release/v14.10.0/) — Mostly docs, plus the new `crypto.randomInt`. (summary from the issue)
- [Node v14.10.1 Released](https://nodejs.org/en/blog/release/v14.10.1/) — Fixes a streams regression involving async generators. (summary from the issue)

### Node.js Project

- [September 2020 Security Releases Due Next Week](https://nodejs.org/en/blog/vulnerability/september-2020-security-releases/) — Advance notice of fixes for three security issues across all supported lines. (summary from the issue)

### Tutorials

- [Surviving a Heatwave Using Google Cloud Functions](https://freek.dev/1741-surviving-a-heatwave-using-google-cloud-functions) — Serverless reminders for when to open and close windows during a hot Belgian summer. (summary from the issue)
- [Reading and Writing CSV Files with node-csv](https://stackabuse.com/reading-and-writing-csv-files-in-nodejs-with-node-csv/) — Uses csv-parse to read and csv-stringify to write CSV data. (summary from the issue)
- [5 Best Practices for Building a Modern API with Express](https://simonplend.com/5-best-practices-for-building-a-modern-api-with-express/) — Simon Plenderleith's five practices for modern Express APIs. (summary from the issue)
- [Machine Learning for JavaScript Devs in 10 Minutes](https://javascript.plainenglish.io/ml-for-js-devs-in-10-minutes-46794782762e) — The bare basics of machine learning for JavaScript developers. (summary from the issue)
- [What's New in Mongoose 5.10: Global Subdocument Configuration](http://thecodebarbarian.com/whats-new-in-mongoose-5-10-global-subdocument-configs.html) — Valeri Karpov on the new global subdocument options. (summary from the issue)

### Tools, Resources and Libraries

- [npm v7.0.0 Beta 10 Released](https://blog.npmjs.org/post/628713415975829504/release-v700-beta10) — Expected to be the last npm 7 beta before release candidates. (summary from the issue)
- [ngrok for VSCode](https://marketplace.visualstudio.com/items?itemName=philnash.ngrok-for-vscode) — VS Code extension to control ngrok tunnels exposing local dev servers. (summary from the issue)
- [MikroORM 4: Filling the Gaps](https://medium.com/@b4nan/mikro-orm-4-filling-the-gaps-b1fa527624e2) — Release post for MikroORM 4, a TypeScript ORM supporting SQL databases and MongoDB. (summary from the issue)
- [FixCache](https://github.com/aavshr/fixCache) — GitHub App that predicts bug-prone files from commit history, based on an academic paper. (summary from the issue)
- [Admin Bro](https://github.com/SoftwareBrothers/admin-bro) — Generates an admin panel from your database models. (summary from the issue)
- [Neon](https://neon-bindings.com/) — Rust bindings for writing safe, fast native Node modules. (summary from the issue)

## Packages and tools

- [undici](https://github.com/nodejs/undici) — HTTP/1.1 client written from scratch for Node. · area: http-networking
- [pm2](https://www.npmjs.com/package/pm2) — Process manager for restarting crashed Node processes. · area: devops-infra
- [Node.js](https://nodejs.org/) — Runtime; 14.10.0 adds crypto.randomInt, 14.10.1 fixes a streams regression. · area: runtime
- [csv-parse](https://www.npmjs.com/package/csv-parse) — CSV parser from the node-csv project. · area: utilities
- [csv-stringify](https://www.npmjs.com/package/csv-stringify) — CSV writer from the node-csv project. · area: utilities
- [express](https://www.npmjs.com/package/express) — Web framework; best practices for modern APIs. · area: web-frameworks
- [mongoose](https://www.npmjs.com/package/mongoose) — MongoDB ODM; 5.10 adds global subdocument configuration. · area: databases-orms
- [npm](https://www.npmjs.com/package/npm) — Package manager; v7 beta 10. · area: build-tooling
- [ngrok for VSCode](https://marketplace.visualstudio.com/items?itemName=philnash.ngrok-for-vscode) — Editor control of ngrok tunnels. · area: devops-infra
- [mikro-orm](https://github.com/mikro-orm/mikro-orm) — TypeScript ORM; v4 released. · area: databases-orms
- [fixCache](https://github.com/aavshr/fixCache) — Bug-prone file tracking GitHub App. · area: devops-infra
- [admin-bro](https://github.com/SoftwareBrothers/admin-bro) — Auto-generated admin panel. · area: web-frameworks
- [neon](https://neon-bindings.com/) — Rust bindings for native modules. · area: build-tooling

## Worth learning next

- Connection pooling and keep-alive in undici versus the core http Agent.
- Unit of Work and Identity Map patterns in ORMs.

## Source

- Issue on the web: https://nodeweekly.com/issues/355
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/174791609d03e21e)
