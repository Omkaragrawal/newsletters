---
title: "Node Weekly #505: Testing perfection for Node?"
source: "Node Weekly"
date: 2023-10-10
topic: nodejs
tags: [node-weekly, testing, cms, benchmarks, security, cli-apps]
link: "https://nodeweekly.com/issues/505"
gmail_thread: "18b19f474c72a942"
---

## Summary

A shorter issue, written while the editor attended the AI Engineer Summit, leads with Payload 2.0, a Node headless CMS that adds Postgres and Vite support, and Japa 3.0, a build-tool-free test runner from the AdonisJS creator. It also covers a Go/Node/Nim/Bun hello-world benchmark, V8's control-flow integrity work, the cost of GraphQL's promise-heavy design in Node, GitHub Actions blocking NODE_OPTIONS from GITHUB_ENV, and a set of tools and releases.

## Key takeaways

- Payload 2.0 adds Postgres and Vite support plus a new rich text editor to its React-admin, GraphQL/REST headless CMS.
- Japa 3.0 is a Node test runner that needs no build tooling.
- Daniel Lemire's simple HTTP benchmark finds Node performs fine, but warns that real benchmarks need more realistic workloads.
- V8 is adding control-flow integrity to make exploits that hijack execution harder.
- GitHub Actions workflows can no longer set NODE_OPTIONS through GITHUB_ENV.
- GraphQL resolvers in Node can create many extra promises that slow requests.

## Links

