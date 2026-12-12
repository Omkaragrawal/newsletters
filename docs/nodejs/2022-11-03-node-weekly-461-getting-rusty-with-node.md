---
title: "Node Weekly #461: Getting Rusty with Node, but in a good way"
source: "Node Weekly"
date: 2022-11-03
topic: nodejs
tags: [node-weekly, rust, security-releases, npm, remix]
link: "https://nodeweekly.com/issues/461"
gmail_thread: "1843e78f890142d3"
---

## Summary

Node security releases for 14.x through 19.x were due the same day, fixing three vulnerabilities. The issue looks at how Rust fits with Node (Node-API versus WebAssembly, and Neon for bindings), Shopify's acquisition of the Remix team, and npm now requiring 2FA for high-impact package maintainers while deprecating PGP signatures. It also covers Node's new watch mode, TypeScript's ESM docs, MySQL 8's TypeScript-ready driver and tools like directory-serve, Zip It And Ship It 8.0 and Sharp.

## Key takeaways

- Security releases for Node 14.x, 16.x, 18.x and 19.x fix three vulnerabilities; patch promptly.
- Rust can extend Node either as a native Node-API addon (Neon, NAPI-RS) or compiled to WebAssembly, with different trade-offs.
- npm now requires two-factor auth for maintainers of high-impact packages; PGP-signed packages stop after March 31, 2023.
- Node 14.21.0 LTS updates Corepack and adds an `--openssl-shared-config` option.
- `node --watch` in 18.11+ and 19 gives built-in reload on file change, similar to nodemon.
- Oracle's official MySQL 8 Node driver now ships TypeScript support.

## Links

### Top stories

