---
title: "Node Weekly #545: Now Node can run even more TypeScript"
source: "Node Weekly"
date: 2024-08-27
topic: nodejs
tags: [node-weekly, typescript, nodejs-releases, npm, deno, sqlite]
link: "https://nodeweekly.com/issues/545"
gmail_thread: "19194b96ef60f585"
---

## Summary

Node v22.7.0 adds `--experimental-transform-types`, so TypeScript-only syntax is transformed and not just stripped, and turns on module syntax detection by default, while Node 20.17.0 LTS backports `require()` of synchronous ESM behind a flag. Matt Pocock walks through creating an npm package the modern way, sqlite-vec brings vector search to SQLite, Deno 1.46 is the last 1.x release and Deno's standard library is now stable. Articles cover regexes, AbortController and git tips, with tools like npm-check-updates 17, N3.js, wait-on and Better SSE.

## Key takeaways

- Node 22.7.0: `--experimental-transform-types` converts TypeScript-only syntax (such as enums) to JavaScript before running, and module syntax detection is on by default.
- Node 20.17.0 LTS backports `require()` for synchronous ESM graphs (behind a flag), `path.matchesGlob` and `stream.duplexPair`.
- sqlite-vec adds vector search to SQLite and works from Node.
- Deno 1.46 is the final 1.x release, supports Playwright and ships V8 12.9; the Deno standard library on JSR is stable and much of it runs on Node.
- Bun 1.1.25 adds `node:cluster`, with a demo reaching 1.29 million requests per second on a basic HTTP server.
- `npm-check-updates -i` lets you review and opt in to dependency upgrades one at a time.

## Links

