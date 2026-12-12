---
title: "Node Weekly #542: Node can run TypeScript (sort of)"
source: "Node Weekly"
date: 2024-07-30
topic: nodejs
tags: [node-weekly, typescript, nodejs-releases, aws-lambda, docker, postgres]
link: "https://nodeweekly.com/issues/542"
gmail_thread: "191049046cd5189b"
---

## Summary

Node merged experimental support for stripping TypeScript types so it can run many `.ts` files directly, without any type checking, and Node 20.16.0 LTS backports `process.getBuiltinModule` and `Blob#bytes`. Deno benchmarks AWS Lambda cold starts across JavaScript runtimes, Docker tries generating Dockerfiles with ChatGPT, and an article shows Postgres row level security from Node. TypeScript 5.6 beta lands, along with tools for FFmpeg and Handbrake and a batch of package releases.

## Key takeaways

- Node's new TypeScript support transpiles by stripping types only; there is no type checking, and TypeScript-only features like enums need care.
- Node v20.16.0 LTS adds `process.getBuiltinModule()` and `Blob#bytes()`.
- After the v22.5.0 bug, the Node team tightened its release testing.
- In Deno's Lambda cold start benchmark Deno was fastest, but Node also did well.
- TypeScript 5.6 beta adds region-prioritized diagnostics in editors (VS Code first).
- node-mysql2 3.11 adds early support for MySQL 9's vector type.

## Links

