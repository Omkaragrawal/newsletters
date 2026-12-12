---
title: "Node Weekly #537: Should Node make ES modules easier to use?"
source: "Node Weekly"
date: 2024-06-25
topic: nodejs
tags: [node-weekly, es-modules, nodejs-releases, set-methods, rate-limiting, state-of-js]
link: "https://nodeweekly.com/issues/537"
gmail_thread: "1905039da173a02e"
---

## Summary

Matteo Collina argues Node is here to stay, citing about 130 million monthly downloads and steady runtime additions, while Boris Cherny says npm and Node should do more to make ES modules easy. Node-RED 4.0 and Node 20.15.0 LTS shipped, State of JS 2023 shows Express, Nest and Fastify leading backend frameworks, and MDN explains the new Set methods. Other pieces cover nvm with Oh My Zsh, the Serverless Framework, promises, Express rate limiting, and Slack's detection of compromised cookies.

## Key takeaways

- Node still dominates server-side JavaScript, with roughly 130 million monthly downloads per Matteo Collina.
- Node 20.15.0 LTS backports test plans for the test runner, `--inspect-wait` and `zlib.crc32()`.
- Node-RED 4.0 requires Node 18+ and improves multi-user support and deploy speed.
- New Set methods (intersection, union, difference and more) work in Node 22+, Chrome/Edge 122+, Firefox 127+ and Safari 17+.
- State of JS 2023: Express, Nest and Fastify are the most used backend frameworks, and Node leads runtimes.
- Combining rate limiting with a "slow down" middleware helps protect Express APIs from abuse.
- ESM pain points remain real for library authors and newcomers.

## Links