- [How to Create an NPM Package in 2024](https://www.totaltypescript.com/how-to-create-an-npm-package) — Matt Pocock's walkthrough of best practices and tools for publishing an npm package, with a 14-minute screencast. (summary from the issue)
- [Node v22.7.0 (Current) Released](https://nodejs.org/en/blog/release/v22.7.0) — Adds `--experimental-transform-types` for TypeScript-only syntax and enables module syntax detection by default. (summary from the issue)
- [sqlite-vec](https://github.com/asg017/sqlite-vec) — Alex Garcia's vector search extension for SQLite, usable from many languages and runtimes. (summary from the issue)
- [sqlite-vec with Node.js](https://alexgarcia.xyz/sqlite-vec/js.html) — Docs for using sqlite-vec from JavaScript and Node. (summary from the issue)

### In brief

- [Deno 1.46](https://deno.com/blog/v1.46) — The final 1.x release before Deno 2, with better Node compatibility (Playwright now works) and V8 12.9. (summary from the issue)
- [Ryan Dahl on Deno 2.0](https://stackoverflow.blog/2024/08/20/ryan-dahl-deno-20-scale-improve-npm-nodejs/) — Stack Overflow's piece on the upcoming Deno 2.0 and its npm and Node story. (summary from the issue)
- [Deno 1.46 Node and npm compatibility](https://deno.com/blog/v1.46#nodejs-and-npm-compatibility) — The release section listing compatibility improvements. (summary from the issue)
- [Deno Standard Library is stable](https://x.com/deno_land/status/1826406094287368293) — Deno's announcement that its standard library is now considered stable. (summary from the issue)
- [Deno std on GitHub](https://github.com/denoland/std) — The standard library source. (summary from the issue)
- [@std packages on JSR](https://jsr.io/@std) — The suite of packages for data structures, crypto, time and more, many of which work on Node. (summary from the issue)
- [Bun 1.1.25](https://bun.sh/blog/bun-v1.1.25) — Adds `node:cluster` support, demoed at 1.29 million requests per second. (summary from the issue)
- [Node v20.17.0 (LTS) Released](https://nodejs.org/en/blog/release/v20.17.0) — Backports `require()` of synchronous ESM (flagged), `matchesGlob` and `duplexPair`. (summary from the issue)

### Articles

- [Regexes Got Good: The History (and Future) of Regular Expressions in JavaScript](https://www.smashingmagazine.com/2024/08/history-future-regular-expressions-javascript/) — Steven Levithan tours how JavaScript regex support has improved. (summary from the issue)
- [Understanding AbortController in Node.js](https://betterstack.com/community/guides/scaling-nodejs/understanding-abortcontroller/) — Using AbortController to cancel async work in Node. (summary from the issue)
- [Generating Unique Random Numbers in JavaScript Using Sets](https://www.smashingmagazine.com/2024/08/generating-unique-random-numbers-javascript-using-sets/) — Using a Set to produce unique random numbers. (summary from the issue)
- [Configuring SSH Keys for Multiple GitHub Accounts](https://stevenharman.net/configure-ssh-keys-for-multiple-github-accounts) — Steven Harman on SSH config for several GitHub accounts. (summary from the issue)
- [Top Ten `git` Tips and Tricks](https://www.honeybadger.io/blog/git-tricks/) — Honeybadger's git tips. (summary from the issue)

### Code and tools

- [npm-check-updates 17.0](https://github.com/raineorshine/npm-check-updates) — Upgrades `package.json` dependencies to their latest versions, with an interactive `-i` mode. (summary from the issue)
- [html-metadata 2.0](https://github.com/wikimedia/html-metadata) — Wikimedia's scraper for Schema.org, Dublin Core, JSON-LD, Open Graph and meta tags. (summary from the issue)
- [N3.js](https://github.com/rdfjs/N3.js) — A fast, spec-compliant streaming RDF library for Node and browsers. (summary from the issue)
- [RDF Primer](https://www.w3.org/TR/rdf-primer/) — W3C introduction to the Resource Description Framework. (summary from the issue)
- [wait-on 8.0](https://github.com/jeffbski/wait-on) — Waits for files, ports or sockets to become available or unavailable. (summary from the issue)
- [Better SSE 0.13](https://github.com/MatthewWid/better-sse) — A simple, spec-compliant, dependency-free server-sent events implementation. (summary from the issue)
- [Using server-sent events (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events) — MDN's guide to SSE. (summary from the issue)
- [jsdom 25.0](https://github.com/jsdom/jsdom) — Pure JS implementation of the WHATWG DOM and HTML standards. (summary from the issue)
- [Happy DOM 15.0](https://github.com/capricorn86/happy-dom) — A JavaScript web browser implementation without a UI. (summary from the issue)
- [Tedious 19.0](https://github.com/tediousjs/tedious) — TDS module for SQL Server. (summary from the issue)
- [Awilix 11.0](https://github.com/jeffijoe/awilix) — Inversion of control container for Node. (summary from the issue)
- [fdir 6.3](https://github.com/thecodrr/fdir/releases/tag/v6.3.0) — Fast directory crawler and globbing library. (summary from the issue)
- [pnpm 9.9](https://github.com/pnpm/pnpm/releases/tag/v9.9.0) — Package manager release. (summary from the issue)
- [Poku 2.5](https://github.com/wellwelwel/poku) — Cross-platform JavaScript test runner. (summary from the issue)
- [Javet 3.1.5](https://github.com/caoccao/Javet) — Embeds V8 and Node in Java. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v22.7.0) — Runtime; 22.7.0 adds --experimental-transform-types and default module detection; 20.17.0 LTS backports require(esm). · area: runtime
- [sqlite-vec](https://github.com/asg017/sqlite-vec) — Vector search extension for SQLite. · area: databases-orms
- [Deno](https://deno.com/blog/v1.46) — Runtime; 1.46 is the last 1.x release with V8 12.9. · area: runtime
- [@std (Deno standard library)](https://jsr.io/@std) — Stable cross-runtime standard library on JSR. · area: utilities
- [Bun](https://bun.sh/blog/bun-v1.1.25) — Runtime; 1.1.25 adds node:cluster. · area: runtime
- [npm-check-updates](https://github.com/raineorshine/npm-check-updates) — Dependency upgrader; 17.0 released. · area: build-tooling
- [html-metadata](https://github.com/wikimedia/html-metadata) — HTML metadata scraper; 2.0 released. · area: utilities
- [n3](https://github.com/rdfjs/N3.js) — Streaming RDF library. · area: utilities
- [wait-on](https://github.com/jeffbski/wait-on) — Waits for ports, files and sockets; 8.0 released. · area: cli-terminal
- [better-sse](https://github.com/MatthewWid/better-sse) — Server-sent events implementation; 0.13 released. · area: http-networking
- [jsdom](https://github.com/jsdom/jsdom) — DOM implementation; 25.0 released. · area: testing
- [happy-dom](https://github.com/capricorn86/happy-dom) — Headless browser implementation; 15.0 released. · area: testing
- [tedious](https://github.com/tediousjs/tedious) — SQL Server driver; 19.0 released. · area: databases-orms
- [awilix](https://github.com/jeffijoe/awilix) — IoC container; 11.0 released. · area: utilities
- [fdir](https://github.com/thecodrr/fdir/releases/tag/v6.3.0) — Directory crawler; 6.3 released. · area: utilities
- [pnpm](https://github.com/pnpm/pnpm/releases/tag/v9.9.0) — Package manager; 9.9 released. · area: build-tooling
- [poku](https://github.com/wellwelwel/poku) — Test runner; 2.5 released. · area: testing
- [Javet](https://github.com/caoccao/Javet) — Java plus V8 embedding; 3.1.5 released. · area: runtime

## Worth learning next

- The difference between `--experimental-strip-types` and `--experimental-transform-types`, and which TS features each supports.
- Building a small RAG or semantic search feature with sqlite-vec from Node.
- Server-sent events versus WebSockets for streaming updates from a Node API.

## Source

- Issue on the web: https://nodeweekly.com/issues/545
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19194b96ef60f585)
