---
title: "Node Weekly #468: Music to our ears"
source: "Node Weekly"
date: 2023-01-05
topic: nodejs
tags: [node-weekly, nodejs, sqlite, npm, desktop-apps]
link: "https://nodeweekly.com/issues/468"
gmail_thread: "1858271e75e05809"
---

## Summary

The first issue of 2023 leads with Gluon, a framework that turns websites into desktop apps using the browsers already installed, and Node 19.3.0 with npm 9.2. SQLite gets attention twice (Kent C. Dodds moving to distributed SQLite with LiteFS, and a DigitalOcean tutorial), alongside pieces on isomorphic libraries, Cypress 12, packaging npm projects with Nix and publishing to npm. Tools include a Rust-backed audio player, the EverShop ecommerce platform and a batch of releases such as Prisma 4.8 and Fastify 4.11.

## Key takeaways

- Node v19.3.0 (Current) is a minor release whose main change is the bump to npm 9.2.0.
- Gluon builds desktop apps on top of the user's installed Chromium or Firefox and runs on Node or Deno, an alternative to bundling a whole browser like Electron.
- Kent C. Dodds replaced a Postgres cluster with distributed SQLite via LiteFS, a sign SQLite is being taken seriously for production web apps.
- A Nix "lockfile trick" packages an npm project in about 20 lines by reading package-lock.json.
- Writing a library that runs on both client and server raises distinct problems (globals, bundling, environment detection) covered in DoorDash's write-up.
- Releases: Prisma 4.8, Fastify 4.11, node-dev 8.0, Typegoose 10.0, node-canvas 2.11 and Axios Cache Interceptor 1.0.

## Links

