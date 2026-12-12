---
title: "Node Weekly #454: Creating an npm package in 2022"
source: "Node Weekly"
date: 2022-09-15
topic: nodejs
tags: [node-weekly, npm, sql, jwt, static-analysis]
link: "https://nodeweekly.com/issues/454"
gmail_thread: "183425b36387b787"
---

## Summary

Snyk's Brian Clark walks through creating an npm package with 2022 best practices, and a Sophos write-up covers a USENIX paper on automatically finding bugs in Node packages using dependency graphs. Node 18.9.0 is a quiet minor release, and the issue adds tutorials on Remix basics, JWT security and private GitHub npm packages in CodeBuild, plus SafeQL, an ESLint plugin that checks SQL queries against your database.

## Key takeaways

- A modern npm package needs proper exports, types, tests, CI and a release flow; tools like np help with publishing.
- Researchers used object dependency graphs to automatically find vulnerabilities across the Node ecosystem.
- SafeQL connects to a Postgres database and flags SQL mistakes in JavaScript code at lint time.
- Favicons 7.0 swaps Jimp for Sharp, adds maskable icons and moves to TypeScript.
- `git diff a..b` compares two commits directly, while `a...b` compares b with the merge base of a and b.
- zig-napigen generates Node-API bindings automatically for Zig projects.

## Links

### Top stories

- [Best Practices for Creating a Modern npm Package](https://snyk.io/blog/best-practices-create-modern-npm-package/) — A step-by-step walkthrough of building an npm package with 2022 best practices. (summary from the issue)
- [np](https://github.com/sindresorhus/np) — A release helper the tutorial suggests adding when needed. (summary from the issue)
- [On Automatically Finding Bugs in the Node.js Ecosystem](https://nakedsecurity.sophos.com/2022/08/30/javascript-bugs-aplenty-in-node-js-ecosystem-found-automatically/) — Paul Ducklin looks at a USENIX paper describing a system that finds bugs using dependency graphs. (summary from the issue)
- [USENIX Security 2022 paper (PDF)](https://www.usenix.org/system/files/sec22-li-song.pdf) — The USENIX Security 2022 paper itself. (summary from the issue)

### News

- [Node.js 18.9.0](https://nodejs.org/en/blog/release/v18.9.0/) — A minor release with no headline features. (summary from the issue)
- [Set Up a New Mac, Fast](https://cpojer.net/posts/set-up-a-new-mac-fast) — Christoph Nakazawa shares how he sets up a new Mac. (summary from the issue)

### Articles

- [The Basics of Remix](https://css-tricks.com/the-basics-of-remix/) — An introduction to routing, forms, headers, meta tags and links in Remix. (summary from the issue)
- [Scraping Google Scholar Results with Node and Cheerio](https://serpdog.io/blog/scrape-google-scholar-results) — A tutorial on scraping Google Scholar with Node and Cheerio. (summary from the issue)
- [Reddit OAuth: Let Users Sign into Your App with a Reddit Login](https://fusebit.io/blog/reddit-oauth/) — A quick tutorial on adding Reddit login to a Next.js app. (summary from the issue)
- [Using Private GitHub npm repositories in AWS CodeBuild](https://dev.to/aws-builders/using-private-github-npm-repositories-in-codebuild-16b3) — How to install private GitHub-hosted npm packages in AWS CodeBuild. (summary from the issue)
- [git diff and .. vs ...](http://peter.eisentraut.org/blog/2022/09/13/git-diff-and-git-log-and-dots) — Explains the difference between two-dot and three-dot ranges in git diff and git log. (summary from the issue)
- [Secure Your Node.js App with JSON Web Tokens](https://blog.appsignal.com/2022/09/14/secure-your-nodejs-app-with-json-web-tokens) — A guide to securing a Node app with JWTs. (summary from the issue)

### Code and tools

- [SafeQL](https://www.safeql.dev/) — An ESLint plugin that connects to your database and flags SQL mistakes in code; Postgres only for now. (summary from the issue)
- [Favicons 7.0](https://github.com/itgalaxy/favicons) — Favicon generator now using Sharp instead of Jimp, with maskable icons and TypeScript. (summary from the issue)
- [zig-napigen](https://github.com/cztomsik/zig-napigen) — Generates Node-API bindings for any Zig project. (summary from the issue)
- [Zig](https://ziglang.org/) — The systems language the bindings target. (summary from the issue)
- [Bun](https://bun.sh/) — The JS runtime built with Zig, mentioned as context. (summary from the issue)

### Releases

- [Fastify 4.6](https://github.com/fastify/fastify/releases/tag/v4.6.0) — A release of the fast web framework. (summary from the issue)
- [Hexo 6.3](https://github.com/hexojs/hexo) — A release of the Node blog framework. (summary from the issue)
- [llnode 4.0](https://github.com/nodejs/llnode) — A tool for inspecting Node processes or core dumps in LLDB. (summary from the issue)
- [Generic Pool 3.9](https://github.com/coopernurse/node-pool) — A resource pool with a Promise-based API. (summary from the issue)
- [cacheable-request 10.0](https://github.com/jaredwray/cacheable-request/releases/tag/v10.0.0) — Wraps native HTTP requests with RFC-compliant caching. (summary from the issue)
- [Light My Request 5.6](https://github.com/fastify/light-my-request) — Injects fake HTTP requests for testing. (summary from the issue)

## Packages and tools

- [np](https://github.com/sindresorhus/np) — Interactive npm publish helper. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; 18.9.0 is a minor release. · area: runtime
- [Remix](https://css-tricks.com/the-basics-of-remix/) — Full-stack React web framework. · area: web-frameworks
- [cheerio](https://www.npmjs.com/package/cheerio) — Server-side HTML parsing used for scraping. · area: utilities
- [AWS CodeBuild](https://dev.to/aws-builders/using-private-github-npm-repositories-in-codebuild-16b3) — AWS CI build service. · area: devops-infra
- [SafeQL](https://www.safeql.dev/) — ESLint plugin that validates SQL queries against Postgres. · area: databases-orms
- [favicons](https://github.com/itgalaxy/favicons) — Favicon generator; 7.0 moves to Sharp and TypeScript. · area: frontend-ui
- [zig-napigen](https://github.com/cztomsik/zig-napigen) — Node-API binding generator for Zig. · area: build-tooling
- [fastify](https://github.com/fastify/fastify) — Web framework; 4.6 released. · area: web-frameworks
- [hexo](https://github.com/hexojs/hexo) — Blog framework; 6.3 released. · area: web-frameworks
- [llnode](https://github.com/nodejs/llnode) — LLDB plugin for Node core dumps; 4.0 released. · area: observability
- [generic-pool](https://github.com/coopernurse/node-pool) — Promise-based resource pool; 3.9 released. · area: utilities
- [cacheable-request](https://github.com/jaredwray/cacheable-request) — HTTP caching wrapper; 10.0 released. · area: http-networking
- [light-my-request](https://github.com/fastify/light-my-request) — Fake HTTP request injection; 5.6 released. · area: testing

## Worth learning next

- Publishing dual ESM/CJS packages with an exports map and type definitions.
- Lint-time SQL checking (SafeQL) for Postgres-heavy services.

## Source

- Issue on the web: https://nodeweekly.com/issues/454
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/183425b36387b787)
