---
title: "Node Weekly #446: Node 18.6 and custom ESM loaders"
source: "Node Weekly"
date: 2022-07-14
topic: nodejs
tags: [node-weekly, nodejs-releases, esm, nestjs, aws-lambda]
link: "https://nodeweekly.com/issues/446"
gmail_thread: "181fdc681d8bdf10"
---

## Summary

Node 18.6 lands with the ability to chain multiple custom ESM loaders, and the lead article explains what loaders are and how they hook into module resolution and loading. NestJS 9 is out with a REPL, a configurable module builder and durable providers, and the issue also covers building a GraphQL server, trimming Lambda cold starts by bundling dependencies, Node-RED 3.0 and a long list of quick releases.

## Key takeaways

- Node 18.6.0 lets you chain several custom ESM loaders; it also adds diagnostics_channel support for http and startup snapshot hooks.
- Custom ESM loaders hook resolve and load steps, so you can transpile, mock or redirect imports without a bundler.
- NestJS 9 adds a REPL for poking at the app's dependency graph, a ConfigurableModuleBuilder and durable (tenant-scoped) providers.
- Bundling and tree-shaking dependencies for AWS Lambda shrinks the package and cuts Node cold-start time.
- Node-RED 3.0 requires Node 14 or newer.
- Quick releases include ioredis 5.2, Undici 5.7, Fastify 4.2.1, pkg 5.8, Tedious 15.0 and npm 8.14.

## Links

### Top stories

