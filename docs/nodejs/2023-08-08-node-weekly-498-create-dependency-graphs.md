---
title: "Node Weekly #498: Let's create some dependency graphs"
source: "Node Weekly"
date: 2023-08-08
topic: nodejs
tags: [node-weekly, dependency-graphs, testing, security-releases, image-processing, electron]
link: "https://nodeweekly.com/issues/498"
gmail_thread: "189d5b1129a38478"
---

## Summary

The issue leads with npmgraph, a web tool that draws dependency graphs for packages or a whole package.json, and a curated list of the best JavaScript testing articles. Before a two-week summer break, it flags imminent Node security releases for 16, 18 and 20, Deno 1.36's further Node compatibility, and a long list of tools and releases from Electron Fiddle and Jimp to Puppeteer 21, Pino and Undici.

## Key takeaways

- npmgraph visualises the dependency tree of one or more packages or a package.json, with colouring options and SVG export.
- Node.js security releases for the 16.x, 18.x and 20.x lines were due on August 8, 2023.
- Deno 1.36 adds more security options, a `node:test` polyfill and a complete `node:os` polyfill.
- For promise delays in Node-only code, `node:timers/promises` can replace the delay package.
- Releases: Puppeteer 21.0, express-rate-limit 6.9, Opossum 8.1, AutoCannon 7.12, Marked 7.0, Piscina 4.1, Pino 8.15, Undici 5.23, mysql2 3.6.
- Node Weekly paused for two weeks and returned on August 29, 2023.

## Links

