---
title: "Node Weekly #391: RIP Node 15, we hardly knew ye.."
source: "Node Weekly"
date: 2021-06-03
topic: nodejs
tags: [node-weekly, end-of-life, electron, v8, aws-lambda, testing]
link: "https://nodeweekly.com/issues/391"
gmail_thread: "179d2da1601de73b"
---

## Summary

Node 15 reaches end of life on June 1, Node turns 12, Electron 13 moves to Chromium 91 and Node 14.16, and V8 adds a new non-optimizing compiler called Sparkplug. Node 16.3.0 lets `npm install` handle workspaces, Martin Fowler compares test shapes, and articles cover a Lambda `EMFILE` bug, Lerna monorepos and cutting ts-node memory; tools include NocoDB, Execa 5.1 and ssh2 v1, plus a batch of catch-up items from the queue.

## Key takeaways

- Node 15 is end of life; stay on even-numbered LTS lines (14, 16) for production.
- V8's Sparkplug is a fast non-optimizing compiler between the interpreter and the optimizing tier, speeding up Node startup-heavy code.
- Electron 13 ships Chromium 91, Node 14.16 and V8 9.1.
- `EMFILE: too many files open` on Lambda came from leaking file descriptors across warm invocations; close or reuse handles.
- Martin Fowler notes the pyramid, honeycomb and trophy test shapes differ mostly in how people define unit and integration tests.
- ts-node memory use can be cut sharply by changing how it type-checks and compiles.

## Links

