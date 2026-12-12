---
title: "Node Weekly #510: Milo: A new HTTP parser for Node?"
source: "Node Weekly"
date: 2023-11-14
topic: nodejs
tags: [node-weekly, cli-apps, http-parser, bun, test-runner, code-formatting]
link: "https://nodeweekly.com/issues/510"
gmail_thread: "18bcec8e17e9c8f0"
---

## Summary

The issue leads with 36 best practices for building Node CLI apps and the Node.js Collab Summit 2023 talks, including Paolo Insogna's Milo, a Rust-powered HTTP parser being built for Node. It also covers an attempt to move an app to Bun (impressive but still segfaulting), test sharding in the Node test runner, Prettier 3.1, a proposal to use Biome after ESLint deprecated its formatting rules, a faster SQS protocol in the AWS SDK, and a set of tools.

## Key takeaways

- Milo is an experimental Rust-based HTTP parser that could one day replace llhttp in Node.
- Node's test runner (v20.5+) can shard tests across machines with `--test-shard`.
- ESLint has deprecated its core formatting rules; a Node TSC member proposed Biome for formatting Node's code.
- Updating the AWS SDK for SQS cuts latency thanks to a new JSON-based protocol.
- Bun ran a migrated app well but still hit segmentation faults on common tasks, so it was not judged production-ready.
- nve 17 now requires Node 18.18.0 or later; tsx 4 runs TypeScript and ESM directly on Node.

## Links