- [npmgraph](https://npmgraph.js.org/) — Web tool that graphs the dependencies of packages or a package.json, with colouring and SVG export (summary from the issue)
- [A Compilation of Outstanding JS Testing Articles](https://practica.dev/blog/a-compilation-of-outstanding-testing-articles-with-javaScript/) — Yoni Goldberg's opinionated list of ten Node-focused testing articles, plus a pointer to his testing best practices guide (summary from the issue)

### Asides

- [August 2023 security releases](https://nodejs.org/en/blog/vulnerability/august-2023-security-releases) — Node security releases for 16.x, 18.x and 20.x due the same day (summary from the issue)
- [Deno 1.36](https://deno.com/blog/v1.36) — Deno release with extended security options, a node:test polyfill and a finished node:os polyfill (summary from the issue)
- [An Express.js-based source viewer app](https://krasimirtsonev.com/blog/article/expressjs-source-viewer) — Krasimir Tsonev builds view-source, a small Express app for browsing source code (summary from the issue)
- [ModelFusion guide](https://modelfusion.dev/guide/) — New library for building AI apps, chatbots and agents (summary from the issue)

### Reading

- [Puppeteer in Node.js: More Antipatterns to Avoid](https://blog.appsignal.com/2023/06/14/puppeteer-in-nodejs-more-antipatterns-to-avoid.html) — Greg Gorlen lists common Puppeteer mistakes and what to do instead (summary from the issue)
- [Creating a Node API with Knex and Postgres](https://blog.openreplay.com/create-a-node-api-with-knex-and-postgresql/) — David Ekete's tutorial on building an API backed by PostgreSQL through Knex (summary from the issue)
- [How GitHub Actions 10x My Productivity](https://www.youtube.com/watch?v=yfBtjLxn_6k) — Fireship video on automating work with GitHub Actions (summary from the issue)

### Code and tools

- [Electron Fiddle](https://www.electronjs.org/fiddle) — Playground for quickly trying out Electron desktop app ideas (summary from the issue)
- [node-jq](https://github.com/sanack/node-jq) — Node wrapper that makes calling the jq JSON tool easier; 3.0 released (summary from the issue)
- [Jimp](https://github.com/jimp-dev/jimp) — Pure JavaScript image processing with several formats and no native dependencies (summary from the issue)
- [Filesize.js](https://filesizejs.com/) — Turns byte counts into readable strings, such as 123456 bytes into roughly 120.56 KB (summary from the issue)
- [tsup](https://tsup.egoist.dev/) — Zero-config esbuild-powered bundler for TypeScript and JavaScript libraries; 7.2 released (summary from the issue)
- [delay](https://github.com/sindresorhus/delay) — Delay a promise for a set time; Node-only code can use node:timers/promises instead (summary from the issue)
- [Supercluster](https://github.com/mapbox/supercluster) — Mapbox library for fast clustering of geographic points (summary from the issue)

### Quick releases

- [Puppeteer](https://pptr.dev/) — Headless Chrome and Chromium automation; 21.0 released (summary from the issue)
- [express-rate-limit](https://github.com/express-rate-limit/express-rate-limit) — Basic rate limiting for Express; 6.9 released (summary from the issue)
- [node-html-to-image](https://github.com/frinyvonnick/node-html-to-image) — Renders HTML to images with Puppeteer; 4.0 released (summary from the issue)
- [Opossum](https://github.com/nodeshift/opossum) — Circuit breaker that fails fast when a dependency is down; 8.1 released (summary from the issue)
- [AutoCannon](https://github.com/mcollina/autocannon) — wrk-inspired HTTP/1.1 benchmarking tool; 7.12 released (summary from the issue)
- [Crawlee 3.5.0 release](https://github.com/apify/crawlee/releases/tag/v3.5.0) — Release notes for the scraping and browser automation library (summary from the issue)
- [graphql-constraint-directive](https://github.com/confuser/graphql-constraint-directive) — Validates GraphQL fields with constraint directives; 5.2 released (summary from the issue)
- [Marked](https://github.com/markedjs/marked) — Fast Markdown parser and compiler; 7.0 released (summary from the issue)
- [Piscina](https://github.com/piscinajs/piscina) — Efficient worker thread pool; 4.1 released (summary from the issue)
- [Pino](https://github.com/pinojs/pino) — Fast JSON logger; 8.15 released (summary from the issue)
- [Undici](https://github.com/nodejs/undici) — Modern HTTP/1.1 client; 5.23 released (summary from the issue)
- [node-mysql2](https://github.com/sidorares/node-mysql2) — MySQL driver for Node; 3.6 released (summary from the issue)

## Packages and tools

- [npmgraph](https://npmgraph.js.org/) — Visualises npm dependency graphs. · area: build-tooling
- [Deno](https://deno.com/blog/v1.36) — Alternative runtime; 1.36 adds node:test and node:os polyfills. · area: runtime
- [express](https://www.npmjs.com/package/express) — Web framework used for a source viewer app. · area: web-frameworks
- [modelfusion](https://modelfusion.dev/guide/) — Library for AI apps, chatbots and agents. · area: ai-llm
- [knex](https://www.npmjs.com/package/knex) — SQL query builder used with Postgres. · area: databases-orms
- [Electron Fiddle](https://www.electronjs.org/fiddle) — Playground for Electron experiments. · area: frontend-ui
- [node-jq](https://github.com/sanack/node-jq) — Wrapper around jq; 3.0 released. · area: utilities
- [jimp](https://github.com/jimp-dev/jimp) — Pure JS image processing. · area: utilities
- [filesize](https://filesizejs.com/) — Human-readable file sizes. · area: utilities
- [tsup](https://tsup.egoist.dev/) — Zero-config TypeScript bundler; 7.2 released. · area: build-tooling
- [delay](https://github.com/sindresorhus/delay) — Promise delay helper. · area: utilities
- [supercluster](https://github.com/mapbox/supercluster) — Geospatial point clustering. · area: utilities
- [puppeteer](https://pptr.dev/) — Headless browser automation; 21.0 released. · area: testing
- [express-rate-limit](https://github.com/express-rate-limit/express-rate-limit) — Rate limiting middleware; 6.9 released. · area: security
- [node-html-to-image](https://github.com/frinyvonnick/node-html-to-image) — HTML to image via Puppeteer; 4.0 released. · area: utilities
- [opossum](https://github.com/nodeshift/opossum) — Circuit breaker; 8.1 released. · area: http-networking
- [autocannon](https://github.com/mcollina/autocannon) — HTTP benchmarking tool; 7.12 released. · area: testing
- [crawlee](https://github.com/apify/crawlee) — Scraping and browser automation; 3.5 released. · area: utilities
- [graphql-constraint-directive](https://github.com/confuser/graphql-constraint-directive) — GraphQL field validation; 5.2 released. · area: data-validation
- [marked](https://github.com/markedjs/marked) — Markdown parser; 7.0 released. · area: utilities
- [piscina](https://github.com/piscinajs/piscina) — Worker thread pool; 4.1 released. · area: utilities
- [pino](https://github.com/pinojs/pino) — JSON logger; 8.15 released. · area: observability
- [undici](https://github.com/nodejs/undici) — HTTP/1.1 client; 5.23 released. · area: http-networking
- [mysql2](https://github.com/sidorares/node-mysql2) — MySQL driver; 3.6 released. · area: databases-orms

## Worth learning next

- Graph your service's dependency tree with npmgraph and look for heavy or duplicated packages.
- Add a circuit breaker such as Opossum around one flaky downstream call.
- Benchmark an endpoint with AutoCannon before and after a change.

## Source

- Issue on the web: https://nodeweekly.com/issues/498
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/189d5b1129a38478)
