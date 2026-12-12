---
title: "Node Weekly #469: Comparing Node.js job schedulers"
source: "Node Weekly"
date: 2023-01-12
topic: nodejs
tags: [node-weekly, nodejs-releases, job-scheduler, background-jobs, npm]
link: "https://nodeweekly.com/issues/469"
gmail_thread: "185a6cbbfeb802e5"
---

## Summary

This issue opens with NodeSource's look back at Node in 2022 and the Node 18.13.0 LTS release, which brings `File`, function mocking in `node:test` and removes the experimental warning from the Fetch API. The main feature compares job schedulers (Agenda, Bull, Bree, node-cron), with further reading on JSON5 for package.json, video rendering with FFmpeg, Directus vs Strapi and Prisma table naming. Tools include publint for checking published packages and Middy 4.1 for Lambda middleware.

## Key takeaways

- Node 18.13.0 LTS adds the `File` class, function mocking in `node:test` and drops the experimental warning on `fetch`.
- Node 16 reaches end of life in about eight months from this issue (September 2023); 18.13 is the suggested target.
- For in-process scheduling, Agenda (MongoDB), Bull (Redis), Bree (worker threads) and node-cron trade persistence against simplicity.
- publint checks whether a package's exports and fields will resolve correctly across Node, bundlers and browsers before you publish.
- Middy 4.1 adds middleware that loads config from AppSync, S3 and DynamoDB for Lambda handlers.
- Releases: node-mysql2 3.0, ws 8.12, pg-boss 8.3, Nock 13.3, Commander.js 9.5 and file-type 18.1.

## Links

