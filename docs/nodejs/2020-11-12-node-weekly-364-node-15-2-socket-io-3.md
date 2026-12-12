---
title: "Node Weekly #364: Node 15.2 and Socket.io 3.0 released"
source: "Node Weekly"
date: 2020-11-12
topic: nodejs
tags: [node-weekly, websockets, nodejs-releases, serverless, npm]
link: "https://nodeweekly.com/issues/364"
gmail_thread: "175bd9f4ac8650a7"
---

## Summary

Socket.io 3.0 is released, with notes on when it still makes sense and what to use instead, and Node 15.2.0 lets an AbortSignal cancel `fs.readFile` and `fs.writeFile`. The issue covers secure npm publishing with GitHub Actions, shrinking Lambda bundles by pruning node_modules, alternative npm clients and serverless scraping with OpenFaaS. Tools include nvm 0.37.0, Bent, Sir, n8n and ws 7.4.

## Key takeaways

- Socket.io 3.0 is a major release; for simple needs plain WebSockets (ws) may be enough.
- Node 15.2.0 accepts an AbortSignal to stop in-progress `fs.readFile` and `fs.writeFile`.
- npm 7.0.9 runs `node server.js` as the default `start` script when a server.js exists.
- Removing junk from node_modules can cut Lambda artifacts about 3x and reduce cold starts.
- nvm 0.37.0 fixes slow `nvm use` and slow shell startup.
- n8n is an open source, self-hostable workflow automation tool in the Zapier mould.

## Links

- [Socket.io 3.0 Released](https://socket.io/blog/socket-io-3-release/) — Release post for Socket.io 3, why it's still useful and alternatives for those who don't need it. (summary from the issue)
- [Node v15.2.0 (Current) Released](https://nodejs.org/en/blog/release/v15.2.0/) — Small release adding abort signal support to fs read and write. (summary from the issue)
- [Using GitHub Actions to Securely Publish npm Packages](https://snyk.io/blog/github-actions-to-securely-publish-npm-packages/) — Liran Tal's workflow for publishing to npm from Actions while keeping a PR-based process. (summary from the issue)
- [npm v7.0.9 Released](https://blog.npmjs.org/post/634067895980294144/release-v709) — Patch with dependency fixes and a default start script for server.js. (summary from the issue)

### Tutorials

- [3x Smaller AWS Lambda Artifacts by Removing Junk From node_modules](https://itnext.io/3x-smaller-lambda-artifacts-by-removing-junk-from-node-modules-2b50780ca1f5) — Trimming node_modules to shrink Lambda bundles and cold starts. (summary from the issue)
- [npm Clients Aiming to Be Better Than The Original](https://blog.bitsrc.io/npm-clients-that-are-better-than-the-original-cd54ed0f5fe7) — Review of three npm alternatives. (summary from the issue)
- [An Introduction to Using Firebase Functions with Node](https://www.youtube.com/watch?v=dc_mCv2pmSA) — Video intro to Cloud Functions for Firebase. (summary from the issue)
- [Web Scraping That 'Just Works' with OpenFaaS with Puppeteer](https://www.openfaas.com/blog/puppeteer-scraping/) — Running headless Chrome via Puppeteer inside OpenFaaS functions. (summary from the issue)
- [My VS Code Setup: Must Have Configurations and Shortcuts](https://www.youtube.com/watch?v=qEdvWFWpOyQ) — James Q Quick's essential VS Code settings and shortcuts. (summary from the issue)
- [Using PGP Encryption with Node](https://www.loginradius.com/engineering/blog/using-pgp-encryption-with-nodejs/) — How to encrypt and decrypt with PGP in Node. (summary from the issue)
- [How to Make curl Request a Site from a Different IP Than in DNS](https://dev.to/peterc/how-to-make-curl-request-a-site-from-a-different-ip-than-in-dns-4n45) — Pointing curl at a chosen IP regardless of DNS. (summary from the issue)

### Code and Tools

- [nvm 0.37.0](https://github.com/nvm-sh/nvm) — Node version manager release with a performance fix for `nvm use` and shell startup. (summary from the issue)
- [Bent](https://github.com/mikeal/bent) — Functional HTTP client with async/await support. (summary from the issue)
- [Sir](https://github.com/c9fe/sirdb) — Local filesystem JSON database that stays git-diffable. (summary from the issue)
- [n8n.io](https://n8n.io/) — Open source visual workflow automation connecting services and APIs. (summary from the issue)
- [Repo Roster](https://github.com/nastyox/Repo-Roster) — SVG snippet showing your repo's stargazers in a README. (summary from the issue)
- [ws 7.4](https://github.com/websockets/ws) — Fast, well-tested WebSocket client and server for Node. (summary from the issue)

## Packages and tools

- [socket.io](https://socket.io/blog/socket-io-3-release/) — Realtime bidirectional framework; 3.0 released. · area: http-networking
- [Node.js](https://nodejs.org/) — Runtime; 15.2.0 adds AbortSignal for fs reads and writes. · area: runtime
- [npm](https://www.npmjs.com/package/npm) — Package manager; 7.0.9 released. · area: build-tooling
- [firebase-functions](https://www.npmjs.com/package/firebase-functions) — SDK for Cloud Functions for Firebase. · area: devops-infra
- [OpenFaaS](https://www.openfaas.com/blog/puppeteer-scraping/) — Serverless functions platform running Puppeteer. · area: devops-infra
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome automation. · area: testing
- [openpgp](https://www.npmjs.com/package/openpgp) — OpenPGP implementation for JavaScript. · area: security
- [nvm](https://github.com/nvm-sh/nvm) — Node version manager; 0.37.0 released. · area: devops-infra
- [bent](https://github.com/mikeal/bent) — Functional HTTP client. · area: http-networking
- [sirdb](https://github.com/c9fe/sirdb) — git-diffable JSON database. · area: databases-orms
- [n8n](https://n8n.io/) — Workflow automation. · area: utilities
- [Repo Roster](https://github.com/nastyox/Repo-Roster) — README stargazer roster. · area: utilities
- [ws](https://github.com/websockets/ws) — WebSocket client and server; 7.4 released. · area: http-networking

## Worth learning next

- Publishing npm packages from CI with scoped automation tokens and provenance.
- Reducing serverless bundle size with bundlers versus pruning node_modules.

## Source

- Issue on the web: https://nodeweekly.com/issues/364
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/175bd9f4ac8650a7)