- [Node.js Adds Experimental Support for TypeScript](https://socket.dev/blog/node-js-adds-experimental-support-for-typescript) — Socket on Node's merged feature that strips TypeScript types so Node can run TS directly, without type checking. (summary from the issue)
- [PR: TypeScript type stripping in Node](https://github.com/nodejs/node/pull/53725) — The pull request that added the experimental feature. (summary from the issue)
- [Matt Pocock on avoiding TS-only features](https://x.com/mattpocockuk/status/1816524433106043331) — Matt Pocock argues you should avoid experimental and TypeScript-only syntax given this change. (summary from the issue)
- [Node v20.16.0 (LTS) Released](https://nodejs.org/en/blog/release/v20.16.0) — A small LTS release adding `process.getBuiltinModule` and `Blob#bytes`. (summary from the issue)
- [Post mortem of the v22.5.0 issues](https://github.com/nodejs/node/pull/53934) — The PR discussion of last week's broken release, which led to better testing. (summary from the issue)
- [Node.js team livestreams](https://www.youtube.com/@nodejs-foundation/streams) — The Node team's livestreams, where the testing changes were discussed. (summary from the issue)
- [How to Create Dockerfiles with Generative AI](https://www.docker.com/blog/how-to-create-dockerfiles-with-genai/) — Docker Labs tries ChatGPT for writing Dockerfiles for Node projects. (summary from the issue)
- [Benchmarking AWS Lambda Cold Starts Across JavaScript Runtimes](https://deno.com/blog/aws-lambda-coldstart-benchmarks) — Deno's methodology and results for Deno, Node, Bun and AWS's managed Node runtime; Deno was fastest and Node did well. (summary from the issue)
- [Working with PostgreSQL's Row Level Security in Node.js](https://www.newline.co/@kristiandupont/row-level-security-in-nodejs--7691de55) — Kristian Dupont on using Postgres row level security from Node. (summary from the issue)
- [Highlights from Git 2.46](https://github.blog/open-source/git/highlights-from-git-2-46/) — GitHub's rundown of the new Git release. (summary from the issue)

### Code and tools

- [Announcing TypeScript 5.6 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-5-6-beta/) — First beta of TypeScript 5.6. (summary from the issue)
- [Region-prioritized diagnostics in editors](https://devblogs.microsoft.com/typescript/announcing-typescript-5-6-beta/#region-prioritized-diagnostics-in-editors) — The 5.6 feature that reports errors for the visible region first, in VS Code for now. (summary from the issue)
- [PythonMonkey](https://github.com/Distributive-Network/PythonMonkey) — Embeds Mozilla's SpiderMonkey in Python so you can run JavaScript, with Node-style CommonJS module support. (summary from the issue)
- [node-fluent-ffmpeg](https://github.com/fluent-ffmpeg/node-fluent-ffmpeg) — A fluent Node API over the FFmpeg command line. (summary from the issue)
- [Handbrake-JS 7.1](https://github.com/75lb/handbrake-js) — Control Handbrake video encoding and transcoding from Node. (summary from the issue)
- [Bun 1.1.21](https://bun.sh/blog/bun-v1.1.21) — Bun release improving Node.js and Remix compatibility. (summary from the issue)
- [node-mysql2 3.11](https://github.com/sidorares/node-mysql2) — Fast MySQL driver with initial support for MySQL 9's vector type. (summary from the issue)
- [Trash 9.0](https://github.com/sindresorhus/trash) — Moves files to the trash instead of deleting them. (summary from the issue)
- [node-oracledb 6.6](https://medium.com/@sharad-chandran/node-oracledb-6-6-brings-more-vector-and-configuration-capabilities-to-support-oracle-database-23ai-ee9ea88d5349) — The Oracle driver adds more vector and configuration features for Oracle Database 23ai. (summary from the issue)
- [YouTube.js 10.2](https://github.com/LuanRT/YouTube.js) — Unofficial client for YouTube's internal API. (summary from the issue)
- [express-rate-limit 7.4](https://github.com/express-rate-limit/express-rate-limit) — Basic rate limiting for Express apps. (summary from the issue)
- [terminal-image 3.0](https://github.com/sindresorhus/terminal-image) — Displays images in the terminal. (summary from the issue)
- [MQTT.js 5.9](https://github.com/mqttjs/MQTT.js) — MQTT client for Node and browsers. (summary from the issue)
- [is-online 11.0](https://github.com/sindresorhus/is-online) — Checks whether the internet is reachable. (summary from the issue)
- [ESLint v9.8.0](https://eslint.org/blog/2024/07/eslint-v9.8.0-released/) — ESLint release announcement. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v20.16.0) — Runtime; experimental TypeScript type stripping merged, and 20.16.0 LTS adds process.getBuiltinModule and Blob#bytes. · area: runtime
- [Docker](https://www.docker.com/blog/how-to-create-dockerfiles-with-genai/) — Container tooling; Dockerfiles generated with AI. · area: devops-infra
- [Deno](https://deno.com/blog/aws-lambda-coldstart-benchmarks) — Runtime that led the Lambda cold start benchmark. · area: runtime
- [typescript](https://devblogs.microsoft.com/typescript/announcing-typescript-5-6-beta/) — TypeScript 5.6 beta with region-prioritized diagnostics. · area: build-tooling
- [PythonMonkey](https://github.com/Distributive-Network/PythonMonkey) — Run JavaScript inside Python via SpiderMonkey. · area: runtime
- [fluent-ffmpeg](https://github.com/fluent-ffmpeg/node-fluent-ffmpeg) — Fluent FFmpeg API for Node. · area: utilities
- [handbrake-js](https://github.com/75lb/handbrake-js) — Handbrake transcoding from Node; 7.1 released. · area: utilities
- [Bun](https://bun.sh/blog/bun-v1.1.21) — JavaScriptCore-based runtime; 1.1.21 improves Node and Remix compatibility. · area: runtime
- [mysql2](https://github.com/sidorares/node-mysql2) — MySQL driver; 3.11 supports MySQL 9 vectors. · area: databases-orms
- [trash](https://github.com/sindresorhus/trash) — Move files to trash; 9.0 released. · area: utilities
- [oracledb](https://medium.com/@sharad-chandran/node-oracledb-6-6-brings-more-vector-and-configuration-capabilities-to-support-oracle-database-23ai-ee9ea88d5349) — Oracle Database driver; 6.6 adds vector features. · area: databases-orms
- [youtubei.js](https://github.com/LuanRT/YouTube.js) — Unofficial YouTube API client; 10.2 released. · area: http-networking
- [express-rate-limit](https://github.com/express-rate-limit/express-rate-limit) — Rate limiting for Express; 7.4 released. · area: security
- [terminal-image](https://github.com/sindresorhus/terminal-image) — Images in the terminal; 3.0 released. · area: cli-terminal
- [mqtt](https://github.com/mqttjs/MQTT.js) — MQTT client; 5.9 released. · area: messaging-queues
- [is-online](https://github.com/sindresorhus/is-online) — Internet connectivity check; 11.0 released. · area: utilities
- [ESLint](https://eslint.org/blog/2024/07/eslint-v9.8.0-released/) — Linter; 9.8.0 released. · area: build-tooling

## Worth learning next

- What Node's type stripping supports (and doesn't): enums, namespaces and `--experimental-transform-types`.
- Reducing Lambda cold starts for Node functions: bundle size, lazy imports and SnapStart-style options.
- Multi-tenant isolation with Postgres row level security from a Node API.

## Source

- Issue on the web: https://nodeweekly.com/issues/542
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/191049046cd5189b)
