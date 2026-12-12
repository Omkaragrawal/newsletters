---
title: "Node Weekly #440: util.parseArgs arrives in Node 18.3"
source: "Node Weekly"
date: 2022-06-02
topic: nodejs
tags: [node-weekly, nodejs-releases, npm, supply-chain-security, express]
link: "https://nodeweekly.com/issues/440"
gmail_thread: "181255a0a8ffc582"
---

## Summary

Node 18.3.0 added the experimental util.parseArgs() argument parser, brought back Windows 32-bit binaries and updated npm, V8 and Undici. GitHub made 2FA mandatory for the top 500 npm maintainers and published what it learned from April's stolen OAuth token attack, and Danny Hermes asked what npm could learn from Go's module vendoring.

## Key takeaways

- util.parseArgs() (experimental in Node 18.3.0) parses command-line flags without a dependency like yargs or commander.
- Node 18.3.0 restores Windows 32-bit binaries; 17.9.1 and 16.15.1 are dependency-update releases.
- Maintainers of the top 500 npm packages now must use 2FA.
- April's npm incident involved stolen OAuth tokens used to reach private data; GitHub's write-up gives the full timeline.
- You may not need to bundle a library before publishing to npm; shipping clean source keeps it debuggable.
- Hurl runs HTTP requests defined in plain text files and works as an API test step inside a Node project.

## Links

- [Node v18.3.0 (Current) Released](https://nodejs.org/en/blog/release/v18.3.0/) — Release updating npm, V8 and Undici, bringing back Windows 32-bit builds and adding experimental util.parseArgs. (summary from the issue)
- [Node v17.9.1](https://nodejs.org/en/blog/release/v17.9.1/) — Minor release focused on dependency updates. (summary from the issue)
- [Node v16.15.1](https://nodejs.org/en/blog/release/v16.15.1/) — Minor LTS release focused on dependency updates. (summary from the issue)
- [What npm Can Learn from Go](https://engineering.hardfin.com/2022/05/npm-mod/) — Experiment recreating Go's go mod vendor workflow with npm to spark debate on dependency management. (summary from the issue)
- [Top 500 npm Package Maintainers Now Require 2FA](https://github.blog/changelog/2022-05-31-top-500-npm-package-maintainers-now-require-2fa/) — GitHub enforces 2FA for maintainers of the top 500 packages. (summary from the issue)
- [npm Security Update: What GitHub Learnt About April's Attack](https://github.blog/2022-05-26-npm-security-update-oauth-tokens/) — Full account of the April incident where stolen OAuth tokens were used to access private data. (summary from the issue)
- [How We Converted Our Node.js Library to Deno (using Deno)](https://www.edgedb.com/blog/how-we-converted-our-node-js-library-to-deno-using-deno) — EdgeDB's runtime adapter pattern for supporting Deno from a Node codebase. (summary from the issue)
- [You May Not Need a Bundler for Your NPM Package](https://cmdcolin.github.io/posts/2022-05-27-youmaynotneedabundler) — Argues for publishing npm packages without bundling and links other approaches. (summary from the issue)
- [HTTP Testing with Hurl in Node.js](https://blog.humphd.org/http-testing-with-hurl-in-node-js/) — Running text-file-defined HTTP requests with the Rust-based Hurl CLI inside a Node project. (summary from the issue)
- [How to Build a Group Chat App with Vanilla JS, Twilio and Node](https://www.smashingmagazine.com/2022/06/build-group-chat-app-vanillajs-twilio-nodejs/) — Tutorial building a group chat app on Twilio's infrastructure. (summary from the issue)
- [Using N|Solid Runtime from npm](https://nodesource.com/blog/nsolid-runtime-from-npm) — Installing a Node build with the N|Solid metrics agent from npm. (summary from the issue)
- [New Express 5 Features to Try](https://fusebit.io/blog/new-express-5-features/) — Tour of what's new in the Express 5 beta. (summary from the issue)
- [How to Deploy a NestJS App on Google Cloud Run with GitHub Actions](https://www.tomray.dev/deploy-nestjs-cloud-run) — Deploying NestJS to Cloud Run through a GitHub Actions pipeline. (summary from the issue)

### Code & Tools

- [pkg.land](https://pkg.land/) — Suggests related or alternative npm packages for a given package. (summary from the issue)
- [Jest Image Snapshot](https://github.com/americanexpress/jest-image-snapshot) — Jest matcher for visual regression testing against baseline images with tolerances. (summary from the issue)
- [Vavite](https://github.com/cyco130/vavite) — Use Vite to develop server-side applications. (summary from the issue)
- [waitehr](https://github.com/gajus/waitehr) — CLI that waits for an HTTP response with timeouts, retries and redirects. (summary from the issue)
- [Commander 9.3](https://github.com/tj/commander.js) — Long-standing library for building Node CLIs. (summary from the issue)
- [cf-workers-telegram-bot](https://github.com/codebam/cf-workers-telegram-bot) — Serverless Telegram bot running on Cloudflare Workers. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 18.3.0 adds util.parseArgs, plus 17.9.1 and 16.15.1. · area: runtime
- [npm](https://www.npmjs.com/package/npm) — Registry now enforces 2FA for top-500 maintainers. · area: security
- [Hurl](https://blog.humphd.org/http-testing-with-hurl-in-node-js/) — Rust CLI for running HTTP requests from text files. · area: testing
- [N|Solid](https://nodesource.com/blog/nsolid-runtime-from-npm) — Node runtime with a production metrics agent, installable from npm. · area: observability
- [express](https://www.npmjs.com/package/express) — Web framework; Express 5 beta features. · area: web-frameworks
- [@nestjs/core](https://www.npmjs.com/package/@nestjs/core) — NestJS framework deployed to Cloud Run. · area: web-frameworks
- [pkg.land](https://pkg.land/) — Finds alternative npm packages. · area: utilities
- [jest-image-snapshot](https://github.com/americanexpress/jest-image-snapshot) — Visual regression matcher for Jest. · area: testing
- [vavite](https://github.com/cyco130/vavite) — Server-side development with Vite. · area: build-tooling
- [waitehr](https://github.com/gajus/waitehr) — Waits for HTTP responses with retries. · area: cli-terminal
- [commander](https://github.com/tj/commander.js) — CLI library; 9.3 released. · area: cli-terminal
- [cf-workers-telegram-bot](https://github.com/codebam/cf-workers-telegram-bot) — Telegram bot on Cloudflare Workers. · area: utilities

## Worth learning next

- Building small CLIs with util.parseArgs instead of a dependency.
- Vendoring and lockfile strategies for reproducible Node builds.
- OAuth token hygiene for CI and third-party integrations.

## Source

- Issue on the web: https://nodeweekly.com/issues/440
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/181255a0a8ffc582)
