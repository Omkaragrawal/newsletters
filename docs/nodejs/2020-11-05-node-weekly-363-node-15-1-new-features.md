---
title: "Node Weekly #363: ❇️ Node 15.1 with the new features"
source: "Node Weekly"
date: 2020-11-05
topic: nodejs
tags: [node-weekly, nodejs-releases, deno, security, postgres]
link: "https://nodeweekly.com/issues/363"
gmail_thread: "175993a4816b1876"
---

## Summary

Node 15.1.0 adds the experimental diagnostics_channel module, a child process spawn event and more diagnostics features. The New Stack looks at how Node is responding to Deno, and AdminBro 3.3 is its biggest release of the year. Tutorials cover clickjacking defences, GraphQL with Next.js API routes and alternative npm clients, and tools include the Mammoth Postgres query builder, Denoify, http-terminator and AWS SAM 1.7.

## Key takeaways

- Node 15.1.0 adds experimental `diagnostics_channel`, a `spawn` event on child processes, DNS local address settings, V8 coverage control, Worker event loop monitoring and heap snapshots before OOM.
- Node is adopting ideas popularised by Deno, with TSC input explaining the project's response.
- Defend against clickjacking with frame-ancestors CSP or X-Frame-Options headers, which Express apps can set via middleware.
- `server.close()` alone doesn't close idle keep-alive sockets; http-terminator tracks connections for graceful shutdown.
- Mammoth 1.0 is a type-safe Postgres query builder for TypeScript; AWS SAM 1.7 runs HTTP APIs locally.

## Links

- [Node v15.1.0 (Current) Released](https://nodejs.org/en/blog/release/v15.1.0/) — Release notes for diagnostics_channel, the spawn event and other diagnostic additions. (summary from the issue)
- [How Node.js is Addressing the Challenge of Ryan Dahl's Deno](https://thenewstack.io/how-node-js-is-addressing-the-challenge-of-ryan-dahls-deno/) — The New Stack on Node's response to Deno, with comments from Bethany Griggs. (summary from the issue)
- [AdminBro 3.3: A Popular Node + React Admin Panel](https://itnext.io/popular-node-js-react-admin-panel-adminbro-just-got-version-3-3-the-biggest-release-this-year-ced0a90e3431) — Announcement of AdminBro 3.3, its biggest release of the year. (summary from the issue)

### Tutorials

- [Clickjacking Attacks and How to Prevent Them](https://auth0.com/blog/preventing-clickjacking-attacks/) — Client- and server-side clickjacking defences, including for Express apps. (summary from the issue)
- [How To Build a GraphQL Server Using Next.js API Routes](https://www.smashingmagazine.com/2020/10/graphql-server-next-javascript-api-routes/) — Step-by-step GraphQL server on Next.js API routes using the GitHub API. (summary from the issue)
- [How to Build a Contact Form with React and AWS Amplify](https://www.youtube.com/watch?v=cJUtkerwIQM) — 16-minute video building a contact form. (summary from the issue)
- [NPM Clients Aiming to Be Better Than The Original](https://blog.bitsrc.io/npm-clients-that-are-better-than-the-original-cd54ed0f5fe7) — Survey of alternative npm clients and what they fix. (summary from the issue)
- [Writing and Organizing Cypress Test Setups with cypress-routines](https://maxschmitt.me/posts/cypress-routines/) — A small Cypress plugin for organising test setup code. (summary from the issue)
- [Getting Started with Eleventy in 11 Minutes](https://dev.to/loige/getting-started-with-eleventy-in-11-minutes-496j) — Quick introduction to the Eleventy static site generator. (summary from the issue)

### Code and Tools

- [Mammoth 1.0: A New TypeScript Postgres Query Builder](https://nullbyt.es/a-new-typescript-postgres-query-builder/) — A type-safe, no-batteries-included query builder for Postgres. (summary from the issue)
- [Denoify](https://github.com/garronej/denoify) — Converts a Node or web TypeScript codebase into a Deno module; v0.6 released. (summary from the issue)
- [http-terminator](https://github.com/gajus/http-terminator) — Tracks open connections to shut down HTTP(S) servers gracefully. (summary from the issue)
- [node-sendmail](https://github.com/guileen/node-sendmail) — Sends mail directly to destination SMTP servers without a relay, with deliverability trade-offs. (summary from the issue)
- [AWS SAM 1.7 Released](https://github.com/aws/aws-sam-cli/releases/tag/v1.7.0) — SAM CLI can now run HTTP APIs locally. (summary from the issue)
- [NodeBB 1.15.0](https://github.com/NodeBB/NodeBB) — New release of the Node-based forum platform. (summary from the issue)
- [Protocore](https://github.com/ethanent/protocore) — Define and deploy performant binary protocol structures in Node. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 15.1.0 adds diagnostics_channel and spawn events. · area: runtime
- [admin-bro](https://www.npmjs.com/package/admin-bro) — Node and React admin panel; 3.3 released. · area: web-frameworks
- [next](https://www.npmjs.com/package/next) — React framework used for a GraphQL server on API routes. · area: frontend-ui
- [cypress-routines](https://maxschmitt.me/posts/cypress-routines/) — Cypress plugin for test setups. · area: testing
- [@11ty/eleventy](https://www.npmjs.com/package/@11ty/eleventy) — Static site generator. · area: frontend-ui
- [mammoth](https://nullbyt.es/a-new-typescript-postgres-query-builder/) — TypeScript Postgres query builder; 1.0 released. · area: databases-orms
- [denoify](https://github.com/garronej/denoify) — Port npm modules to Deno; v0.6. · area: build-tooling
- [http-terminator](https://github.com/gajus/http-terminator) — Graceful HTTP server shutdown. · area: http-networking
- [sendmail](https://github.com/guileen/node-sendmail) — Relay-free mail sending. · area: utilities
- [aws-sam-cli](https://github.com/aws/aws-sam-cli) — Serverless app CLI; 1.7 runs HTTP APIs locally. · area: devops-infra
- [NodeBB](https://github.com/NodeBB/NodeBB) — Forum software; 1.15.0 released. · area: utilities
- [protocore](https://github.com/ethanent/protocore) — Binary protocol structures. · area: utilities

## Worth learning next

- diagnostics_channel for publishing library-level telemetry without hard dependencies.
- Security headers for Express (CSP frame-ancestors, HSTS) via helmet.

## Source

- Issue on the web: https://nodeweekly.com/issues/363
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/175993a4816b1876)
