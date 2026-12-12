---
title: "Node Weekly #448: Using Rust to build Node modules"
source: "Node Weekly"
date: 2022-07-28
topic: nodejs
tags: [node-weekly, npm, supply-chain-security, rust, bun]
link: "https://nodeweekly.com/issues/448"
gmail_thread: "1824557fc67a25e4"
---

## Summary

GitHub adds more npm security features, including a simpler login and publish flow, account linking and a new `npm audit signatures` command. The issue also covers writing ESM-based shell scripts that work on Unix and Windows, building Node native modules in Rust, a more careful round of Bun versus Node tests, and Node 18.7.0.

## Key takeaways

- `npm audit signatures` verifies registry signatures of installed packages; GitHub also simplified npm login and publish and added account linking.
- Rust can be used to write Node native modules; NAPI-RS removes much of the boilerplate.
- Follow-up testing found Bun's Node compatibility still incomplete, after an earlier flawed comparison was retracted.
- Node 18.7.0 bumps npm and Undici, adds an http `dropRequest` event and improves `util.parseArgs`.
- Node modules can be used in Deno via its compatibility features.
- Quick releases: pnpm 7.6, Fastify 4.3, Strapi 4.3, Got 12.2, Jasmine 4.3 and Ghost 5.5.

## Links

### Top stories

- [Introducing Even More Security Enhancements to npm](https://github.blog/2022-07-26-introducing-even-more-security-enhancements-to-npm/) — GitHub's post on a simpler npm login and publish flow, account linking and the new `npm audit signatures` command. (summary from the issue)
- [Creating ESM-Based Shell Scripts for Unix and Windows](https://2ality.com/2022/07/nodejs-esm-shell-scripts.html) — Dr. Axel Rauschmayer's guide to writing ESM shell scripts with Node that run on both Unix and Windows. (summary from the issue)
- [Using Rust for Writing Node Modules](https://blog.techfund.jp/p/using-rust-for-writing-nodejs-modules/) — A stripped-down walkthrough of building a Rust-powered Node extension. (summary from the issue)
- [NAPI-RS](https://napi.rs/) — Framework for building Node addons in Rust with less boilerplate, suggested as the easier route. (summary from the issue)
- [Deeper Testing of Bun's Performance and Compatibility Against Node](https://techsparx.com/nodejs/bun/speed-test.html) — David Herron's follow-up tests, finding Bun's Node compatibility incomplete but promising. (summary from the issue)
- [First trial of Bun versus Node](https://techsparx.com/nodejs/bun/1st-trial.html) — The author's earlier comparison, which turned out to be flawed. (summary from the issue)
- [Jarred Sumner's response](https://mobile.twitter.com/jarredsumner/status/1549790511422062592) — Bun's creator replying to the first comparison. (summary from the issue)
- [Node v18.7.0 (Current) Released](https://nodejs.org/en/blog/release/v18.7.0/) — A minor release bumping npm and Undici, adding an http `dropRequest` event and improving `util.parseArgs`. (summary from the issue)
- [PR: http dropRequest event](https://github.com/nodejs/node/pull/43459) — The Node pull request behind the new event. (summary from the issue)
- [How to Use Node.js Modules in Deno](https://reflect.run/articles/how-to-use-node-modules-in-deno/) — Ekekenta Clinton explains how to use Node modules inside Deno. (summary from the issue)

### Code and tools

- [simplex-noise.js 4.0](https://github.com/jwagner/simplex-noise.js) — A small, fast simplex noise library, handy for demos or adding grain to data and images. (summary from the issue)
- [Simplex noise synthwave demo](https://29a.ch/sandbox/2022/simplex-noise-synthwave/) — A browser demo built with the library. (summary from the issue)
- [serverless-bundle 5.4](https://github.com/AnomalyInnovations/serverless-bundle) — A Serverless Framework plugin that packages ES6 and TypeScript Lambda functions with sensible defaults and no config. (summary from the issue)
- [article-parser 7.0](https://github.com/ndaidong/article-parser) — Extracts article data from a URL using Mozilla's Readability under the hood. (summary from the issue)
- [article-parser demo](https://demos.pwshub.com/article-parser) — A live demo of the library. (summary from the issue)
- [ejs-static-converter](https://www.npmjs.com/package/ejs-static-converter) — Turns EJS-based Node apps that need no server-side logic into static HTML sites. (summary from the issue)

### Quick releases

- [Jasmine 4.3](https://github.com/jasmine/jasmine) — A popular JavaScript testing framework. (summary from the issue)
- [Ghost 5.5](https://github.com/TryGhost/Ghost) — A blog and CMS platform. (summary from the issue)
- [pnpm 7.6](https://github.com/pnpm/pnpm) — An efficient alternative package manager. (summary from the issue)
- [Fastify 4.3](https://github.com/fastify/fastify) — A low-overhead web framework. (summary from the issue)
- [Strapi 4.3](https://github.com/strapi/strapi) — A Node headless CMS. (summary from the issue)
- [node-acme-client 5.0](https://github.com/publishlab/node-acme-client) — A simple, unopinionated ACME client. (summary from the issue)
- [Got 12.2](https://github.com/sindresorhus/got) — A human-friendly HTTP request library. (summary from the issue)

## Packages and tools

- [npm](https://github.com/npm/cli) — Package manager; adds `npm audit signatures` and a simpler login and publish flow. · area: security
- [Node.js](https://nodejs.org/) — Runtime; 18.7.0 bumps npm and Undici, adds http dropRequest and improves util.parseArgs. · area: runtime
- [NAPI-RS](https://napi.rs/) — Framework for writing Node addons in Rust. · area: build-tooling
- [simplex-noise](https://github.com/jwagner/simplex-noise.js) — Fast simplex noise implementation; 4.0 released. · area: utilities
- [serverless-bundle](https://github.com/AnomalyInnovations/serverless-bundle) — Zero-config Serverless Framework bundling plugin for Lambda; 5.4 released. · area: devops-infra
- [article-parser](https://github.com/ndaidong/article-parser) — Extracts article content from web pages; 7.0 released. · area: utilities
- [ejs-static-converter](https://www.npmjs.com/package/ejs-static-converter) — Converts EJS apps to static HTML. · area: build-tooling
- [jasmine](https://github.com/jasmine/jasmine) — Testing framework; 4.3 released. · area: testing
- [ghost](https://github.com/TryGhost/Ghost) — Blog and CMS platform; 5.5 released. · area: web-frameworks
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 7.6 released. · area: build-tooling
- [fastify](https://github.com/fastify/fastify) — Web framework; 4.3 released. · area: web-frameworks
- [strapi](https://github.com/strapi/strapi) — Headless CMS; 4.3 released. · area: web-frameworks
- [acme-client](https://github.com/publishlab/node-acme-client) — ACME (Let's Encrypt) client; 5.0 released. · area: security
- [got](https://github.com/sindresorhus/got) — HTTP request library; 12.2 released. · area: http-networking

## Worth learning next

- Package signature verification and provenance in npm for production dependencies.
- Writing a small Rust addon with NAPI-RS for a CPU-heavy hot path.

## Source

- Issue on the web: https://nodeweekly.com/issues/448
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1824557fc67a25e4)