- [A (Final) Node.js Retrospective for 2022](https://nodesource.com/blog/Nodejs-Retro-2022) — NodeSource's review of Node's 2022, including its top spot among web technologies in the Stack Overflow survey. (summary from the issue)
- [Node v18.13.0 (LTS) Released](https://nodejs.org/en/blog/release/v18.13.0/) — LTS release adding `File`, mocking in `node:test`, shared-dependency support and removing the experimental warning from Fetch. (summary from the issue)
- [A Comparison of Node.js Job Schedulers](https://deadsimplechat.com/blog/best-nodejs-schedulers/) — Compares Agenda, Bull, Bree and node-cron for running functions on a schedule without an external service. (summary from the issue)

### In brief

- [Evert Pot on JSON5](https://evertpot.com/json5/) — Evert Pot explains why he writes package files in JSON5 and argues npm should adopt it. (summary from the issue)
- [Node v19.4.0 (Current)](https://nodejs.org/en/blog/release/v19.4.0/) — A mostly bug-fix release on the Current line. (summary from the issue)
- [Node.js 16 End of Life notice](https://nodejs.org/ar/blog/announcements/nodejs16-eol/) — Announcement that Node 16 support ends early, giving users about eight months to upgrade. (summary from the issue)
- [2022 JavaScript Rising Stars](https://risingstars.js.org/2022/en) — The yearly ranking of the JavaScript projects that gained the most GitHub stars in 2022. (summary from the issue)

### Articles

- [Video Rendering with Node.js and FFmpeg](https://creatomate.com/blog/video-rendering-with-nodejs-and-ffmpeg) — Casper Kloppenburg renders frames one by one and stitches them into a video with FFmpeg, using few dependencies. (summary from the issue)
- [Remotion](https://www.remotion.dev/) — A React-based approach to making videos programmatically, mentioned as an alternative. (summary from the issue)
- [Directus vs Strapi: Comparing Headless CMS Features](https://punits.dev/blog/directus-vs-strapi/) — Punit Sethi compares the two headless CMSes and argues Directus is more a data platform than a CMS. (summary from the issue)
- [Build a Serverless ChatGPT SMS Chatbot with OpenAI and Node](https://www.twilio.com/blog/sms-chatbot-openai-api-node) — Lizzie Siegle connects an OpenAI-powered chatbot to SMS with Twilio serverless functions. (summary from the issue)
- [How to Manually Set Table Names in Prisma (and Why You Should)](https://www.wking.dev/library/how-to-manually-set-table-names-in-prisma-and-why-you-should) — Will King shows how to override Prisma's default table names and why explicit names help. (summary from the issue)

### Code and tools

- [publint: Lint if a Package is Published Correctly](https://publint.dev/) — A linter that checks an npm package for packaging mistakes that break it in some environments. (summary from the issue)
- [publint rules](https://publint.dev/rules) — The list of checks publint runs. (summary from the issue)
- [Middy 4.1 release](https://github.com/middyjs/middy/releases/tag/4.1.0) — Release notes for the Lambda middleware engine, adding middleware that fetches config from AppSync, S3 and DynamoDB. (summary from the issue)

### Worth a look

- [active-win](https://github.com/sindresorhus/active-win) — Gets metadata about the active window on macOS, Windows and Linux. (summary from the issue)
- [dnt](https://github.com/denoland/dnt) — Deno's build tool that turns Deno code into an npm package. (summary from the issue)
- [js-bson](https://github.com/mongodb/js-bson) — MongoDB's BSON parser for Node and browsers. (summary from the issue)
- [Structura.js](https://giusepperaso.github.io/structura.js/) — A small TypeScript library for immutable state updated with mutable-looking code. (summary from the issue)
- [Markdoc](https://markdoc.dev/) — A Markdown-based framework for authoring documentation and content. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 18.13.0 LTS adds File, node:test mocking and no more experimental warning on fetch, and 19.4.0 is a bug-fix Current release. · area: runtime
- [agenda](https://www.npmjs.com/package/agenda) — MongoDB-backed job scheduler compared in the scheduler roundup. · area: messaging-queues
- [bull](https://www.npmjs.com/package/bull) — Redis-based job queue compared in the scheduler roundup. · area: messaging-queues
- [bree](https://www.npmjs.com/package/bree) — Job scheduler using worker threads, compared in the roundup. · area: messaging-queues
- [node-cron](https://www.npmjs.com/package/node-cron) — Cron-style task scheduler, compared in the roundup. · area: utilities
- [json5](https://www.npmjs.com/package/json5) — JSON superset with comments and trailing commas, proposed for package files. · area: utilities
- [Remotion](https://www.remotion.dev/) — Make videos programmatically with React. · area: frontend-ui
- [Directus](https://www.npmjs.com/package/directus) — Data platform and headless CMS on top of SQL databases. · area: databases-orms
- [@strapi/strapi](https://www.npmjs.com/package/@strapi/strapi) — Node-powered headless CMS. · area: web-frameworks
- [Prisma](https://www.npmjs.com/package/prisma) — ORM for Node and TypeScript; article covers mapping custom table names. · area: databases-orms
- [publint](https://publint.dev/) — Lints npm packages for publishing and exports mistakes. · area: build-tooling
- [Middy](https://github.com/middyjs/middy) — Middleware engine for AWS Lambda; 4.1 adds AppSync, S3 and DynamoDB config middleware. · area: devops-infra
- [Commander.js](https://github.com/tj/commander.js) — Library for building command-line interfaces; 9.5 released. · area: cli-terminal
- [node-mysql2](https://github.com/sidorares/node-mysql2) — Fast MySQL driver; 3.0 released. · area: databases-orms
- [exiftool-vendored.js](https://github.com/photostructure/exiftool-vendored.js) — Cross-platform Exif metadata access from Node; 19.0 released. · area: utilities
- [file-type](https://github.com/sindresorhus/file-type) — Detects file type from a Buffer, Uint8Array or ArrayBuffer; 18.1 released. · area: utilities
- [ws](https://github.com/websockets/ws) — WebSocket client and server; 8.12 released. · area: http-networking
- [pg-boss](https://github.com/timgit/pg-boss) — Job queue built on Postgres; 8.3 released. · area: messaging-queues
- [Nock](https://github.com/nock/nock) — HTTP server mocking and request expectations; 13.3 released. · area: testing
- [active-win](https://github.com/sindresorhus/active-win) — Reads metadata about the active OS window. · area: utilities
- [dnt](https://github.com/denoland/dnt) — Converts Deno modules to npm packages. · area: build-tooling
- [js-bson](https://github.com/mongodb/js-bson) — BSON parser and serializer. · area: databases-orms
- [Structura.js](https://giusepperaso.github.io/structura.js/) — Immutable state with mutable-style updates. · area: utilities
- [Markdoc](https://markdoc.dev/) — Markdown-based authoring framework. · area: frontend-ui

## Worth learning next

- Choosing between Redis-backed (BullMQ) and Postgres-backed (pg-boss) job queues for a Node backend.
- Node's built-in test runner and its mocking API as a Jest replacement.

## Source

- Issue on the web: https://nodeweekly.com/issues/469
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/185a6cbbfeb802e5)