- [36 Node CLI App Best Practices](https://github.com/lirantal/nodejs-cli-apps-best-practices) — Practices for user-friendly Node CLI tools, with an appendix of CLI frameworks (summary from the issue)
- [Node.js Collab Summit 2023 talks](https://www.youtube.com/playlist?list=PLyspMSh4XhLMSx9Bcdnt1aU1WdRnk3mZy) — Playlist of talks from the latest Node.js Collaborator Summit (summary from the issue)
- [Milo talk](https://www.youtube.com/watch?v=KsjdrOjpycE) — Paolo Insogna presents Milo, a Rust-powered HTTP parser he is building for Node (summary from the issue)
- [Can Bun Eat Node.js's Lunch?](https://labzero.com/blog/can-bun-eat-node-js-s-lunch-testing-the-trendy-toolkit) — An app migration to Bun that impressed but still hit segfaults on common tasks (summary from the issue)

### In brief

- [Test sharding in Node's test runner](https://twitter.com/erickwendel_/status/1724075830400164215) — Erick Wendel shows splitting tests across machines with --test-shard (summary from the issue)
- [Prettier 3.1](https://prettier.io/blog/2023/11/13/3.1.0) — Adds Angular 17 control flow syntax support and an experimental ternary formatting option (summary from the issue)
- [Introducing Angular v17](https://blog.angular.io/introducing-angular-v17-4d7033312e4b) — The Angular release whose new control flow syntax Prettier now formats (summary from the issue)
- [PR: use Biome for formatting in Node core](https://github.com/nodejs/node/pull/50672) — Yagiz Nizipli proposes Biome for formatting Node's codebase (summary from the issue)
- [ESLint deprecates formatting rules](https://eslint.org/blog/2023/10/deprecating-formatting-rules/) — ESLint explains why it is deprecating its core formatting rules (summary from the issue)
- [Update the AWS SDK to reduce SQS latency](https://aws.amazon.com/blogs/aws/new-for-amazon-sqs-update-the-aws-sdk-to-reduce-latency/) — Amazon SQS now supports a more efficient JSON protocol in updated SDKs (summary from the issue)

### Articles

- [Secure Code Review Tips to Defend Against Vulnerable Node Code](https://www.nodejs-security.com/blog/secure-code-review-tips-to-defend-against-vulnerable-nodejs-code) — How to spot vulnerable patterns such as weak input validation in code review (summary from the issue)
- [Deploying Node.js Applications with PM2 on Vultr](https://developer.mozilla.org/en-US/blog/deploying-node-js-applications-with-pm2-on-vultr/) — A PM2 deployment walkthrough that applies to any VPS (summary from the issue)
- [The Effects of Not Maintaining Consistency with DynamoDB](https://advancedweb.hu/the-effects-of-not-maintaining-consistency-with-dynamodb/) — Tamás Sallai on what goes wrong when DynamoDB data drifts out of consistency (summary from the issue)
- [git rebase: what can go wrong?](https://jvns.ca/blog/2023/11/06/rebasing-what-can-go-wrong-/) — Julia Evans on the pitfalls of rebasing (summary from the issue)
- [How to Use Timeouts in Node](https://blog.appsignal.com/2023/11/08/how-to-use-timeouts-in-nodejs.html) — Antonello Zanini on adding timeouts to Node code (summary from the issue)

### Code and tools

- [Wild Wild Path](https://github.com/ehmicky/wild-wild-path) — Access nested object properties with string paths using wildcards and regexes; v5 released (summary from the issue)
- [Globby](https://github.com/sindresorhus/globby) — User-friendly glob matching with negation and .gitignore support; 14.0 released (summary from the issue)
- [cRonstrue](https://github.com/bradymholt/cRonstrue) — Turns cron expressions into readable text in about thirty locales (summary from the issue)
- [HyperExpress](https://github.com/kartikk221/hyper-express) — Fast server on uWebSockets.js with partial Express compatibility, aimed at WebSockets; 6.14 released (summary from the issue)
- [nve](https://github.com/ehmicky/nve) — Run a file, command or REPL on specific Node versions; 17 requires Node 18.18.0 (summary from the issue)
- [wait-on](https://github.com/jeffbski/wait-on) — CLI and library that waits for ports, files or sockets to become available or unavailable; 7.1 released (summary from the issue)
- [tsx](https://github.com/privatenumber/tsx) — Runs TypeScript and ESM on Node; 4.x released (summary from the issue)
- [Marked](https://github.com/markedjs/marked) — Markdown parser and compiler; 10.0 released (summary from the issue)
- [marked-terminal](https://github.com/mikaelbr/marked-terminal) — Renders Markdown in the terminal via Marked; 6.1 released (summary from the issue)
- [getmac](https://github.com/bevry/getmac) — Gets the current machine's MAC address; 6.0 released (summary from the issue)
- [express-openapi-validator](https://github.com/cdimascio/express-openapi-validator) — Validates Express requests and responses against an OpenAPI 3 spec; 5.1 released (summary from the issue)
- [Nightwatch](https://github.com/nightwatchjs/nightwatch) — End-to-end testing framework; 3.3 released (summary from the issue)
- [Middy](https://github.com/middyjs/middy) — Middleware engine for Node on AWS Lambda; 4.7 released (summary from the issue)

## Packages and tools

- [milo](https://www.youtube.com/watch?v=KsjdrOjpycE) — Experimental Rust HTTP parser for Node. · area: http-networking
- [Bun](https://labzero.com/blog/can-bun-eat-node-js-s-lunch-testing-the-trendy-toolkit) — Alternative runtime tested on a migrated app. · area: runtime
- [prettier](https://prettier.io/blog/2023/11/13/3.1.0) — Code formatter; 3.1 adds Angular 17 syntax and ternary formatting. · area: build-tooling
- [@biomejs/biome](https://www.npmjs.com/package/@biomejs/biome) — Formatter and linter proposed for Node core. · area: build-tooling
- [eslint](https://www.npmjs.com/package/eslint) — Linter deprecating formatting rules. · area: build-tooling
- [@aws-sdk/client-sqs](https://www.npmjs.com/package/@aws-sdk/client-sqs) — SQS client gaining a faster JSON protocol. · area: messaging-queues
- [pm2](https://www.npmjs.com/package/pm2) — Process manager for deploying Node apps. · area: devops-infra
- [wild-wild-path](https://github.com/ehmicky/wild-wild-path) — Object property paths with wildcards; v5 released. · area: utilities
- [globby](https://github.com/sindresorhus/globby) — Glob matching; 14.0 released. · area: utilities
- [cronstrue](https://github.com/bradymholt/cRonstrue) — Cron expressions to natural language. · area: utilities
- [hyper-express](https://github.com/kartikk221/hyper-express) — Fast HTTP and WebSocket server; 6.14 released. · area: web-frameworks
- [nve](https://github.com/ehmicky/nve) — Run with specific Node versions; 17 released. · area: cli-terminal
- [wait-on](https://github.com/jeffbski/wait-on) — Wait for resources; 7.1 released. · area: cli-terminal
- [tsx](https://github.com/privatenumber/tsx) — TypeScript runner for Node; 4.x released. · area: build-tooling
- [marked](https://github.com/markedjs/marked) — Markdown parser; 10.0 released. · area: utilities
- [marked-terminal](https://github.com/mikaelbr/marked-terminal) — Terminal Markdown renderer; 6.1 released. · area: cli-terminal
- [getmac](https://github.com/bevry/getmac) — MAC address lookup; 6.0 released. · area: utilities
- [express-openapi-validator](https://github.com/cdimascio/express-openapi-validator) — OpenAPI validation for Express; 5.1 released. · area: data-validation
- [nightwatch](https://github.com/nightwatchjs/nightwatch) — End-to-end testing; 3.3 released. · area: testing
- [@middy/core](https://github.com/middyjs/middy) — Lambda middleware; 4.7 released. · area: devops-infra

## Worth learning next

- Apply the CLI best practices list to an internal command-line tool.
- Split a slow test suite across CI machines with `--test-shard`.
- Try Biome as a faster replacement for Prettier plus ESLint formatting.

## Source

- Issue on the web: https://nodeweekly.com/issues/510
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18bcec8e17e9c8f0)