- [Electron 13.0 Released](https://www.electronjs.org/blog/electron-13-0) — Electron 13 moves to Chromium 91, Node 14.16 and V8 9.1 (summary from the issue)
- [Node v16.3.0 (Current) Released](https://nodejs.org/en/blog/release/v16.3.0/) — Minor release with fixes and tool updates, including npm workspaces support for `npm install` (summary from the issue)
- [Writing Custom REPLs in Node](https://nathan.vegas/blog/post/1/) — Nate Anderson shows how to build a REPL that runs in your own context instead of Node's default (summary from the issue)

### Quick bits

- [Node.js Release schedule](https://github.com/nodejs/Release) — The release working group's repo, marking Node 15 end of life on June 1, 2021 (summary from the issue)
- [Sparkplug: a non-optimizing JavaScript compiler](https://v8.dev/blog/sparkplug) — V8 introduces Sparkplug, a new non-optimizing compiler that should speed up Node (summary from the issue)
- [Node.js turns 12](https://twitter.com/nodejs/status/1397914989931864080) — Node marks 12 years with 669 releases and 2,988 contributors (summary from the issue)
- [Stack Overflow sold to Prosus for $1.8 billion](https://www.wsj.com/articles/software-developer-community-stack-overflow-sold-to-tech-giant-prosus-for-1-8-billion-11622648400) — Wall Street Journal report on the Stack Overflow acquisition (summary from the issue)

### Tutorials and stories

- [On the Diverse And Fantastical Shapes of Testing](https://martinfowler.com/articles/2021-test-shapes.html) — Martin Fowler compares the test pyramid, honeycomb and trophy models (summary from the issue)
- [Using Async, Await, and Promises in Express](https://www.youtube.com/watch?v=XFn0SJmGYs4) — A video workshop on handling async code in Express routes (summary from the issue)
- [How We Debugged And Fixed `EMFILE: too many files open` on AWS Lambda](https://bahr.dev/2021/06/03/lambda-emfile/) — Michael Bahr traces a file descriptor error in a Node Lambda and the simple fix (summary from the issue)
- [How to Create a Monorepo for Multiple Node Packages](https://www.aspecto.io/blog/lerna-hello-world-how-to-create-a-monorepo-for-multiple-node-packages/) — Tom Zach uses Lerna to manage and publish two packages from one repo (summary from the issue)
- [How to Build a Realtime Chat App in 10 Minutes](https://www.youtube.com/watch?v=pppwJ9gIrZ0) — A video building a simple chat app backed by Pusher (summary from the issue)
- [How to Reduce RAM Consumption When Using `ts-node`](https://www.aspecto.io/blog/how-to-reduce-ram-consumption-by-x6-when-using-ts-node/) — Amir Blum explains how to cut ts-node memory use (summary from the issue)

### Code and tools

- [NocoDB: An Open Source Airtable-a-Like](https://github.com/nocodb/nocodb) — An open source spreadsheet-database hybrid similar to Airtable (summary from the issue)
- [awesome-nodejs-security: A Curated List of Node.js Security Resources](https://github.com/lirantal/awesome-nodejs-security) — Curated Node security libraries and write-ups of past incidents (summary from the issue)
- [Execa 5.1: A Better `child_process`](https://github.com/sindresorhus/execa) — Promise-based process runner with better Windows support and a bigger buffer; 5.1 adds `escapedCommand` (summary from the issue)
- [Forever 4.0: Ensure a Script Runs Continuously](https://github.com/foreversd/forever) — Keeps a Node script running and restarts it when it exits (summary from the issue)
- [ssh2 v1: Pure JavaScript SSH2 Client and Server Modules for Node](https://github.com/mscdex/ssh2) — Brian White's v1 of the pure JS SSH2 client and server (summary from the issue)

### Other updated packages

- [Prisma 2.24.0](https://www.npmjs.com/package/prisma) — New release of the Prisma ORM (summary from the issue)
- [node-soap 0.39.0](https://github.com/vpulim/node-soap) — New release of the SOAP client and server library (summary from the issue)

### From the queue

- [How To Install or Update Node by Using nvm (Node Version Manager)](https://mxkvl.com/blog/article/how-to-install-or-update-node-by-using-nvm) — Installing and updating Node with nvm (summary from the issue)
- [A Chat with Will Farrell & Luciano Mammino - Creators of AWS Lambda Middleware Engine 'Middy'](https://superhighway.dev/middy-node-interview) — Interview with the creators of the Middy middleware engine for Lambda (summary from the issue)
- [I Analyzed All NPM Dependency Licenses in One Go, Here's How](https://blog.bitsrc.io/how-i-analyzed-all-npm-dependency-licenses-in-one-go-18de0f7244bc) — A method for checking the licenses of all npm dependencies at once (summary from the issue)
- [How CLIs in Node.js Actually Work](https://eytanmanor.medium.com/how-clis-in-node-js-actually-work-c26f913a335e) — Explains the mechanics behind Node command-line tools (summary from the issue)
- [Five Things I Learnt About Node Fundamentals From The Node.js Design Patterns Book](https://dev.to/swyx/5-tils-about-node-js-fundamentals-from-the-node-js-design-patterns-book-4dh2) — Shawn Wang's takeaways from the Node.js Design Patterns book (summary from the issue)
- [How to Run Node Scripts in the Cloud With AWS Fargate](https://spin.atomicobject.com/2021/05/06/running-nodejs-scripts-aws-fargate/) — Running Node scripts as Fargate tasks on AWS (summary from the issue)
- [Using ES6 Import Syntax in Node](https://amanhimself.dev/blog/how-to-use-es6-import-syntax-in-node/) — How to use `import` syntax in Node (summary from the issue)

## Packages and tools

- [electron](https://www.electronjs.org/blog/electron-13-0) — Desktop framework; 13.0 with Chromium 91 and Node 14.16. · area: frontend-ui
- [Node.js](https://nodejs.org/) — Runtime; 16.3.0 adds workspaces to npm install, Node 15 end of life. · area: runtime
- [V8](https://v8.dev/blog/sparkplug) — Engine; adds the Sparkplug non-optimizing compiler. · area: runtime
- [express](https://www.npmjs.com/package/express) — Web framework; async handling workshop. · area: web-frameworks
- [lerna](https://www.npmjs.com/package/lerna) — Monorepo management tool. · area: build-tooling
- [pusher](https://www.npmjs.com/package/pusher) — Hosted realtime messaging used in the chat app. · area: messaging-queues
- [ts-node](https://www.npmjs.com/package/ts-node) — TypeScript execution for Node; memory reduction tips. · area: build-tooling
- [nocodb](https://github.com/nocodb/nocodb) — Open source Airtable alternative. · area: databases-orms
- [awesome-nodejs-security](https://github.com/lirantal/awesome-nodejs-security) — Curated Node security resources. · area: security
- [execa](https://github.com/sindresorhus/execa) — Better child_process; 5.1 adds escapedCommand. · area: cli-terminal
- [forever](https://github.com/foreversd/forever) — Keep scripts running; 4.0. · area: devops-infra
- [ssh2](https://github.com/mscdex/ssh2) — Pure JS SSH2 client and server; v1. · area: http-networking
- [prisma](https://www.npmjs.com/package/prisma) — ORM; 2.24.0. · area: databases-orms
- [soap](https://github.com/vpulim/node-soap) — SOAP client and server; 0.39.0. · area: http-networking
- [nvm](https://mxkvl.com/blog/article/how-to-install-or-update-node-by-using-nvm) — Node version manager. · area: devops-infra
- [middy](https://superhighway.dev/middy-node-interview) — AWS Lambda middleware engine. · area: devops-infra

## Worth learning next

- File descriptor and connection reuse across warm Lambda invocations.
- Testing strategy for a Node backend: where to draw the line between unit and integration tests.
- Monorepo tooling for Node services: npm workspaces, Lerna and pnpm.

## Source

- Issue on the web: https://nodeweekly.com/issues/391
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/179d2da1601de73b)
