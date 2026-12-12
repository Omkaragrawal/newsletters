---
title: "Node Weekly #346: Fastify 3.0, Puppeteer 5.0, and a new way to find user avatars"
source: "Node Weekly"
date: 2020-07-09
topic: nodejs
tags: [node-weekly, fastify, puppeteer, npm, profiling]
link: "https://nodeweekly.com/issues/346"
gmail_thread: "17334750d89c8692"
---

## Summary

Fastify 3.0 ships with breaking changes and much better TypeScript support, and Puppeteer 5.0 continues its move to being environment agnostic. The issue also has a pair of npm guides from Tierney Cyren (npm tricks and `.npmrc` setup), a note that Node runs on Apple's new chips, and tools such as Clinic.js, unavatar, Vercel's Node File Trace and Tedious 9.0.

## Key takeaways

- Fastify v3.0.0 is a major release: expect breaking changes, with improved TypeScript types.
- Puppeteer 5.0 has breaking changes as it decouples from a single browser environment.
- npm 6.14.6 is a small bug-fix release; `.npmrc` can hold per-project and global defaults to simplify setup.
- Clinic.js profiles a running app and suggests fixes; Node File Trace works out which files an app needs at runtime, useful for slim deploys.
- unavatar fetches a user's avatar from several social providers given a username or email, and can be self-hosted.

## Links