- [Gluon: Framework for Creating Desktop Apps from Sites](https://gluonjs.org/) — A framework that wraps websites into desktop apps using Node or Deno and the browsers already on the machine, supporting both Chromium and Firefox. (summary from the issue)
- [Node v19.3.0 (Current) Released](https://nodejs.org/en/blog/release/v19.3.0/) — Release notes for a minor Current release that upgrades the bundled npm to 9.2.0. (summary from the issue)
- [Five Challenges to Building an Isomorphic JS Library](https://doordash.engineering/2022/12/06/five-challenges-to-building-an-isomorphic-javascript-library/) — Nick Fahrenkrog of DoorDash walks through the hard parts of shipping one JavaScript library that runs on both the client and the server. (summary from the issue)
- [Why Cypress v12 is a Big Deal](https://glebbahmutov.com/blog/cypress-v12/) — Gleb Bahmutov shows how changes in Cypress 12 make frontend tests smoother to write and run. (summary from the issue)
- [Lockfile Trick: Package an npm Project with Nix in 20 Lines](https://www.nmattia.com/posts/2022-12-18-lockfile-trick-package-npm-project-with-nix.html) — Nicolas Mattia explains a short Nix recipe for packaging an npm project from its lockfile. (summary from the issue)
- ['I Migrated from a Postgres Cluster to Distributed SQLite with LiteFS'](https://kentcdodds.com/blog/i-migrated-from-a-postgres-cluster-to-distributed-sqlite-with-litefs) — Kent C. Dodds describes moving his site's data from a Postgres cluster to SQLite replicated with LiteFS. (summary from the issue)
- [How To Use SQLite with Node.js on Ubuntu 22.04](https://www.digitalocean.com/community/tutorials/how-to-use-sqlite-with-node-js-on-ubuntu-22-04) — Stanley Ulili's hands-on DigitalOcean tutorial for creating and querying a SQLite database from Node. (summary from the issue)
- [How to Publish to npm in 2023](https://blog.taskli.st/posts/how-to-publish-to-npm-in-2023) — Alexander Behrens covers the essentials of setting up and publishing a package to npm today. (summary from the issue)
- [Creating a Scheduling App with React, Node and Email.js](https://dev.to/novu/creating-a-scheduling-app-i-wish-somebody-showed-me-this-technique-when-i-first-started-coding-2icd) — Nevo David builds a scheduling app with a React frontend, a Node backend and Email.js for notifications. (summary from the issue)

### Code and tools

- [Symphonia: An Audio Playback Library for Node](https://github.com/tropicbliss/symphonia) — A Node library, mostly written in Rust, that plays MP3, WAV, AAC and other audio formats. (summary from the issue)
- [EverShop: Node, React, and GraphQL-Powered Ecommerce Platform](https://evershop.io/) — An in-development ecommerce platform built on Node, React and GraphQL, with docs and a demo store. (summary from the issue)
- [EverShop GitHub repo](https://github.com/evershopcommerce/evershop) — Source code for EverShop, GPL-3.0 licensed. (summary from the issue)
- [Superdiff](https://github.com/DoneDeal0/superdiff) — A library that compares two arrays or objects and returns a detailed diff of what changed. (summary from the issue)
- [Prisma Q4 2022 update](https://www.prisma.io/blog/wnip-q4-2022-f66prwkjx72s) — Prisma's blog roundup accompanying the 4.8 release of the ORM. (summary from the issue)
- [Opal 1.7 release](https://github.com/opal/opal/releases/tag/v1.7.0) — Release of the Ruby-to-JavaScript transpiler. (summary from the issue)
- [Fastify 4.11 release](https://github.com/fastify/fastify/releases/tag/v4.11.0) — A new minor release of the Fastify web framework. (summary from the issue)

### A gopher-shaped bonus

- [Go for Node.js Developers](https://github.com/miguelmota/golang-for-nodejs-developers) — Miguel Mota's side-by-side examples showing how common Node.js tasks are done in Go. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — JavaScript runtime; v19.3.0 Current upgrades npm to 9.2.0. · area: runtime
- [npm](https://www.npmjs.com/package/npm) — Package manager; 9.2.0 is bundled with Node 19.3.0. · area: build-tooling
- [Gluon](https://github.com/gluon-framework/gluon) — Builds desktop apps from websites using Node or Deno and installed Chromium or Firefox browsers. · area: frontend-ui
- [Cypress](https://www.npmjs.com/package/cypress) — End-to-end and component testing tool; v12 smooths frontend testing. · area: testing
- [Symphonia](https://github.com/tropicbliss/symphonia) — Rust-backed audio playback library for Node supporting MP3, WAV and AAC. · area: utilities
- [EverShop](https://github.com/evershopcommerce/evershop) — Node, React and GraphQL ecommerce platform, still in development. · area: web-frameworks
- [Superdiff](https://github.com/DoneDeal0/superdiff) — Returns a diff between two arrays or objects. · area: utilities
- [node-dev](https://github.com/fgnass/node-dev) — Zero-config auto-reloading for Node apps; 8.0 released. · area: cli-terminal
- [Prisma](https://github.com/prisma/prisma) — Next-generation ORM for Node and TypeScript; 4.8 released. · area: databases-orms
- [Opal](https://github.com/opal/opal) — Ruby-to-JavaScript transpiler; 1.7 released. · area: build-tooling
- [Typegoose](https://github.com/typegoose/typegoose) — Defines Mongoose models with TypeScript classes; 10.0 released. · area: databases-orms
- [zip-it-and-ship-it](https://github.com/netlify/zip-it-and-ship-it) — Netlify tool that bundles Node functions for Lambda deployment; 8.2 released. · area: devops-infra
- [node-canvas](https://github.com/Automattic/node-canvas) — Cairo-backed Canvas implementation for Node; 2.11 released. · area: utilities
- [Fastify](https://github.com/fastify/fastify) — Fast, low-overhead web framework; 4.11 released. · area: web-frameworks
- [Axios Cache Interceptor](https://github.com/arthurfiorette/axios-cache-interceptor) — Adds response caching to Axios; reached 1.0. · area: http-networking

## Worth learning next

- When distributed SQLite (LiteFS, libSQL) is a reasonable replacement for a Postgres cluster, and its write-path limits.
- Patterns for publishing dual client/server npm packages (exports maps, conditional exports).

## Source

- Issue on the web: https://nodeweekly.com/issues/468
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1858271e75e05809)
