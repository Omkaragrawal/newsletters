---
title: "Node Weekly #366: Automating things with Node"
source: "Node Weekly"
date: 2020-11-26
topic: nodejs
tags: [node-weekly, automation, nodejs-releases, cli-tools, testing]
link: "https://nodeweekly.com/issues/366"
gmail_thread: "17605fc19f8f162d"
---

## Summary

Node 15.3.0 adds AbortSignal support to `http.request` and cancellable DNS queries, and Azure Functions previews Node 14. The issue highlights create-node-cli for scaffolding CLI apps, Hazelcast's account of building a fast Node client and Node 12.20.0 LTS. Automation-themed tutorials cover YouTube uploads, webhooks with IFTTT and a terminal chat app on serverless Redis, and tools include uvu, Odiff, Node-RED, Archiver and ni.

## Key takeaways

- Node 15.3.0: `http.request` accepts an AbortSignal, `readline.getPrompt` returns the current prompt and resolver DNS queries can be cancelled.
- Azure Functions previews Node 14 (ESM support promised); at the time AWS Lambda offered only Node 10 and 12.
- Node 12.20.0 LTS brings the latest ES module fixes to the 12 line.
- A Content Security Policy header in Express reduces XSS risk; DigitalOcean walks through setting one up.
- uvu 0.5 adds native ES module support; ni picks npm, yarn or pnpm based on the lockfile.

## Links

- [Node v15.3.0 (Current) Released](https://nodejs.org/en/blog/release/v15.3.0/) — AbortSignal for http.request, readline.getPrompt and cancellable DNS queries. (summary from the issue)
- [Azure Functions Adds Preview-Level Support for Node.js 14](https://github.com/Azure/azure-functions-nodejs-worker/wiki/Azure-Functions-Node.js-14-preview) — Wiki page for the Node 14 preview on Azure Functions. (summary from the issue)
- [create-node-cli](https://github.com/ahmadawais/create-node-cli) — Generator for new Node CLI apps, inspired by Create React App. (summary from the issue)
- [Hazelcast's Journey to a High-Performance Node Library](https://hazelcast.com/blog/our-journey-to-a-high-performance-node-js-library/) — How Hazelcast made its Node client fast. (summary from the issue)
- [Node v12.20.0 (LTS) Released](https://nodejs.org/en/blog/release/v12.20.0/) — LTS release with the latest modules fixes. (summary from the issue)

### Tutorials and Stories

- [Automating My YouTube Uploads Using Node](https://www.youtube.com/watch?v=gncPwSEzq1s) — Video automating uploads with the YouTube API, starting from a design doc. (summary from the issue)
- [How To Secure Node Apps with a Content Security Policy](https://www.digitalocean.com/community/tutorials/how-to-secure-node-js-applications-with-a-content-security-policy) — Thorough tutorial on adding a CSP header to an Express app. (summary from the issue)
- [Learn How To Use Webhooks by Connecting Node, IFTTT and Twitter](https://hackernoon.com/learn-how-to-use-webhooks-by-connecting-nodejs-ifttt-and-twitter-k0w3121) — Wiring IFTTT, Twitter and Node together with webhooks. (summary from the issue)
- [Building a Terminal Chat App with Serverless Redis](https://medium.com/lambda-store/terminal-chat-application-using-serverless-redis-1feec78cbfa) — A terminal chat app with the Blessed UI library and Lambda Store's serverless Redis. (summary from the issue)
- [Why I Chose Electron.js for My Side Business](https://getloaf.io/blog/why-i-chose-electronjs/) — An SVG animation tool's creator on shipping fast with Electron despite criticism. (summary from the issue)

### Code and Tools

- [uvu](https://github.com/lukeed/uvu) — Fast, light test runner for Node and browsers; 0.5.0 adds native ESM. (summary from the issue)
- [Odiff](https://github.com/dmtrKovalenko/odiff) — Very fast pixel-by-pixel image diffing for PNG, JPG and BMP via CLI or Node. (summary from the issue)
- [Node-RED](https://nodered.org/) — Visual low-code environment for event-driven and IoT apps. (summary from the issue)
- [Node Archiver](https://www.archiverjs.com/) — Streaming archive generation with built-in tar and zip. (summary from the issue)
- [ni](https://github.com/antfu/ni) — Detects the package manager from the lockfile and runs the right command. (summary from the issue)

### A comic aside

- [CommitStrip: PythonScript](https://www.commitstrip.com/en/2019/02/25/pythonscript/) — The comic strip reprinted in the issue. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 15.3.0 and 12.20.0 LTS released. · area: runtime
- [Azure Functions Node worker](https://github.com/Azure/azure-functions-nodejs-worker) — Node runtime for Azure Functions; Node 14 preview. · area: devops-infra
- [create-node-cli](https://github.com/ahmadawais/create-node-cli) — Node CLI app generator. · area: cli-terminal
- [hazelcast-client](https://www.npmjs.com/package/hazelcast-client) — Hazelcast Node client. · area: databases-orms
- [googleapis](https://www.npmjs.com/package/googleapis) — Google APIs client, used for YouTube uploads. · area: utilities
- [blessed](https://www.npmjs.com/package/blessed) — Terminal UI library used for the chat app. · area: cli-terminal
- [electron](https://www.npmjs.com/package/electron) — Desktop app framework. · area: frontend-ui
- [uvu](https://github.com/lukeed/uvu) — Test runner; 0.5.0 adds native ESM. · area: testing
- [odiff](https://github.com/dmtrKovalenko/odiff) — Image diffing. · area: testing
- [node-red](https://nodered.org/) — Low-code flow programming. · area: utilities
- [archiver](https://www.archiverjs.com/) — Streaming archive generation. · area: utilities
- [ni](https://github.com/antfu/ni) — Package manager picker. · area: cli-terminal

## Worth learning next

- Cancelling outbound HTTP requests with AbortController and timeouts.
- Writing a strict Content Security Policy with helmet.

## Source

- Issue on the web: https://nodeweekly.com/issues/366
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17605fc19f8f162d)
