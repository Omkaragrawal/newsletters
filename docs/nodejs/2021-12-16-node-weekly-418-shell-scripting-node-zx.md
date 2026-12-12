---
title: "Node Weekly #418: Shell scripting in Node with zx"
source: "Node Weekly"
date: 2021-12-16
topic: nodejs
tags: [node-weekly, zx, node-protocol-imports, npm-malware, version-managers]
link: "https://nodeweekly.com/issues/418"
gmail_thread: "17dc4502639d20fa"
---

## Summary

A tutorial on writing Node shell scripts with Google's zx leads this issue, along with Axel Rauschmayer's explanation of `node:` protocol imports for built-in modules. Deno joins TC39, Create React App 5.0 ships, JFrog finds 17 malicious npm packages stealing Discord tokens, and tool releases include Got 12.0, a code-signed NVM for Windows 1.1.9 and envsafe.

## Key takeaways

- zx makes shell-style scripting in JavaScript practical; the tutorial ends with a project-bootstrap tool.
- Prefix built-ins with `node:` (for example `node:fs`) so imports clearly refer to Node core and can't be shadowed by npm packages.
- 17 malicious npm packages tried to steal Discord tokens, another reminder to vet dependencies.
- Create React App 5.0 needs Node 14+ and adds Tailwind support and better fast refresh.
- Got 12.0 is pure ESM with read timeouts and better retry options.
- envsafe fails fast on missing or invalid environment variables; NVM for Windows 1.1.9 is now code signed.

## Links

### Top stories

- [How To Write Shell Scripts in Node with Google's zx](https://www.sitepoint.com/google-zx-write-node-shell-scripts/) — Simon Plenderleith's zx tutorial, ending with a tool that bootstraps config for new projects. (summary from the issue)
- [Node's New(ish) node: Protocol Imports](https://2ality.com/2021/12/node-protocol-imports.html) — Axel Rauschmayer explains the node: prefix for importing built-in modules. (summary from the issue)
- [Deno joins TC39](https://deno.com/blog/deno-joins-tc39) — Deno joins the JavaScript standards committee to bring a server-side view. (summary from the issue)
- [Create React App 5.0](https://github.com/facebook/create-react-app/releases/tag/v5.0.0) — Fast refresh improvements, Tailwind support and dependency updates; requires Node 14+. (summary from the issue)
- [Malicious npm Packages Are Now Stealing Discord Tokens](https://www.zdnet.com/article/malicious-npm-packages-stealing-discord-tokens-highlights-problem-of-malware-distribution-in-public-repositories/) — JFrog found 17 npm packages trying to steal Discord tokens. (summary from the issue)
- [What's New in npm 8?](https://nodesource.com/blog/whats-new-in-npm-8) — An overview of npm 8, which got little coverage at launch. (summary from the issue)
- [How To Use Postgres with Node on Ubuntu 20.04](https://www.digitalocean.com/community/tutorials/how-to-use-postgresql-with-node-js-on-ubuntu-20-04) — Step-by-step use of Postgres from Node with node-postgres. (summary from the issue)

### Code and tools

- [Got 12.0](https://github.com/sindresorhus/got/releases/tag/v12.0.0) — Release notes for the HTTP library's move to pure ESM, read timeouts and retry options. (summary from the issue)
- [express-validator](https://express-validator.github.io/docs/) — Express middleware that applies validator.js checks and sanitisers to request data. (summary from the issue)
- [express-validator GitHub repo](https://github.com/express-validator/express-validator) — Source for express-validator. (summary from the issue)
- [NVM for Windows 1.1.9](https://github.com/coreybutler/nvm-windows/releases/tag/1.1.9) — The Windows Node version manager's first code-signed release. (summary from the issue)
- [fnm](https://github.com/Schniz/fnm) — Fast Node version manager built in Rust. (summary from the issue)
- [undici 4.12](https://github.com/nodejs/undici) — Modern HTTP/1.1 client for Node. (summary from the issue)
- [envsafe](https://github.com/KATT/envsafe) — Catches missing or invalid environment variables before deploy. (summary from the issue)
- [Fastify 3.25.0](https://github.com/fastify/fastify) — The fast, low-overhead web framework's latest release. (summary from the issue)

## Packages and tools

- [zx](https://www.npmjs.com/package/zx) — Shell scripting in JavaScript. · area: cli-terminal
- [Deno](https://deno.com/blog/deno-joins-tc39) — JavaScript runtime, now a TC39 member. · area: runtime
- [create-react-app](https://github.com/facebook/create-react-app) — React app scaffolding; 5.0. · area: frontend-ui
- [npm](https://www.npmjs.com/package/npm) — Package manager; npm 8 overview. · area: build-tooling
- [pg](https://www.npmjs.com/package/pg) — node-postgres client. · area: databases-orms
- [got](https://github.com/sindresorhus/got) — HTTP client; 12.0 is ESM-only. · area: http-networking
- [express-validator](https://github.com/express-validator/express-validator) — Validation middleware for Express. · area: data-validation
- [nvm-windows](https://github.com/coreybutler/nvm-windows) — Windows Node version manager; 1.1.9. · area: devops-infra
- [fnm](https://github.com/Schniz/fnm) — Rust-based Node version manager. · area: devops-infra
- [undici](https://github.com/nodejs/undici) — HTTP/1.1 client; 4.12. · area: http-networking
- [envsafe](https://github.com/KATT/envsafe) — Environment variable validation. · area: data-validation
- [fastify](https://github.com/fastify/fastify) — Web framework; 3.25.0. · area: web-frameworks

## Worth learning next

- Migrating imports to the node: prefix and ESM-only dependencies like Got 12.
- Validating environment configuration at startup.

## Source

- Issue on the web: https://nodeweekly.com/issues/418
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17dc4502639d20fa)