- [Custom ESM Loaders: Who, What, When, Where, Why, How?](https://dev.to/jakobjingleheimer/custom-esm-loaders-who-what-when-where-why-how-4i1o) — Explains what custom ESM loaders are and how they take control of module loading, with examples, noting that Node 18.6 can chain several of them. (summary from the issue)
- [NestJS v9 Released](https://trilon.io/blog/nestjs-9-is-now-available) — Announces Nest 9, adding a REPL, a configurable module builder and durable providers to the TypeScript server framework. (summary from the issue)
- [Node v18.6.0 (Current) Released](https://nodejs.org/en/blog/release/v18.6.0/) — Release notes whose headline is chained ESM loaders, plus diagnostics channel support for http and startup snapshot hooks. (summary from the issue)

### Articles

- [How To Set Up a GraphQL API Server in Node](https://www.taniarascia.com/graphql-server-node/) — Tania Rascia's practical walkthrough of building a GraphQL API server in Node. (summary from the issue)
- [Optimizing Node.js Dependencies in AWS Lambda](https://aws.amazon.com/blogs/compute/optimizing-node-js-dependencies-in-aws-lambda/) — AWS shows how bundling dependencies can cut cold-start times for Node Lambda functions. (summary from the issue)
- [Building a Simple Microservice with Node.js](https://www.youtube.com/watch?v=t7T3zfWd5aI) — A 24-minute video by Ashley Davis on building a basic microservice in Node. (summary from the issue)

### Code and tools

- [Node-RED 3.0 Released](https://nodered.org/blog/2022/07/14/version-3-0-released) — The low-code IoT programming environment's 3.0 release, which needs Node 14+ and brings UI and developer-experience improvements. (summary from the issue)
- [AdminJS 6.0](https://adminjs.co/) — An automatic admin panel you can add to an existing app and connect to an ODM or ORM. (summary from the issue)
- [AdminJS GitHub repo](https://github.com/SoftwareBrothers/adminjs) — Source code for AdminJS. (summary from the issue)
- [bundlejs](https://bundlejs.com/) — An online tool that bundles, minifies and compresses npm packages to show their real size. (summary from the issue)
- [Bundlephobia](https://bundlephobia.com/) — The better-known package size checker that bundlejs is compared with. (summary from the issue)
- [Mark Erikson on bundlejs](https://twitter.com/acemarke/status/1545172848842522626) — A post praising bundlejs as a size checker. (summary from the issue)
- [Deprank](https://github.com/codemix/deprank) — Runs PageRank over a codebase's dependency graph to rank its most important files. (summary from the issue)
- [PageRank](https://en.wikipedia.org/wiki/PageRank) — Background on the link-ranking algorithm Deprank uses. (summary from the issue)
- [Hagana](https://github.com/yaakov123/hagana) — Adds runtime protection to Node apps against supply chain attacks. (summary from the issue)
- [node-cache-manager-sqlite](https://github.com/maxpert/node-cache-manager-sqlite) — A SQLite-backed store for the node-cache-manager caching library. (summary from the issue)

### Quick releases

- [ioredis 5.2](https://github.com/luin/ioredis) — A performance-focused, full-featured Redis client. (summary from the issue)
- [oclif 3.1](https://github.com/oclif/oclif) — A framework for building CLI tools in Node. (summary from the issue)
- [pkg 5.8](https://github.com/vercel/pkg) — Packages a Node app into a single executable. (summary from the issue)
- [Undici 5.7](https://github.com/nodejs/undici) — A from-scratch HTTP/1.1 client for Node. (summary from the issue)
- [Tedious 15.0](https://github.com/tediousjs/tedious) — A TDS driver for connecting to Microsoft SQL Server. (summary from the issue)
- [Strapi 4.2.3](https://github.com/strapi/strapi) — A Node headless CMS. (summary from the issue)
- [Fastify 4.2.1](https://github.com/fastify/fastify) — A low-overhead web framework. (summary from the issue)
- [npm 8.14](https://github.com/npm/cli/releases/tag/v8.14.0) — A new npm CLI release. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 18.6.0 adds chained ESM loaders, http diagnostics channels and startup snapshot hooks. · area: runtime
- [NestJS](https://trilon.io/blog/nestjs-9-is-now-available) — TypeScript server framework; v9 adds a REPL, ConfigurableModuleBuilder and durable providers. · area: web-frameworks
- [Node-RED](https://nodered.org/) — Low-code flow-based IoT programming tool; 3.0 needs Node 14+. · area: utilities
- [AdminJS](https://github.com/SoftwareBrothers/adminjs) — Auto-generated admin panel for Node apps; 6.0 released. · area: web-frameworks
- [bundlejs](https://bundlejs.com/) — Online npm bundle size checker. · area: build-tooling
- [Bundlephobia](https://bundlephobia.com/) — Online package size checker. · area: build-tooling
- [deprank](https://github.com/codemix/deprank) — Ranks files in a codebase by PageRank over the dependency graph. · area: utilities
- [hagana](https://github.com/yaakov123/hagana) — Runtime protection for Node apps against supply chain attacks. · area: security
- [node-cache-manager-sqlite](https://github.com/maxpert/node-cache-manager-sqlite) — SQLite store for node-cache-manager. · area: databases-orms
- [ioredis](https://github.com/luin/ioredis) — Redis client; 5.2 released. · area: databases-orms
- [oclif](https://github.com/oclif/oclif) — CLI framework; 3.1 released. · area: cli-terminal
- [pkg](https://github.com/vercel/pkg) — Packages Node apps into executables; 5.8 released. · area: build-tooling
- [undici](https://github.com/nodejs/undici) — HTTP/1.1 client for Node; 5.7 released. · area: http-networking
- [tedious](https://github.com/tediousjs/tedious) — Microsoft SQL Server TDS driver; 15.0 released. · area: databases-orms
- [strapi](https://github.com/strapi/strapi) — Headless CMS; 4.2.3 released. · area: web-frameworks
- [fastify](https://github.com/fastify/fastify) — Web framework; 4.2.1 released. · area: web-frameworks
- [npm](https://github.com/npm/cli) — Package manager CLI; 8.14 released. · area: build-tooling

## Worth learning next

- Writing a custom ESM loader (resolve and load hooks) for TypeScript or test mocking.
- Bundling Lambda functions with esbuild to measure the cold-start difference.

## Source

- Issue on the web: https://nodeweekly.com/issues/446
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/181fdc681d8bdf10)
