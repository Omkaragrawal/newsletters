---
title: "Node Weekly #404: Node gets a built-in package manager manager (not a typo)"
source: "Node Weekly"
date: 2021-09-09
topic: nodejs
tags: [node-weekly, corepack, npm-security, web-scraping, opentelemetry]
link: "https://nodeweekly.com/issues/404"
gmail_thread: "17bcbac98efb6262"
---

## Summary

Node 16.9.0 ships Corepack, an experimental way to manage package managers like Yarn and pnpm, and upgrades V8 to 9.3. The issue also covers a severe flaw in the widely used pac-resolver package, GitHub's disclosure of code execution bugs in tar and @npmcli/arborist, trace-based testing with OpenTelemetry, and tools like bundle and Renamer.

## Key takeaways

- Node 16.9.0 adds experimental Corepack, which installs and pins the Yarn or pnpm version a project declares, and V8 9.3.
- pac-resolver, with about 3 million weekly downloads, had a severe vulnerability; check whether proxy tooling pulls it in.
- GitHub urges upgrading npm and tar because of code execution bugs in tar and @npmcli/arborist.
- Malabi uses OpenTelemetry traces to assert on interactions between distributed services in tests.
- bundle.js.org shows a package's minified and gzipped size before you add it.
- cron-parser parses cron expressions in code; ssh2 provides SSH client and server modules in pure JavaScript.

## Links

### Top stories

- [Node v16.9.0 (Current) Released](https://nodejs.org/en/blog/release/v16.9.0/) — Adds experimental Corepack for managing package managers such as Yarn and pnpm, and upgrades V8 to 9.3. (summary from the issue)
- [How an npm Package with 3M Weekly Downloads Had a Severe Vulnerability](https://arstechnica.com/information-technology/2021/09/npm-package-with-3-million-weekly-downloads-had-a-severe-vulnerability/) — Ars Technica on a researcher's account of a serious flaw in pac-resolver. (summary from the issue)
- [Common npm Mistakes Every Developer Should Avoid](https://blog.bitsrc.io/common-npm-mistakes-every-developer-should-avoid-60ab0642d8f9) — Pitfalls in dependency management and package publishing. (summary from the issue)
- [GitHub Security Update: Vulnerabilities in tar and @npmcli/arborist](https://github.blog/2021-09-08-github-security-update-vulnerabilities-tar-npmcli-arborist/) — GitHub describes code execution flaws and urges upgrading npm and tar. (summary from the issue)
- [An Intro to Web Scraping with JavaScript and Node](https://www.zenrows.com/blog/web-scraping-with-javascript-and-nodejs) — Scraping with Axios, Cheerio and Playwright. (summary from the issue)
- [Simple Concurrency in Go for Fans of Promise.all](http://nathan.vegas/blog/errgroup-promise-all.html) — Maps JavaScript's Promise.all pattern onto Go's errgroup. (summary from the issue)
- [Trace-Based Testing with OpenTelemetry: Meet Malabi](https://www.aspecto.io/blog/trace-based-testing-with-opentelemetry-meet-open-source-malabi/) — Introduces Malabi, an OpenTelemetry-based framework for testing interactions between services. (summary from the issue)
- [Malabi GitHub repo](https://github.com/aspecto-io/malabi) — Source for the Malabi trace-based testing framework. (summary from the issue)
- [Why Electron Apps Are Fine](https://nielsleenheer.com/articles/2021/why-electron-apps-are-fine/) — Niels Leenheer accepts many criticisms of Electron but argues users don't mind. (summary from the issue)

### Code and tools

- [bundle](https://bundle.js.org/) — Enter a package name to see its minified, bundled and gzipped size. (summary from the issue)
- [Renamer 4.0](https://github.com/75lb/renamer) — CLI for bulk file renaming, with JavaScript replace functions for complex cases. (summary from the issue)
- [is-reachable](https://github.com/sindresorhus/is-reachable) — Checks whether a server is reachable with a TCP handshake. (summary from the issue)
- [timefind](https://github.com/Cykelero/timefind) — Terminal tool for flipping through a site's Web Archive snapshots. (summary from the issue)
- [cron-parser 4.0](https://github.com/harrisiirak/cron-parser) — Parses cron schedule expressions in your own code. (summary from the issue)
- [TypeScript npm package template](https://github.com/ryansonshine/typescript-npm-package-template) — Starter template for building an npm package in TypeScript. (summary from the issue)
- [ssh2 v1.4](https://github.com/mscdex/ssh2) — Pure JavaScript SSH2 client and server modules. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 16.9.0 adds Corepack and V8 9.3. · area: runtime
- [corepack](https://www.npmjs.com/package/corepack) — Experimental manager for package manager versions. · area: build-tooling
- [pac-resolver](https://www.npmjs.com/package/pac-resolver) — Proxy auto-config resolver with a severe vulnerability. · area: security
- [tar](https://www.npmjs.com/package/tar) — Archive library with code execution fixes. · area: security
- [@npmcli/arborist](https://www.npmjs.com/package/@npmcli/arborist) — npm dependency tree manager with code execution fixes. · area: build-tooling
- [axios](https://www.npmjs.com/package/axios) — HTTP client used in the scraping guide. · area: http-networking
- [cheerio](https://www.npmjs.com/package/cheerio) — Server-side HTML parsing for scraping. · area: utilities
- [playwright](https://www.npmjs.com/package/playwright) — Browser automation used for scraping. · area: testing
- [malabi](https://github.com/aspecto-io/malabi) — Trace-based testing with OpenTelemetry. · area: testing
- [electron](https://www.npmjs.com/package/electron) — Desktop app framework. · area: frontend-ui
- [bundle](https://bundle.js.org/) — npm package size checker. · area: build-tooling
- [renamer](https://github.com/75lb/renamer) — Bulk file renamer CLI; 4.0. · area: cli-terminal
- [is-reachable](https://github.com/sindresorhus/is-reachable) — Server reachability check. · area: http-networking
- [timefind](https://github.com/Cykelero/timefind) — Web Archive history browser for the terminal. · area: cli-terminal
- [cron-parser](https://github.com/harrisiirak/cron-parser) — Cron expression parser; 4.0. · area: utilities
- [ssh2](https://github.com/mscdex/ssh2) — SSH2 client and server; 1.4. · area: http-networking

## Worth learning next

- Pinning package manager versions per project with Corepack and the packageManager field.
- OpenTelemetry tracing in Node and using traces in tests.

## Source

- Issue on the web: https://nodeweekly.com/issues/404
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17bcbac98efb6262)