- [Node.js is Here to Stay](https://blog.platformatic.dev/nodejs-is-here-to-stay) — Matteo Collina on Node's position against Deno and Bun. (summary from the issue)
- [Node-RED 4.0 Released](https://nodered.org/blog/2024/06/20/version-4-0-released) — Requires Node 18+, with better multi-user support and faster deploys. (summary from the issue)
- [Node v20.15.0 (LTS) Released](https://nodejs.org/en/blog/release/v20.15.0) — Backports test plans, `--inspect-wait` and `zlib.crc32()`. (summary from the issue)
- [NPM and Node should do more to make ES modules easy to use](https://borischerny.com/javascript,/typescript/2024/06/19/ES-Modules-Are-A-Mess.html) — Boris Cherny lists ESM pain points and suggests fixes. (summary from the issue)
- [Hacker News discussion](https://news.ycombinator.com/item?id=40737508) — Discussion of Cherny's post. (summary from the issue)

### In brief

- [State of JS 2023](https://2023.stateofjs.com/en-US) — Results of the annual JavaScript survey. (summary from the issue)
- [State of JS 2023: backend frameworks](https://2023.stateofjs.com/en-US/other-tools/#backend_frameworks) — Express, Nest and Fastify lead. (summary from the issue)
- [State of JS 2023: runtimes](https://2023.stateofjs.com/en-US/other-tools/#runtimes) — Node leads the runtimes category. (summary from the issue)
- [Daniel Lemire on Bun vs Node speed](https://x.com/lemire/status/1803598132334436415) — Bun ran much faster than Node using the same library, which he attributes to V8 complexities. (summary from the issue)
- [A Look at JavaScript's New Set Methods](https://developer.mozilla.org/en-US/blog/javascript-set-methods/) — MDN on intersection, union, difference and related methods and where they run. (summary from the issue)

### Articles

- [Use NVM with Oh My Zsh](https://catalins.tech/node-version-manager-oh-my-zsh/) — Using nvm from an Oh My Zsh setup. (summary from the issue)
- [nvm](https://github.com/nvm-sh/nvm) — Node Version Manager. (summary from the issue)
- [Oh My Zsh](https://ohmyz.sh/) — The Zsh configuration framework. (summary from the issue)
- [How to Setup Serverless Framework with AWS and Node.js](https://implementing.substack.com/p/how-to-setup-serverless-framework) — Basic setup for deploying Lambda functions with the Serverless Framework. (summary from the issue)
- [Serverless Framework](https://www.serverless.com/framework) — The deployment framework used. (summary from the issue)
- [Promises from the Ground Up](https://www.joshwcomeau.com/javascript/promises/) — Josh W Comeau's guide to how promises work. (summary from the issue)
- [Securing APIs: Express rate limit and slow down](https://developer.mozilla.org/en-US/blog/securing-apis-express-rate-limit-and-slow-down/) — Protecting Express APIs with rate limiting and slow-down middleware. (summary from the issue)
- [Catching Compromised Cookies at Slack's Scale](https://slack.engineering/catching-compromised-cookies/) — How Slack detects stolen session cookies. (summary from the issue)

### Code and tools

- [Rushlight](https://github.com/ekzhang/rushlight) — Self-hosted real-time collaborative CodeMirror editor needing only Redis and Postgres. (summary from the issue)
- [NodeSwift](https://github.com/kabiroberai/node-swift) — Bridge letting Node and Swift code call each other. (summary from the issue)
- [custom-cache-decorator](https://github.com/alexcambose/custom-cache-decorator) — TypeScript method cache decorator with pluggable caching. (summary from the issue)
- [Phoenix](https://github.com/kasper/phoenix) — macOS window and app manager scripted in JavaScript. (summary from the issue)
- [Example Phoenix config](https://github.com/azamuddin/phoenix/blob/master/.phoenix.js) — A sample Phoenix script. (summary from the issue)
- [Matteo Collina on Web API support](https://x.com/matteocollina/status/1804183498627973569) — Collina notes Node now implements WHATWG fetch and Streams after past criticism. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v20.15.0) — Runtime; 20.15.0 LTS backports test plans, --inspect-wait and zlib.crc32. · area: runtime
- [node-red](https://nodered.org/blog/2024/06/20/version-4-0-released) — Low-code flow-based programming tool; 4.0 requires Node 18+. · area: devops-infra
- [express](https://www.npmjs.com/package/express) — Most used backend framework in State of JS 2023. · area: web-frameworks
- [@nestjs/core](https://www.npmjs.com/package/@nestjs/core) — NestJS framework, second in State of JS backend rankings. · area: web-frameworks
- [fastify](https://www.npmjs.com/package/fastify) — Web framework ranked third in State of JS backend frameworks. · area: web-frameworks
- [nvm](https://github.com/nvm-sh/nvm) — Node version manager. · area: devops-infra
- [Oh My Zsh](https://ohmyz.sh/) — Zsh configuration framework. · area: cli-terminal
- [Serverless Framework](https://www.serverless.com/framework) — Deploys functions to AWS Lambda. · area: devops-infra
- [express-rate-limit](https://www.npmjs.com/package/express-rate-limit) — Rate limiting middleware for Express. · area: security
- [express-slow-down](https://www.npmjs.com/package/express-slow-down) — Slows repeated requests in Express. · area: security
- [rushlight](https://github.com/ekzhang/rushlight) — Collaborative editor backend on Redis and Postgres. · area: frontend-ui
- [node-swift](https://github.com/kabiroberai/node-swift) — Node and Swift interop. · area: runtime
- [custom-cache-decorator](https://github.com/alexcambose/custom-cache-decorator) — Method caching decorator. · area: utilities
- [Phoenix](https://github.com/kasper/phoenix) — JavaScript-scripted macOS window manager. · area: utilities

## Worth learning next

- The current state of ESM in Node: `require(esm)`, `exports` maps and type: module.
- Using the new Set methods to simplify data comparison code.
- Detecting stolen session cookies and binding sessions to clients.

## Source

- Issue on the web: https://nodeweekly.com/issues/537
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1905039da173a02e)