- [Node Security Releases Expected.. Today?](https://nodejs.org/en/blog/vulnerability/november-2022-security-releases/) — Security fixes for three vulnerabilities in Node 14.x, 16.x, 18.x and 19.x, with the post updated when they ship. (summary from the issue)
- [On Rust and Its Relationship with Node](https://sprkl.dev/performance-rust-node-js/) — A short interview on how Rust and Node work together, and Node-API versus WebAssembly. (summary from the issue)
- [Node.js Native Modules with Rust](https://blog.risingstack.com/node-js-native-modules-with-rust/) — A tutorial on building native Node modules in Rust. (summary from the issue)
- [Neon](https://neon-bindings.com/) — A direct route to writing Rust bindings for Node. (summary from the issue)
- [The Remix Project is Joining Shopify](https://shopify.engineering/remix-joins-shopify) — Shopify brings the Remix team and technology in-house, backing its full-stack approach. (summary from the issue)
- [How We Built Hydrogen](https://shopify.engineering/how-we-built-hydrogen) — Background on Shopify's React-powered commerce framework. (summary from the issue)
- [Remix](https://remix.run/) — The full-stack web framework itself. (summary from the issue)
- [How to Build, Test, and Publish a TypeScript npm Package in 2022](https://www.strictmode.io/articles/build-test-and-publish-npm-package-2022) — A short walkthrough of the basic steps. (summary from the issue)

### In brief

- [Node v14.21.0 (LTS)](https://nodejs.org/en/blog/release/v14.21.0/) — Adds a Corepack upgrade and a new OpenSSL shared-config option. (summary from the issue)
- [Corepack docs](https://nodejs.org/api/corepack.html) — Node's tool for managing package manager versions. (summary from the issue)
- [PR: --openssl-shared-config](https://github.com/nodejs/node/pull/43124) — The pull request adding the OpenSSL option. (summary from the issue)
- [High-impact npm package maintainers now require 2FA](https://github.blog/changelog/2022-11-01-high-impact-package-maintainers-now-require-2fa/) — Publishing high-impact packages now requires two-factor authentication. (summary from the issue)
- [npm signature verification using PGP keys is now deprecated](https://github.blog/changelog/2022-11-01-npm-signature-verification-using-pgp-keys-is-now-deprecated/) — No new packages will be signed with PGP keys after March 31, 2023. (summary from the issue)

### Videos and articles

- [Looking at the Brand New Node.js Watch Mode](https://www.youtube.com/watch?v=vasf87dUUcI) — A six-minute practical look at `--watch` in Node 18.11.0 and 19.0. (summary from the issue)
- [nodemon](https://github.com/remy/nodemon) — The tool the new watch mode resembles. (summary from the issue)
- [TypeScript and ECMAScript Modules in Node.js](https://www.typescriptlang.org/docs/handbook/esm-node.html) — Official TypeScript docs on using ESM with Node. (summary from the issue)
- [Oracle Says 'Hello TypeScript' in its MySQL 8 Client](https://blogs.oracle.com/mysql/post/hello-typescript) — TypeScript support arrives in Oracle's official MySQL 8 Node driver. (summary from the issue)
- [MySQL Connector/Node.js 8.0 docs](https://dev.mysql.com/doc/dev/connector-nodejs/8.0/) — Documentation for the MySQL 8 Node connector. (summary from the issue)
- [Don't Be Afraid of Reverting Code in Git](https://sericaia.me/blog/2022-10-24/don-t-be-afraid-of-reverting-code-in-git) — Encourages developers to revert changes in git without fear. (summary from the issue)

### Code and tools

- [directory-serve](https://github.com/cube-root/directory-serve) — `npx directory-serve .` serves the current directory over HTTP with a web UI and QR code. (summary from the issue)
- [Zip It And Ship It 8.0](https://github.com/netlify/zip-it-and-ship-it) — Builds ZIP archives of Node, Go or Rust functions for Lambda; v8 moves to ESM and Vitest and drops Node 12. (summary from the issue)
- [Sharp](https://sharp.pixelplumbing.com/) — Long-standing, high-performance Node image processing library. (summary from the issue)
- [Eleven](https://github.com/eleven-sh/cli) — Spins up code sandbox VMs on AWS or Hetzner with automatic HTTPS for Node, Python, Ruby and Go. (summary from the issue)
- [neon-env](https://github.com/SuperchupuDev/neon-env) — A typed environment variable parser. (summary from the issue)
- [env-schema](https://github.com/fastify/env-schema) — Another env validation option from the Fastify team. (summary from the issue)
- [pgdump-aws-lambda](https://github.com/jameshy/pgdump-aws-lambda) — Streams pg_dump output to S3 from an AWS Lambda function. (summary from the issue)

### Releases

- [Jasmine 4.5](https://github.com/jasmine/jasmine) — Simple testing framework for browsers and Node. (summary from the issue)
- [Medusa 1.6](https://medusajs.com/) — An open-source, Shopify-style ecommerce platform. (summary from the issue)
- [node-deep-equal 2.1](https://github.com/inspect-js/node-deep-equal) — A faster standalone `assert.deepEqual()`. (summary from the issue)
- [AdminJS 6.6](https://github.com/SoftwareBrothers/adminjs) — Automatic admin interfaces. (summary from the issue)
- [easy-soap-request 5.2](https://github.com/circa10a/easy-soap-request) — A small SOAP client. (summary from the issue)
- [npm 9.1.0](https://github.com/npm/cli/releases/tag/v9.1.0) — A new npm CLI release. (summary from the issue)

### A brief aside: Glitch

- [Glitch](https://glitch.com/) — An online JavaScript app platform focused on remixing small projects, reviewed by the editor. (summary from the issue)
- [An exciting leap forward for Glitch](https://blog.glitch.com/post/an-exciting-leap-forward-for-glitch) — Glitch's post on being acquired by Fastly. (summary from the issue)
- [Glitch Eleventy starter](https://glitch.com/~glitch-hello-eleventy) — An example Eleventy static site on Glitch. (summary from the issue)
- [Replit](https://replit.com/) — A broader, more serious alternative in the same space. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; security releases for 14.x to 19.x, and 14.21.0 updates Corepack. · area: runtime
- [Neon](https://neon-bindings.com/) — Rust bindings for writing Node native modules. · area: build-tooling
- [Remix](https://remix.run/) — Full-stack React framework, now part of Shopify. · area: web-frameworks
- [Hydrogen](https://shopify.engineering/how-we-built-hydrogen) — Shopify's React commerce framework. · area: web-frameworks
- [Corepack](https://nodejs.org/api/corepack.html) — Manages package manager versions in Node. · area: build-tooling
- [npm](https://github.com/npm/cli) — Package manager; 2FA required for high-impact maintainers, 9.1.0 released. · area: security
- [nodemon](https://github.com/remy/nodemon) — File-watch restarter. · area: build-tooling
- [@mysql/xdevapi](https://dev.mysql.com/doc/dev/connector-nodejs/8.0/) — Oracle's MySQL 8 Node connector, now with TypeScript support. · area: databases-orms
- [directory-serve](https://github.com/cube-root/directory-serve) — Serves a local directory over HTTP with a QR code. · area: cli-terminal
- [@netlify/zip-it-and-ship-it](https://github.com/netlify/zip-it-and-ship-it) — Packages functions for Lambda; 8.0 goes ESM. · area: devops-infra
- [sharp](https://sharp.pixelplumbing.com/) — Fast image processing. · area: utilities
- [eleven](https://github.com/eleven-sh/cli) — Cloud code sandboxes with automatic HTTPS. · area: devops-infra
- [neon-env](https://github.com/SuperchupuDev/neon-env) — Typed environment variable parser. · area: data-validation
- [env-schema](https://github.com/fastify/env-schema) — JSON-schema-based env validation. · area: data-validation
- [pgdump-aws-lambda](https://github.com/jameshy/pgdump-aws-lambda) — Postgres backups to S3 via Lambda. · area: databases-orms
- [jasmine](https://github.com/jasmine/jasmine) — Testing framework; 4.5 released. · area: testing
- [medusa](https://medusajs.com/) — Open-source ecommerce platform; 1.6 released. · area: web-frameworks
- [deep-equal](https://github.com/inspect-js/node-deep-equal) — Standalone deep equality; 2.1 released. · area: utilities
- [adminjs](https://github.com/SoftwareBrothers/adminjs) — Admin panel; 6.6 released. · area: web-frameworks
- [easy-soap-request](https://github.com/circa10a/easy-soap-request) — Small SOAP client; 5.2 released. · area: http-networking
- [Glitch](https://glitch.com/) — Online platform for building and remixing JS apps. · area: devops-infra
- [Replit](https://replit.com/) — Online IDE and hosting platform. · area: devops-infra

## Worth learning next

- Node-API addons in Rust (Neon or NAPI-RS) versus WebAssembly for CPU-heavy work.
- Corepack for pinning pnpm or Yarn versions across a team.

## Source

- Issue on the web: https://nodeweekly.com/issues/461
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1843e78f890142d3)