- [Payload 2.0](https://payloadcms.com/blog/payload-2-0) — Node headless CMS with a React admin and GraphQL or REST APIs; 2.0 adds Postgres, Vite and a new rich text editor (summary from the issue)
- [Japa 3.0](https://japa.dev/docs/introduction) — Test runner from the AdonisJS creator that works without build tools (summary from the issue)
- [A Web Server Hello World Benchmark: Go vs Node vs Nim vs Bun](https://lemire.me/blog/2023/10/07/web-server-hello-world-benchmark-go-vs-node-js-vs-nim-vs-bun/) — Daniel Lemire benchmarks minimal HTTP servers and finds Node holds up, while noting the limits of such tests (summary from the issue)
- [NodeConf EU 2023](https://www.nodeconf.eu/) — The Node conference in Ireland, November 6 to 8 (summary from the issue)
- [Control-flow integrity in V8](https://v8.dev/blog/control-flow-integrity) — The V8 team on making it harder for attackers to hijack V8's control flow (summary from the issue)
- [Bun v1.0.4](https://bun.sh/blog/bun-v1.0.4) — Bun release with more Node compatibility and lower memory use in Bun.serve() (summary from the issue)
- [Vulnerable regular expressions in JavaScript](https://www.sonarsource.com/blog/vulnerable-regular-expressions-javascript/) — Phil Nash on how regular expressions can become a security risk (summary from the issue)
- [GitHub Actions: NODE_OPTIONS restricted from GITHUB_ENV](https://github.blog/changelog/2023-10-05-github-actions-node_options-is-now-restricted-from-github_env/) — Workflows can no longer set NODE_OPTIONS via GITHUB_ENV (summary from the issue)
- [The Hidden Performance Cost of Node and GraphQL](https://www.softwareatscale.dev/p/the-hidden-performance-cost-of-nodejs) — Utsav Shah argues GraphQL's modular resolvers create excess promises that slow requests (summary from the issue)
- [PostGraphile](https://postgraphile.org/) — Another Node approach to GraphQL, generating an API from Postgres (summary from the issue)
- [Termost](https://github.com/adbayb/termost) — Lighter CLI framework with a chainable API and first-class TypeScript, an alternative to Commander.js and oclif (summary from the issue)
- [Deploying and Testing AWS Step Functions with Node](https://blog.appsignal.com/2023/10/04/deploy-and-test-aws-step-functions-with-nodejs.html) — Camilo Reyes covers the basics of deploying and testing Step Functions (summary from the issue)
- [Tailwind Elements](https://tailwind-elements.com/) — Over 500 Bootstrap components rebuilt in Tailwind, with an Express integration (summary from the issue)
- [node-webrtc](https://github.com/WonderInventions/node-webrtc) — Fork of the WebRTC native addon that works on modern Node and targets spec compliance (summary from the issue)
- [VS Code Extension Tester](https://github.com/redhat-developer/vscode-extension-tester) — Red Hat framework that drives VS Code through Selenium WebDriver to test extensions; v5.10 released (summary from the issue)

### Release roundup

- [MongoDB In-Memory Server](https://github.com/nodkz/mongodb-memory-server) — In-memory MongoDB for tests and mocks; 9.0 released (summary from the issue)
- [oclif](https://github.com/oclif/oclif) — Salesforce's open CLI framework; 4.0 released (summary from the issue)
- [Poolifier](https://github.com/poolifier/poolifier) — Worker pools on worker_threads and cluster; 3.0 released (summary from the issue)
- [Mongoose](https://github.com/Automattic/mongoose) — MongoDB object modelling; 7.6 released (summary from the issue)
- [ArangoJS](https://github.com/arangodb/arangojs) — ArangoDB driver; 8.5 released (summary from the issue)
- [node-cron](https://github.com/kelektiv/node-cron) — Runs functions on a schedule; 3.1 released (summary from the issue)
- [prom-client v15.0.0 release](https://github.com/siimon/prom-client/releases/tag/v15.0.0) — Major release of the Prometheus client for Node (summary from the issue)
- [oauth2-mock-server](https://github.com/axa-group/oauth2-mock-server) — OAuth2 mock server for testing; 7.0 released (summary from the issue)
- [pnpm 8.9.0 release](https://github.com/pnpm/pnpm/releases/tag/v8.9.0) — New pnpm minor release (summary from the issue)

### ICYMI

- [Security implications of CORS in Node](https://snyk.io/blog/security-implications-cors-node-js/) — Victor Ikechukwu on CORS risks and best practices (summary from the issue)
- [Detecting and handling flaky tests in Playwright](https://ray.run/blog/detecting-and-handling-flaky-tests-in-playwright) — Luc Gagan on finding and dealing with flaky tests (summary from the issue)
- [How to avoid web cache poisoning attacks](https://snyk.io/blog/how-to-avoid-web-cache-poisoning-attacks/) — Najia Gul explains cache poisoning and how to prevent it (summary from the issue)
- [Time-travel debugging production code](https://temporal.io/blog/time-travel-debugging-production-code) — Overview of time-travel debugging and using it on production code (summary from the issue)

## Packages and tools

- [payload](https://payloadcms.com/blog/payload-2-0) — Headless CMS; 2.0 adds Postgres and Vite. · area: web-frameworks
- [@japa/runner](https://japa.dev/docs/introduction) — Test runner; 3.0 released. · area: testing
- [V8](https://v8.dev/blog/control-flow-integrity) — JavaScript engine gaining control-flow integrity. · area: security
- [Bun](https://bun.sh/blog/bun-v1.0.4) — Alternative runtime; 1.0.4 improves compatibility and memory. · area: runtime
- [postgraphile](https://postgraphile.org/) — GraphQL API from Postgres. · area: databases-orms
- [termost](https://github.com/adbayb/termost) — CLI framework with chainable API. · area: cli-terminal
- [commander](https://www.npmjs.com/package/commander) — CLI framework Termost is compared to. · area: cli-terminal
- [Tailwind Elements](https://tailwind-elements.com/) — Tailwind UI components. · area: frontend-ui
- [node-webrtc](https://github.com/WonderInventions/node-webrtc) — WebRTC bindings for Node. · area: http-networking
- [vscode-extension-tester](https://github.com/redhat-developer/vscode-extension-tester) — VS Code extension UI testing; v5.10 released. · area: testing
- [mongodb-memory-server](https://github.com/nodkz/mongodb-memory-server) — In-memory MongoDB for tests; 9.0 released. · area: testing
- [oclif](https://github.com/oclif/oclif) — CLI framework; 4.0 released. · area: cli-terminal
- [poolifier](https://github.com/poolifier/poolifier) — Worker pools; 3.0 released. · area: utilities
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 7.6 released. · area: databases-orms
- [arangojs](https://github.com/arangodb/arangojs) — ArangoDB driver; 8.5 released. · area: databases-orms
- [cron](https://github.com/kelektiv/node-cron) — Cron-style scheduling; 3.1 released. · area: utilities
- [prom-client](https://github.com/siimon/prom-client) — Prometheus client; 15.0 released. · area: observability
- [oauth2-mock-server](https://github.com/axa-group/oauth2-mock-server) — OAuth2 mock server; 7.0 released. · area: testing
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 8.9 released. · area: build-tooling
- [playwright](https://www.npmjs.com/package/playwright) — Browser test tool with flaky-test guidance. · area: testing

## Worth learning next

- Look for ReDoS-prone regular expressions in your validation code.
- Measure promise counts in a GraphQL resolver path and see where batching helps.
- Try Japa on a small library to compare with node:test.

## Source

- Issue on the web: https://nodeweekly.com/issues/505
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18b19f474c72a942)
