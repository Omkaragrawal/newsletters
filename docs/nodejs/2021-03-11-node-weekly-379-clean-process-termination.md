---
title: "Node Weekly #379: Keeping things clean when terminating processes"
source: "Node Weekly"
date: 2021-03-11
topic: nodejs
tags: [node-weekly, graceful-shutdown, electron, redis, kubernetes]
link: "https://nodeweekly.com/issues/379"
gmail_thread: "1782239217020279"
---

## Summary

Thomas Hunter II walks through the ways a Node.js process can die and how to shut down cleanly, Electron 12 moves to Node 14 and Chromium 89, and Azure Functions makes its Node 14 runtime generally available. The issue also covers ethical scraping with Puppeteer, Redis caching patterns, deploying to EKS, debugging memory leaks on Heroku, and releases such as Socket.IO 4.0, Math.js 9.3 and Spectron 14.

## Key takeaways

- A Node process can exit through signals, uncaught exceptions, unhandled rejections or an empty event loop; handle SIGTERM/SIGINT to close servers and connections before exiting.
- Electron 12 ships Node 14 and Chromium 89, and Spectron 14 adds support for it.
- Node 14 is generally available on Azure Functions.
- Socket.IO 4.0 has breaking API changes; follow its migration guide before upgrading.
- fast-json-stringify uses a JSON Schema to serialize objects, claiming about twice the speed of `JSON.stringify`.
- Mongo Seeding loads JSON, JavaScript or TypeScript seed data into MongoDB for tests and initial setup.

## Links

- [The Death of a Node.js Process](https://thomashunter.name/posts/2021-03-08-the-death-of-a-nodejs-process) — Thomas Hunter II explains how Node processes terminate and how to keep shutdown clean (summary from the issue)
- [Electron 12.0.0 Released](https://www.electronjs.org/blog/electron-12-0) — Electron's release post for v12, which moves to Node 14 and Chromium 89 (summary from the issue)
- [Svelte NodeGUI: Build Cross Platform Apps with Node and Svelte](https://svelte.nodegui.org/) — Site for a Svelte flavour of NodeGUI for native cross-platform desktop apps (summary from the issue)
- [A Guide to (Ethical) Scraping of Sites with Node and Puppeteer](https://www.smashingmagazine.com/2021/03/ethical-scraping-dynamic-websites-nodejs-puppeteer/) — Scraping dynamic sites responsibly with a headless browser such as Puppeteer or Playwright (summary from the issue)
- [You Can Now Run Node.js 14 on Azure Functions](https://techcommunity.microsoft.com/t5/apps-on-azure/run-node-js-14-in-azure-functions/ba-p/2195063) — Microsoft announces general availability of the Node 14 runtime on Azure Functions (summary from the issue)

### Tutorials and stories

- [Building a Fast Serverless API on AWS with Fastify & AWS Amplify](https://www.youtube.com/watch?v=tuOw0wumcOs) — A short video building a serverless Node API with Fastify and AWS Amplify (summary from the issue)
- [Shipping Node at Netlify: Tools, Processes, and Automation](https://www.netlify.com/blog/2021/03/03/shipping-node.js-at-netlify/) — A brief look at the internal tooling Netlify uses to manage its Node projects (summary from the issue)
- [Powerful Caching with Redis for Node Apps](https://blog.appsignal.com/2021/03/10/powerful-caching-with-redis-for-nodejs-applications.html) — Explores Redis caching patterns with benchmarks run from Node (summary from the issue)
- [Deploying a Node App to Amazon Elastic Kubernetes Service (EKS)](https://techblog.geekyants.com/amazon-eks-deploying-a-nodejs-app-using-docker-and-k8s-on-aws) — A walkthrough deploying a containerized Node app to EKS with Kubernetes (summary from the issue)
- [Debugging Memory Leaks in Node Apps on Heroku](https://blog.sqreen.com/memory-leaks-nodejs-heroku/) — How to track down memory leaks in Node apps running on Heroku (summary from the issue)

### Code and tools

- [Socket.IO 4.0.0 Released](https://socket.io/blog/socket-io-4-release/) — Socket.IO 4.0 release post with breaking API changes and a migration guide (summary from the issue)
- [fast-json-stringify: 2x Faster than `JSON.stringify()`?](https://github.com/fastify/fast-json-stringify) — Fastify's schema-driven serializer that claims roughly double the speed of `JSON.stringify` (summary from the issue)
- [run-applescript: Run AppleScript and Get The Result](https://www.npmjs.com/package/run-applescript) — Runs AppleScript from Node and returns the result (summary from the issue)
- [Math.js 9.3: An Extensive Math Library for Node and Browser](http://mathjs.org/) — Math library for complex numbers, fractions, units, matrices and symbolic computation (summary from the issue)
- [OrbitDB: Peer to Peer Databases for the Decentralized Web](https://orbitdb.org/) — A serverless peer-to-peer database built on IPFS that syncs between peers (summary from the issue)
- [OrbitDB guide](https://github.com/orbitdb/orbit-db/blob/master/GUIDE.md) — Introductory guide to setting up and using OrbitDB (summary from the issue)
- [Mongo Seeding: A Tool to Populate MongoDB Databases](https://github.com/pkosiec/mongo-seeding) — Define seed data in JSON, JavaScript or TypeScript and load it into MongoDB (summary from the issue)
- [Spectron 14: An Electron Testing Framework](https://www.electronjs.org/spectron) — Electron's official test framework on ChromeDriver and WebdriverIO; v14 supports Electron 12 (summary from the issue)

## Packages and tools

- [electron](https://www.electronjs.org/blog/electron-12-0) — Desktop app framework; 12.0 moves to Node 14 and Chromium 89. · area: frontend-ui
- [Svelte NodeGUI](https://svelte.nodegui.org/) — Native cross-platform apps with Node and Svelte. · area: frontend-ui
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome automation used for scraping. · area: testing
- [Azure Functions](https://techcommunity.microsoft.com/t5/apps-on-azure/run-node-js-14-in-azure-functions/ba-p/2195063) — Serverless platform; Node 14 runtime GA. · area: devops-infra
- [fastify](https://www.npmjs.com/package/fastify) — Web framework used for a serverless API on Amplify. · area: web-frameworks
- [socket.io](https://socket.io/blog/socket-io-4-release/) — Real-time library; 4.0 with breaking changes. · area: http-networking
- [fast-json-stringify](https://github.com/fastify/fast-json-stringify) — Schema-based fast JSON serializer. · area: utilities
- [run-applescript](https://www.npmjs.com/package/run-applescript) — Run AppleScript from Node. · area: utilities
- [mathjs](http://mathjs.org/) — Extensive math library; 9.3 released. · area: utilities
- [OrbitDB](https://orbitdb.org/) — Peer-to-peer database on IPFS. · area: databases-orms
- [mongo-seeding](https://github.com/pkosiec/mongo-seeding) — Seed MongoDB databases. · area: databases-orms
- [spectron](https://www.electronjs.org/spectron) — Electron testing framework; 14 supports Electron 12. · area: testing

## Worth learning next

- Graceful shutdown for a Node service on Kubernetes: SIGTERM handling, readiness probes and connection draining.
- Cache-aside and write-through patterns with Redis, and cache invalidation trade-offs.
- Heap snapshots and allocation profiling to find memory leaks in production Node.

## Source

- Issue on the web: https://nodeweekly.com/issues/379
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1782239217020279)
