---
title: "Node Weekly #433: Wild wild property access"
source: "Node Weekly"
date: 2022-04-14
topic: nodejs
tags: [node-weekly, nodejs-core, cli-tools, npm, web-frameworks]
link: "https://nodeweekly.com/issues/433"
gmail_thread: "1802871eace8d9d0"
---

## Summary

The lead tool, Wild Wild Path, reads deeply nested object properties with string queries that support wildcards and regexes. Benjamin Coe asked for feedback on a minimal argument parser for Node core, Node 17.9.0 shipped as a maintenance release, and Oclif 3.0 gained native M1 Mac packaging. A report also claimed many top npm accounts still lacked 2FA.

## Key takeaways

- A proposed core argument-parsing API (the PR that became util.parseArgs) was open for community feedback.
- Node 17.9.0 is a maintenance release with fixes and small improvements.
- Oclif 3.0 can build Mac packages that run natively on Apple Silicon.
- A report says almost a third of the top npm accounts weren't protected by 2FA.
- TypeScript 4.7 entered beta.
- npm-registry-firewall proxies the registry and filters packages by name, version, org or age, which can block brand-new releases.

## Links

- [Wild Wild Path](https://github.com/ehmicky/wild-wild-path) — Library for reaching deeply nested object properties with string paths that accept wildcards and regular expressions. (summary from the issue)
- [A Command-Line Argument Parsing API for Node.js Core?](https://github.com/nodejs/node/pull/42675) — Pull request proposing a minimal argument parser in Node core, open for feedback. (summary from the issue)
- [Node v17.9.0 (Current) Released](https://nodejs.org/en/blog/release/v17.9.0/) — Maintenance-focused release with fixes and minor improvements. (summary from the issue)
- [Oclif 3.0](https://oclif.io/) — Heroku's CLI framework, now able to build native M1 Mac packages. (summary from the issue)
- [Oclif on GitHub](https://github.com/oclif/oclif) — Source repository for Oclif. (summary from the issue)

### Quick bytes

- [Almost a third of top npm accounts aren't protected with 2FA](https://thenewstack.io/almost-1-3-of-top-npm-accounts-arent-protected-with-2fa/) — Report claiming many top npm packages are tied to accounts without two-factor auth. (summary from the issue)
- [Announcing TypeScript 4.7 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-4-7-beta/) — The TypeScript 4.7 beta is available for testing. (summary from the issue)

### Articles

- [Comparing Plugin Systems Between Express, Fastify and NestJS](https://fusebit.io/blog/web-frameworks-plugins-architecture-overview/) — Reviews how the three frameworks handle extensibility and plugins. (summary from the issue)
- [How to Use a Proxy in Next.js](https://blog.logrocket.com/how-to-use-proxy-nextjs/) — Walkthrough of setting up a proxy relay inside a Next.js app. (summary from the issue)

### Code & Tools

- [npm-registry-firewall 1.7](https://github.com/antongolub/npm-registry-firewall) — Registry proxy that filters packages on the fly by name, version, organisation and age. (summary from the issue)
- [YouTube.js 1.4](https://github.com/LuanRT/YouTube.js) — Wrapper around the private API that YouTube's own clients use; results may vary. (summary from the issue)
- [article-parser](https://github.com/ndaidong/article-parser) — Extracts readable article content from a URL using Mozilla's Readability. (summary from the issue)
- [article-parser demo](https://demos.pwshub.com/article-parser) — Live demo of article-parser. (summary from the issue)
- [Chalk.ist](https://chalk.ist/) — Turns source code into shareable images. (summary from the issue)
- [Glob 8.0](https://github.com/isaacs/node-glob) — Major release of the shell-pattern file matching library. (summary from the issue)
- [Simple Git 3.6](https://github.com/steveukx/git-js) — Lightweight interface for running git commands from Node. (summary from the issue)
- [Papr 3.0](https://github.com/plexinc/papr) — TypeScript-aware MongoDB models. (summary from the issue)
- [Mailgun.js](https://github.com/mailgun/mailgun.js) — Official JavaScript SDK for the Mailgun email service. (summary from the issue)

## Packages and tools

- [wild-wild-path](https://github.com/ehmicky/wild-wild-path) — Object property paths with wildcards and regexps. · area: utilities
- [Node.js](https://nodejs.org/) — Runtime; 17.9.0 maintenance release and a proposed core argument parser. · area: runtime
- [oclif](https://github.com/oclif/oclif) — CLI framework; 3.0 adds native M1 Mac packages. · area: cli-terminal
- [typescript](https://www.npmjs.com/package/typescript) — Typed JavaScript; 4.7 beta. · area: build-tooling
- [express](https://www.npmjs.com/package/express) — Web framework compared on plugin design. · area: web-frameworks
- [fastify](https://www.npmjs.com/package/fastify) — Web framework compared on plugin design. · area: web-frameworks
- [@nestjs/core](https://www.npmjs.com/package/@nestjs/core) — NestJS framework compared on plugin design. · area: web-frameworks
- [next](https://www.npmjs.com/package/next) — React framework; proxying covered. · area: web-frameworks
- [npm-registry-firewall](https://github.com/antongolub/npm-registry-firewall) — Filtering npm registry proxy; 1.7 released. · area: security
- [youtubei.js](https://github.com/LuanRT/YouTube.js) — YouTube private API wrapper; 1.4 released. · area: utilities
- [article-parser](https://github.com/ndaidong/article-parser) — Article extraction from web pages. · area: utilities
- [Chalk.ist](https://chalk.ist/) — Source code to image tool. · area: utilities
- [glob](https://github.com/isaacs/node-glob) — Shell-style file matching; 8.0 released. · area: utilities
- [simple-git](https://github.com/steveukx/git-js) — Git commands from Node; 3.6 released. · area: cli-terminal
- [papr](https://github.com/plexinc/papr) — TypeScript MongoDB models; 3.0 released. · area: databases-orms
- [mailgun.js](https://github.com/mailgun/mailgun.js) — Mailgun email SDK. · area: http-networking

## Worth learning next

- How Express middleware, Fastify plugins and Nest modules differ in encapsulation.
- Registry proxies and age-based rules for keeping fresh, possibly malicious releases out of builds.

## Source

- Issue on the web: https://nodeweekly.com/issues/433
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1802871eace8d9d0)
