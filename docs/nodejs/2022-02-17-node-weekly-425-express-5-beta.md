---
title: "Node Weekly #425: Express 5 now in beta"
source: "Node Weekly"
date: 2022-02-17
topic: nodejs
tags: [node-weekly, express, fetch-api, supply-chain-security, npm-registries]
link: "https://nodeweekly.com/issues/425"
gmail_thread: "17f07fc2b24a5fb2"
---

## Summary

Express 5.0 reached beta after years of waiting, and Node 17.5.0 added experimental native fetch() behind a flag. The OpenJS Foundation took over the Node.js trademarks from Joyent, while supply-chain stories cover npm maintainers with expired email domains and a research paper on weak links in the npm ecosystem.

## Key takeaways

- Express 5.0 is in beta; the 5.x API docs and History file list the breaking changes to test against.
- Node 17.5.0 adds experimental fetch() behind the --experimental-fetch flag.
- Node.js trademarks moved from Joyent to the OpenJS Foundation.
- Thousands of npm maintainer accounts use email addresses on expired domains, which an attacker could re-register to take over accounts.
- TypeScript 4.6 RC adds control-flow analysis for destructured discriminated unions and an ES2022 target; GitHub now renders Mermaid diagrams in Markdown.
- Verdaccio 5.6 is a lightweight private npm proxy registry, useful for caching and private packages; Execa 6.1 adds AbortController support.

## Links

- [Express.js 5.0 Now in Beta](https://github.com/expressjs/express/blob/5.0/History.md) — Express's 5.0 history file marking the beta and listing what changed. (summary from the issue)
- [Express 5.x API docs](https://expressjs.com/en/5x/api.html) — Reference documentation for the Express 5 API. (summary from the issue)
- [Node v17.5.0 (Current) Released](https://nodejs.org/en/blog/release/v17.5.0/) — Release adding experimental native fetch() support behind a flag. (summary from the issue)
- [Node.js Trademarks Transferred to the OpenJS Foundation](https://openjsf.org/blog/2022/02/14/node-js-trademarks-transferred-to-openjs-foundation/) — Joyent hands legal responsibility for the Node.js trademark to the OpenJS Foundation. (summary from the issue)

### In brief

- [Thousands of npm accounts use email addresses with expired domains](https://therecord.media/thousands-of-npm-accounts-use-email-addresses-with-expired-domains/) — Report on maintainer emails whose domains have lapsed, leaving accounts open to takeover. (summary from the issue)
- [What are Weak Links in the npm Supply Chain?](https://arxiv.org/pdf/2112.10165.pdf) — Paper from Microsoft and NC State researchers analysing weak points in npm's supply chain. (summary from the issue)
- [Announcing TypeScript 4.6 RC](https://devblogs.microsoft.com/typescript/announcing-typescript-4-6-rc/) — Release candidate adding control-flow analysis for destructured discriminated unions and an ES2022 target. (summary from the issue)
- [Include diagrams in your Markdown files with Mermaid](https://github.blog/2022-02-14-include-diagrams-markdown-files-mermaid/) — GitHub now renders Mermaid diagrams in Markdown. (summary from the issue)
- [Remix v1.2.0](https://github.com/remix-run/remix/releases/tag/v1.2.0) — Release notes for Remix 1.2. (summary from the issue)

### Articles

- [The Basics of package.json](https://nodesource.com/blog/the-basics-of-package-json) — Refresher on the many fields a package.json can hold. (summary from the issue)
- [Why Private npm Registries Matter and How Verdaccio Makes It Easy](https://fusebit.io/blog/private-npm-verdaccio/) — Makes the case for private registries and shows how Verdaccio provides one. (summary from the issue)

### Code & Tools

- [Leoric](https://leoric.js.org/) — Active Record-inspired ORM for MySQL, Postgres and SQLite. (summary from the issue)
- [Leoric on GitHub](https://github.com/cyjake/leoric) — Source repository for Leoric. (summary from the issue)
- [puppeteer-to-playwright](https://github.com/checkly/puppeteer-to-playwright) — Script that helps convert Puppeteer code to Playwright. (summary from the issue)
- [Metascraper](https://metascraper.js.org/) — Library that extracts metadata such as author, title and image from web pages. (summary from the issue)
- [Execa 6.1](https://github.com/sindresorhus/execa) — Better child_process wrapper; this update adds AbortController support. (summary from the issue)
- [Marked 4](https://github.com/markedjs/marked) — Fast Markdown parser and compiler for browser and server. (summary from the issue)
- [Marked demo](https://marked.js.org/demo/) — Online demo for trying Marked's output. (summary from the issue)
- [fkill-cli 7.1.0](https://github.com/sindresorhus/fkill-cli) — Cross-platform command for killing processes. (summary from the issue)
- [Verdaccio 5.6](https://github.com/verdaccio/verdaccio) — Lightweight private npm proxy registry. (summary from the issue)

## Packages and tools

- [express](https://github.com/expressjs/express) — Web framework; 5.0 enters beta. · area: web-frameworks
- [Node.js](https://nodejs.org/) — Runtime; 17.5.0 adds experimental fetch(). · area: runtime
- [typescript](https://www.npmjs.com/package/typescript) — Typed JavaScript; 4.6 RC released. · area: build-tooling
- [mermaid](https://www.npmjs.com/package/mermaid) — Text-to-diagram library now rendered by GitHub. · area: utilities
- [remix](https://github.com/remix-run/remix) — Full-stack React framework; 1.2 released. · area: web-frameworks
- [leoric](https://github.com/cyjake/leoric) — Active Record-style ORM for MySQL, Postgres and SQLite. · area: databases-orms
- [puppeteer-to-playwright](https://github.com/checkly/puppeteer-to-playwright) — Migration script from Puppeteer to Playwright. · area: testing
- [playwright](https://www.npmjs.com/package/playwright) — Browser automation and testing library, the migration target. · area: testing
- [metascraper](https://metascraper.js.org/) — Web page metadata scraper. · area: utilities
- [execa](https://github.com/sindresorhus/execa) — Process execution library; 6.1 adds AbortController support. · area: utilities
- [marked](https://github.com/markedjs/marked) — Markdown parser and compiler; v4. · area: utilities
- [fkill-cli](https://github.com/sindresorhus/fkill-cli) — Cross-platform process killer CLI; 7.1.0. · area: cli-terminal
- [verdaccio](https://github.com/verdaccio/verdaccio) — Private npm proxy registry; 5.6 released. · area: devops-infra

## Worth learning next

- What breaks when moving an app from Express 4 to Express 5 (async error handling, path matching).
- Running a private registry with Verdaccio as an npm cache for CI.
- Securing npm maintainer accounts: 2FA and keeping account email domains alive.

## Source

- Issue on the web: https://nodeweekly.com/issues/425
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17f07fc2b24a5fb2)
