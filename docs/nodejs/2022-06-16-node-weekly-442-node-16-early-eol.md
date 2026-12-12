---
title: "Node Weekly #442: Node 16 to duck out early in September 2023"
source: "Node Weekly"
date: 2022-06-16
topic: nodejs
tags: [node-weekly, nodejs-lts, openssl, redis-streams, cli-tools]
link: "https://nodeweekly.com/issues/442"
gmail_thread: "1816cea5a0234575"
---

## Summary

Node.js 16's end of life moved seven months earlier, to September 2023, because OpenSSL 1.1.1 stops being supported then. zx 7.0 was rewritten in TypeScript with new helpers and a REPL, and Parabol explained how it scales GraphQL services horizontally with Redis streams and consumer groups. Strapi 4.2, ow 1.0, Mercurius 10 and Vercel's Node File Trace lead the tools.

## Key takeaways

- Node 16 now reaches end of life on September 11, 2023 instead of April 2024, because OpenSSL 1.1.1 goes out of support; plan upgrades to Node 18.
- zx 7.0 is rewritten in TypeScript and adds echo, within and an interactive REPL mode.
- Redis streams with consumer groups let several Node instances share work, which Parabol uses to scale GraphQL subscriptions.
- Heroku's new heroku-22 stack (Ubuntu 22.04) supports Node 14, 16 and 17; Fly.io, Render and Railway are suggested hosts for Node apps.
- Node File Trace (@vercel/nft) works out exactly which files an app needs, useful for slim deploys.
- ow 1.0 validates function arguments with a fluent API and is now pure ESM.

## Links

- [zx v7.0: Better Script Writing with Node.js](https://github.com/google/zx/releases/tag/7.0.0) — zx 7 is a TypeScript rewrite adding echo, within and a REPL mode. (summary from the issue)
- [Node.js 16 to Meet an Early Demise (in 2023)](https://nodejs.org/en/blog/announcements/nodejs16-eol/) — Node 16's EOL moves up seven months because OpenSSL 1.1.1 support ends in September 2023. (summary from the issue)
- [Scaling GraphQL with Redis Consumer Groups](https://www.parabol.co/blog/scaling-graphql-with-redis-consumer-groups/) — How a SaaS product scales Node services horizontally with Redis streams. (summary from the issue)
- [How to Scrape eBay Organic Results with Node](https://dev.to/serpapi/how-to-scrape-ebay-organic-results-with-nodejs-5h7m) — Scraping eBay search results with Node, using the Selector Gadget extension to find selectors. (summary from the issue)
- [NestJS + Postgres Local Development with Docker Compose](https://www.tomray.dev/nestjs-docker-compose-postgres) — Running NestJS and Postgres locally with Docker Compose. (summary from the issue)

### Quick bytes

- [Fly.io](https://fly.io/) — Developer-friendly platform suggested for getting a Node app online quickly. (summary from the issue)
- [Render](https://render.com/) — Alternative hosting platform for Node apps. (summary from the issue)
- [Railway](https://railway.app/) — Another hosting alternative mentioned. (summary from the issue)
- [Heroku-22 Stack](https://devcenter.heroku.com/articles/heroku-22-stack) — Heroku's Ubuntu 22.04 stack, supporting Node 14, 16 and 17 out of the box. (summary from the issue)

### Code & Tools

- [Strapi v4.2](https://strapi.io/blog/announcing-strapi-v4.2) — Release of the MIT-licensed Node headless CMS, which now has a plugin marketplace. (summary from the issue)
- [ow 1.0](https://sindresorhus.com/ow/) — Fluent API for validating function arguments with clear errors; now pure ESM. (summary from the issue)
- [ow on GitHub](https://github.com/sindresorhus/ow) — Source repository for ow. (summary from the issue)
- [Mercurius 10.0](https://github.com/mercurius-js/mercurius) — GraphQL servers and gateways on Fastify. (summary from the issue)
- [cat-names 3.1](https://github.com/sindresorhus/cat-names) — Package of popular cat names. (summary from the issue)
- [Node File Trace](https://github.com/vercel/nft) — Determines exactly which files a Node app needs to run. (summary from the issue)

### Brief releases

- [NodeBB 2.2](https://github.com/NodeBB/NodeBB/releases/tag/v2.2.0) — Release of the Node forum software. (summary from the issue)
- [ws 8.8](https://github.com/websockets/ws/releases/tag/8.8.0) — Release of the WebSocket client and server. (summary from the issue)
- [Jasmine 4.2](https://github.com/jasmine/jasmine/releases/tag/v4.2.0) — Release of the Jasmine test framework (the issue labels it 2.4, but the link is v4.2.0). (summary from the issue)
- [MikroORM 5.2](https://github.com/mikro-orm/mikro-orm/releases/tag/v5.2.0) — Release of the TypeScript Data Mapper ORM. (summary from the issue)
- [pnpm 7.2.1](https://github.com/pnpm/pnpm/releases/tag/v7.2.1) — Release of the fast, disk-efficient package manager. (summary from the issue)
- [nodejs-datastore 7.0](https://github.com/googleapis/nodejs-datastore) — Official Node client for Google Cloud Datastore. (summary from the issue)

## Packages and tools

- [zx](https://github.com/google/zx) — JavaScript shell scripting; 7.0 rewritten in TypeScript. · area: cli-terminal
- [Node.js](https://nodejs.org/) — Runtime; Node 16 EOL moved to September 2023. · area: runtime
- [@nestjs/core](https://www.npmjs.com/package/@nestjs/core) — NestJS framework in a Docker Compose setup. · area: web-frameworks
- [Fly.io](https://fly.io/) — App hosting platform. · area: devops-infra
- [Render](https://render.com/) — App hosting platform. · area: devops-infra
- [Railway](https://railway.app/) — App hosting platform. · area: devops-infra
- [Heroku-22](https://devcenter.heroku.com/articles/heroku-22-stack) — Heroku stack on Ubuntu 22.04. · area: devops-infra
- [strapi](https://strapi.io/blog/announcing-strapi-v4.2) — Headless CMS; 4.2 adds a plugin marketplace. · area: web-frameworks
- [ow](https://github.com/sindresorhus/ow) — Argument validation; 1.0 is pure ESM. · area: data-validation
- [mercurius](https://github.com/mercurius-js/mercurius) — GraphQL for Fastify; 10.0 released. · area: web-frameworks
- [cat-names](https://github.com/sindresorhus/cat-names) — Popular cat names; 3.1. · area: utilities
- [@vercel/nft](https://github.com/vercel/nft) — Node file tracing. · area: build-tooling
- [nodebb](https://github.com/NodeBB/NodeBB) — Forum software; 2.2 released. · area: web-frameworks
- [ws](https://github.com/websockets/ws) — WebSocket library; 8.8 released. · area: http-networking
- [jasmine](https://github.com/jasmine/jasmine) — Test framework; 4.2 released. · area: testing
- [@mikro-orm/core](https://github.com/mikro-orm/mikro-orm) — TypeScript ORM; 5.2 released. · area: databases-orms
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 7.2.1 released. · area: build-tooling
- [@google-cloud/datastore](https://github.com/googleapis/nodejs-datastore) — Google Cloud Datastore client; 7.0. · area: databases-orms

## Worth learning next

- Redis streams and consumer groups as a lightweight work queue between Node instances.
- Tracing deploy artifacts with @vercel/nft to shrink container images.

## Source

- Issue on the web: https://nodeweekly.com/issues/442
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1816cea5a0234575)
