---
title: "Node Weekly #378: Faster deployment of Node.js serverless functions"
source: "Node Weekly"
date: 2021-03-04
topic: nodejs
tags: [node-weekly, serverless, aws-lambda, nodejs-releases, job-scheduling]
link: "https://nodeweekly.com/issues/378"
gmail_thread: "177fdfa5b9b84df8"
---

## Summary

Serverless UI is a zero-config CLI that deploys Netlify-style functions to AWS Lambda and API Gateway through the AWS CDK, and Node 15.11.0 marks source maps as stable. The issue also flags that `fs.promises.readFile` is around 40% slower than `fs.readFile`, notes Deno 1.8's experimental WebGPU, and in a quiet week adds a Q&A with the creator of easy-soap-request alongside tools such as Agenda 4.1 and Chevrotain 8.

## Key takeaways

- Node 15.11.0 makes source map support (`--enable-source-maps`) stable rather than experimental.
- `fs.promises.readFile` was measured around 40% slower than callback `fs.readFile`; it matters for heavy file I/O and libraries.
- Serverless UI deploys functions to Lambda and API Gateway with no config by using AWS CDK under the hood; Architect is another option.
- Unzipper streams large zip files from S3 inside Lambda without loading them into memory.
- Agenda 4.1 is a MongoDB-backed scheduler with rate limiting, pause/resume and repeatable jobs, with Agendash as a dashboard.
- array-union 3.0 went pure ESM as part of Sindre Sorhus's migration.

## Links

- [Serverless UI: A Command-Line Tool for Deploying Serverless Apps to AWS](https://github.com/JakePartusch/serverlessui) — A zero-config CLI that deploys Netlify-style functions to Lambda and API Gateway using AWS CDK (summary from the issue)
- [Architect quickstart](https://arc.codes/docs/en/guides/get-started/quickstart) — Getting-started guide for Architect, another way to deploy serverless apps to AWS (summary from the issue)
- [Node v15.11.0 (Current) Released](https://nodejs.org/en/blog/release/v15.11.0/) — Minor release in which source maps are now considered stable (summary from the issue)
- [PR: mark source maps stable](https://github.com/nodejs/node/pull/37362) — The change that promoted source map support out of experimental status (summary from the issue)
- [PSA: `fs.promises.readFile` is 40% Slower Than `fs.readFile`](https://github.com/nodejs/node/issues/37583) — A Node issue documenting the performance gap between the promise and callback file APIs (summary from the issue)
- [Deno 1.8 Released](https://deno.land/posts/v1.8) — Deno 1.8 adds experimental WebGPU support among other changes (summary from the issue)

### Tutorials and stories

- [Building a Discord Bot Using Discord.js](https://www.smashingmagazine.com/2021/02/building-discord-bot-discordjs/) — Builds a joke-posting Discord bot with Discord.js (summary from the issue)
- [Computerphile Covers Node.js](https://www.youtube.com/watch?v=whwa7ua_RbA) — An accessible video placing Node.js in the wider computing landscape (summary from the issue)
- [Unzip Large Files in AWS S3 using Lambda and Node.js](https://dev.to/nerychucuy/unzip-large-files-in-aws-using-lambda-and-node-js-cpp) — Uses the streaming Unzipper package to decompress large S3 objects with low memory use (summary from the issue)
- [Securing Node Services using Client Authenticated TLS with CATKeys](https://itnext.io/securing-node-services-using-client-authenticated-tls-with-catkeys-938709726fbc) — Mutual TLS between Node services using the CATKeys tool (summary from the issue)

### Code and tools

- [Agenda 4.1: Lightweight Job Scheduling for Node](https://github.com/agenda/agenda) — MongoDB-backed job scheduler with rate limiting, pause/resume and repeatable jobs (summary from the issue)
- [Agendash](https://github.com/agenda/agendash) — Optional web dashboard for Agenda jobs (summary from the issue)
- [array-union 3.0: Create An Array of Unique Values, In Order, From Input Arrays](https://github.com/sindresorhus/array-union) — A small utility that is now pure ESM (summary from the issue)
- [Pure ESM package migration notes](https://gist.github.com/sindresorhus/a39789f98801d908bbc7ff3ecc99d99c) — Sindre Sorhus's guidance for consumers of the pure-ESM packages (summary from the issue)
- [Chevrotain 8.0: A Parser Building Toolkit](https://chevrotain.io/docs/) — Toolkit for building parsers that produce an AST, with a tutorial for an SQL-like language (summary from the issue)
- [walk-back 5.0: Walk Up The Directory Tree Until a Specified Path/File is Found](https://github.com/75lb/walk-back) — Searches upward through parent directories for a given file or path (summary from the issue)
- [haxec 2.0: Wrap `spawn()` or `exec()` with Before/After Handlers](https://github.com/grantila/haxec) — Runs before and after hooks around spawned Node programs (summary from the issue)
- [address-rfc2822: RFC 2822 & 5322 (Header) Email Address Parser](https://www.npmjs.com/package/address-rfc2822) — Parses addresses in RFC 2822/5322 header format (summary from the issue)

### Q&A

- [easy-soap-request (Q&A with Caleb Lemoine)](https://github.com/circa10a/easy-soap-request/) — The creator of easy-soap-request talks about why the library was built and where SOAP is still used (summary from the issue)

## Packages and tools

- [serverlessui](https://github.com/JakePartusch/serverlessui) — Zero-config CLI deploying functions to AWS via CDK. · area: devops-infra
- [Architect](https://arc.codes/docs/en/guides/get-started/quickstart) — Serverless framework for AWS. · area: devops-infra
- [Node.js](https://nodejs.org/) — Runtime; 15.11.0 makes source maps stable. · area: runtime
- [Deno](https://deno.land/posts/v1.8) — Runtime; 1.8 adds experimental WebGPU. · area: runtime
- [discord.js](https://www.npmjs.com/package/discord.js) — Discord API library used for the bot tutorial. · area: utilities
- [unzipper](https://www.npmjs.com/package/unzipper) — Streaming unzip for large files. · area: utilities
- [agenda](https://github.com/agenda/agenda) — MongoDB-backed job scheduler; 4.1 released. · area: messaging-queues
- [agendash](https://github.com/agenda/agendash) — Dashboard for Agenda. · area: observability
- [array-union](https://github.com/sindresorhus/array-union) — Unique array union; 3.0 pure ESM. · area: utilities
- [chevrotain](https://chevrotain.io/docs/) — Parser building toolkit; 8.0 released. · area: build-tooling
- [walk-back](https://github.com/75lb/walk-back) — Walk up directories to find a file; 5.0 released. · area: utilities
- [haxec](https://github.com/grantila/haxec) — Before/after handlers around spawn and exec; 2.0 released. · area: cli-terminal
- [address-rfc2822](https://www.npmjs.com/package/address-rfc2822) — RFC 2822/5322 email address parser. · area: data-validation
- [easy-soap-request](https://github.com/circa10a/easy-soap-request/) — Simple SOAP requests from Node. · area: http-networking

## Worth learning next

- Mutual TLS between internal Node services and how certificates are rotated.
- Stream processing of large S3 objects in Lambda without hitting memory limits.
- Source maps in production Node for readable stack traces from TypeScript builds.

## Source

- Issue on the web: https://nodeweekly.com/issues/378
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/177fdfa5b9b84df8)