- [Fastify 3.0: A Fast 'Low-Overhead' Web Framework for Node](https://medium.com/@fastifyjs/fastify-v3-released-da4601d79a5) — Release post for Fastify v3 with its breaking changes, new features and stronger TypeScript support. (summary from the issue)
- [11 Simple npm Tricks That Will Knock Your Wombat Socks Off](https://node.dev/post/11-simple-npm-tricks-that-will-knock-your-wombat-socks-off) — Tierney Cyren's practical npm CLI tips. (summary from the issue)
- [Puppeteer 5.0 Released](https://github.com/puppeteer/puppeteer/releases/tag/v5.0.0) — Release notes for the headless Chrome library's v5, with breaking changes and ongoing work to be environment agnostic. (summary from the issue)
- [npm 6.14.6 released](https://blog.npmjs.org/post/623005026092253184/release-6146) — A minor bug-fix release of the npm CLI. (summary from the issue)
- [Node works on Apple's own chips](https://twitter.com/evanhlucas/status/1279194334886268931) — A post showing Node running on Apple's new silicon. (summary from the issue)
- [Deno Weekly](https://denoweekly.com/issues/9) — Issue of the companion newsletter about the Deno runtime. (summary from the issue)

### Articles, Opinions & Tutorials

- [Building Serverless GraphQL API in Node.js with Express and Netlify](https://css-tricks.com/building-serverless-graphql-api-in-node-with-express-and-netlify/) — Beginner tutorial on a low-maintenance serverless GraphQL API using Express and Netlify Functions. (summary from the issue)
- [Configuring Your .npmrc for an Optimal Node Environment](https://node.dev/post/configuring-your-npmrc-for-an-optimal-node-js-environment) — Guide to npm's config file and the settings worth setting. (summary from the issue)
- [How to Use Node, a Raspberry Pi, and an LCD Screen to Monitor the Weather](https://www.freecodecamp.org/news/monitor-the-weather-with-node-and-raspberry-pi/) — Hardware project building a weather display with Node on a Raspberry Pi. (summary from the issue)

### Tools, Resources and Libraries

- [Clinic.js](https://clinicjs.org/) — NearForm's open source profiling suite that collects metrics from a running app and recommends fixes. (summary from the issue)
- [Financial](https://github.com/lmammino/financial#readme) — Zero-dependency library for future values, repayments and interest rates, usable in Node, Deno and browsers. (summary from the issue)
- [HighwayHash for Node](https://github.com/lovell/highwayhash) — Node binding for Google's fast, portable keyed hash function. (summary from the issue)
- [unavatar](https://unavatar.now.sh/) — Service that finds a user's avatar across social providers from a username or email; open source and self-hostable. (summary from the issue)
- [Node File Trace](https://github.com/vercel/node-file-trace) — Vercel's tool that traces which files an app needs at runtime. (summary from the issue)
- [Tedious 9.0](https://github.com/tediousjs/tedious) — TDS protocol module for connecting to Microsoft SQL Server, now at 9.0. (summary from the issue)
- [Google Cloud Bigtable Node client v3.0](https://github.com/googleapis/nodejs-bigtable) — Version 3.0 of Google's client for its managed NoSQL database. (summary from the issue)

### ICYMI

- [Gluegun](https://github.com/infinitered/gluegun) — Toolkit of libraries for building Node-powered CLIs. (summary from the issue)
- [Building a music manager with Nuxt.js and Express](https://www.smashingmagazine.com/2020/02/music-manager-nuxtjs-expressjs/) — Smashing Magazine walkthrough of a music manager app. (summary from the issue)
- [Embracing Node.js streams](https://www.youtube.com/watch?v=FgRMr2pezks) — Luciano Mammino's 50-minute talk on why and how to use streams. (summary from the issue)
- [Live debugging Node.js apps at the command line](https://medium.com/the-node-js-collection/live-debugging-node-js-apps-at-the-command-line-cd5b58f883e1) — Guide to debugging with `node inspect` in the terminal. (summary from the issue)
- [Stripe Payment Intents API with Node](https://codenebula.io/node.js/stripe/sca/2020/03/03/how-to-use-stripes-new-payment-intents-api-with-node-js-to-create-subscriptions-with-built-in-sca/) — Tutorial on SCA-compliant subscriptions with Stripe's Payment Intents API. (summary from the issue)

## Packages and tools

- [fastify](https://www.npmjs.com/package/fastify) — Low-overhead web framework; 3.0 brings breaking changes and better TypeScript support. · area: web-frameworks
- [puppeteer](https://github.com/puppeteer/puppeteer) — Headless Chrome control library; 5.0 has breaking changes. · area: testing
- [npm](https://www.npmjs.com/package/npm) — Package manager; 6.14.6 bug-fix release. · area: build-tooling
- [Express](https://www.npmjs.com/package/express) — Web framework used for the serverless GraphQL tutorial. · area: web-frameworks
- [Clinic.js](https://clinicjs.org/) — Performance profiling suite for Node. · area: observability
- [financial](https://github.com/lmammino/financial) — Zero-dependency financial calculations. · area: utilities
- [highwayhash](https://github.com/lovell/highwayhash) — Node binding for Google's HighwayHash. · area: security
- [unavatar](https://unavatar.now.sh/) — Avatar lookup service across social providers. · area: utilities
- [node-file-trace](https://github.com/vercel/node-file-trace) — Dependency tracing for runtime files. · area: build-tooling
- [tedious](https://github.com/tediousjs/tedious) — SQL Server TDS driver; 9.0 released. · area: databases-orms
- [@google-cloud/bigtable](https://github.com/googleapis/nodejs-bigtable) — Cloud Bigtable client; v3.0 released. · area: databases-orms
- [gluegun](https://github.com/infinitered/gluegun) — CLI-building toolkit. · area: cli-terminal
- [nuxt](https://www.npmjs.com/package/nuxt) — Vue framework used in the music manager tutorial. · area: frontend-ui
- [stripe](https://www.npmjs.com/package/stripe) — Stripe's Node library, used with the Payment Intents API for SCA-ready subscriptions. · area: utilities

## Worth learning next

- Fastify's plugin and encapsulation model, and what changed in v3.
- Profiling event loop delay and memory with Clinic.js doctor, flame and bubbleprof.
- npm configuration via `.npmrc` scopes and registries.

## Source

- Issue on the web: https://nodeweekly.com/issues/346
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17334750d89c8692)
