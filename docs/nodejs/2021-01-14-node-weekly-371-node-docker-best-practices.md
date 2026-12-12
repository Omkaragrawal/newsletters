---
title: "Node Weekly #371: Best practices for using Node with Docker"
source: "Node Weekly"
date: 2021-01-14
topic: nodejs
tags: [node-weekly, docker, esm, typescript, low-code]
link: "https://nodeweekly.com/issues/371"
gmail_thread: "17701ef472395d50"
---

## Summary

Sindre Sorhus explains why package authors should get ready for ES modules, and Snyk publishes ten best practices for building small, secure Node Docker images. The issue also covers Amplication's code-free Node app generator, the TypeScript 4.2 beta, the closing of the official npm blog, and tools such as Keystone, Turf.js, CodeceptJS and the Aedes MQTT broker.

## Key takeaways

- Sindre Sorhus planned to move a large set of popular packages to ESM, so consumers should prepare for pure-ESM dependencies.
- Snyk's Docker guidance covers deterministic installs, small base images, running as a non-root user, handling signals properly and multi-stage builds.
- TypeScript 4.2 beta adds leading and middle rest elements in tuples, keeps type alias names in more places, and errors on non-object right-hand sides of `in`.
- The npm blog closed after 7 years and 373 posts; npm release news moved to the GitHub blog.
- Amplication generates a Node server with data models and a React admin client from a UI.
- Server-sent events are a simple option for one-way real-time updates from server to browser.

## Links

- [Get Ready For ESM](https://blog.sindresorhus.com/get-ready-for-esm-aa53530b3f77) — Sindre Sorhus lays out why ES modules matter for package maintainers and the plan for moving those packages to them (summary from the issue)
- [Ten Best Practices to Containerize Node Web Apps with Docker](https://snyk.io/blog/10-best-practices-to-containerize-nodejs-web-applications-with-docker/) — Liran Tal and Yoni Goldberg give production guidelines for optimized, secure Node Docker images (summary from the issue)
- [Amplication: Create Node Applications, Without Coding?](https://github.com/amplication/amplication) — Repo for a tool that generates a full Node server with data models and a React client in minutes (summary from the issue)
- [Hacker News discussion of Amplication](https://news.ycombinator.com/item?id=25749492) — Community thread discussing the Amplication launch (summary from the issue)
- [Announcing TypeScript 4.2 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-4-2-beta/) — Microsoft's beta post covering more flexible tuple rest elements, better preserved type aliases and stricter `in` checks (summary from the issue)
- [RIP: The Official npm.js Blog](https://blog.npmjs.org/) — npm and GitHub announce the end of the npm blog after seven years, with news moving to the GitHub blog (summary from the issue)

### Tutorials and stories

- [Use Node.js with Docker and Docker Compose for a Better Developer Experience](https://blog.logrocket.com/node-js-docker-improve-dx/) — Geshan Manandhar shows a local development setup that combines Node, Docker and Docker Compose (summary from the issue)
- [Serverless Nest.js Micro-Services and Integrations without HTTP](https://medium.com/capmo-stories/serverless-nest-js-micro-services-integrations-without-http-42f453236b39) — Sebastian Schlecht runs NestJS services serverless without starting an HTTP server (summary from the issue)
- [A Basic Introduction to Server Sent Events](https://iabhishek.dev/post/an-intro-to-server-sent-events) — An introduction to server-sent events for pushing one-way real-time updates to clients (summary from the issue)
- [Creating a CRUD API with Node, Sequelize, Postgres and Docker](https://francescociulla.com/crud-api-using-node-sequelize-postgres-and-docker) — Francesco Ciulla builds a CRUD API on Sequelize and Postgres, run with Docker (summary from the issue)
- [User-Friendly Logging with TypeScript and Node](https://medium.com/swlh/writing-user-friendly-logging-with-typescript-and-node-js-6af6b3a5d2ab) — Nuno Brites shows how to write more readable logs with text styling and emoji (summary from the issue)

### Code and tools

- [Backslide: A CLI Tool for Making HTML Presentations with Remark.js](https://github.com/sinedied/backslide) — Builds Markdown and Sass slide decks with live preview and PDF export (summary from the issue)
- [ow: Function Argument Validation for Humans](https://github.com/sindresorhus/ow) — A fluent API for validating function arguments with readable errors (summary from the issue)
- [Trio: Simple Static Site Generation](https://gettriossg.com/) — A nearly zero-config static site generator that uses decorated HTML instead of templates and caches for fast incremental builds (summary from the issue)
- [Keystone: A Node CMS and Webapp Framework](https://keystonejs.com/) — Site for KeystoneJS, a headless CMS built on GraphQL and React (summary from the issue)
- [qs: A Query String Parser with Nesting Support](https://github.com/ljharb/qs) — Parses and stringifies URL query strings, including nested objects and arrays (summary from the issue)
- [Turf.js: Geospatial Analysis for Browsers and Node.js](http://turfjs.org/) — Modular spatial analysis library working on GeoJSON, including data classification (summary from the issue)
- [CodeceptJS: 'Supercharged' End-to-End Testing Framework for Node](https://github.com/codeceptjs/CodeceptJS) — Repo for an end-to-end testing framework for Node (summary from the issue)
- [Aedes: A Barebone MQTT Broker That Can Run on any Stream Server](https://github.com/moscajs/aedes) — A minimal MQTT broker from Matteo Collina and contributors that runs over any stream server (summary from the issue)

## Packages and tools

- [Amplication](https://github.com/amplication/amplication) — Generates Node servers and React admin clients from data models. · area: web-frameworks
- [TypeScript](https://devblogs.microsoft.com/typescript/announcing-typescript-4-2-beta/) — Typed JavaScript; 4.2 beta with tuple rest elements and alias preservation. · area: build-tooling
- [NestJS](https://www.npmjs.com/package/@nestjs/core) — Server framework run serverless without HTTP in one tutorial. · area: web-frameworks
- [sequelize](https://www.npmjs.com/package/sequelize) — SQL ORM used in the CRUD API tutorial. · area: databases-orms
- [backslide](https://github.com/sinedied/backslide) — CLI for HTML presentations with Remark.js. · area: cli-terminal
- [ow](https://github.com/sindresorhus/ow) — Function argument validation. · area: data-validation
- [Trio](https://gettriossg.com/) — Static site generator using decorated HTML. · area: build-tooling
- [KeystoneJS](https://github.com/keystonejs/keystone) — Headless CMS on GraphQL and React. · area: web-frameworks
- [qs](https://github.com/ljharb/qs) — Query string parser with nesting. · area: http-networking
- [Turf.js](https://github.com/Turfjs/turf) — Geospatial analysis for Node and browsers. · area: utilities
- [CodeceptJS](https://github.com/codeceptjs/CodeceptJS) — End-to-end testing framework. · area: testing
- [aedes](https://github.com/moscajs/aedes) — Barebone MQTT broker. · area: messaging-queues

## Worth learning next

- Multi-stage Docker builds for a Node service, running as a non-root user and handling SIGTERM correctly.
- Migrating a CommonJS package or service to ESM, including dual-package pitfalls.
- MQTT basics and when a broker like Aedes fits versus Kafka.

## Source

- Issue on the web: https://nodeweekly.com/issues/371
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17701ef472395d50)
