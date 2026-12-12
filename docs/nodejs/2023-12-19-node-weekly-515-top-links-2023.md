---
title: "Node Weekly #515: The ten top Node Weekly links of 2023"
source: "Node Weekly"
date: 2023-12-19
topic: nodejs
tags: [node-weekly, year-in-review, best-practices, performance, debugging, testing]
link: "https://nodeweekly.com/issues/515"
gmail_thread: "18c824f2d4d77a79"
---

## Summary

The final issue of 2023 revisits the year's most-clicked links: the refreshed Node.js Best Practices list, a roundup of popular frameworks, nut.js desktop automation, Node 20 performance benchmarks, debugging and memory-leak stories, the built-in test runner and Docker image tips. A short news section covers Deno KV for Node, Bun 1.0.18 and Bun's aim to replace Node in 2024, the first Eleventy v3 alpha, multiple-account login in the GitHub CLI and a real-time npm malware feed.

## Key takeaways

- The most-read item of 2023 was the updated Node.js Best Practices list.
- Rafael Gonzaga's benchmarks found Node 20 faster than 18.16 and 16.20 on EC2.
- Kent C. Dodds traced a production memory and CPU spike to an unexpected cause, a good model for leak hunting.
- Node's built-in test runner, stable in Node 20, was a popular topic all year.
- Deno released an npm package so Node apps can use Deno KV.
- Eleventy v3's first alpha adds ESM support; the GitHub CLI can now log in to several accounts.

## Links

### The best of Node Weekly in 2023

- [The Node.js Best Practices List: 2023 Edition](https://github.com/goldbergyoni/nodebestpractices) — The modernised long-running guide covering style, architecture and production (summary from the issue)
- [The 12 Most Popular Node.js Frameworks in 2023](https://stackdiary.com/node-js-frameworks/) — Alex Ivanovs ranks trending frameworks using surveys, GitHub stars and judgement (summary from the issue)
- [nut.js](https://nutjs.dev/) — Desktop automation for Windows, macOS and Linux via keyboard, pointer and image matching, now commercial with an open-source core (summary from the issue)
- [The State of Node.js Performance in 2023](https://blog.rafaelgss.dev/state-of-nodejs-performance-2023) — Rafael Gonzaga benchmarks Node 20 against 18.16 and 16.20, with Node 20 ahead (summary from the issue)
- [An Introduction to Debugging in Node](https://blog.openreplay.com/an-introduction-to-debugging-in-nodejs/) — Craig Buckler's primer on logging, IDE extensions, the V8 inspector and Chrome debugging (summary from the issue)
- [Fixing a Memory Leak in a Production Node App](https://kentcdodds.com/blog/fixing-a-memory-leak-in-a-production-node-js-app) — Kent C. Dodds tracks memory and CPU spikes to a surprising root cause (summary from the issue)
- [Hands On with Node's Built-In Test Runner](https://www.sonarsource.com/blog/node-js-test-runner/) — Phil Nash walks through the test runner that went stable in Node 20 (summary from the issue)
- [Testing the Dark Scenarios of Your Node App](https://practica.dev/blog/testing-the-dark-scenarios-of-your-nodejs-application/) — Yoni Goldberg and Raz Luvaton on easily missed tests like timeouts, mutations and zombie processes (summary from the issue)
- [qnm](https://github.com/ranyitz/qnm) — CLI for exploring node_modules with fuzzy search and size reporting, for npm and Yarn (summary from the issue)
- [The Complexity of Building an Efficient Node Docker Image](https://www.specfy.io/blog/1-efficient-dockerfile-nodejs-in-7-steps) — Samuel Bodin's seven-step guide to smaller, faster Node Docker images (summary from the issue)

### Some actual news

- [Deno KV on npm](https://deno.com/blog/kv-npm) — Deno publishes an npm package so Node can use its key-value client and store (summary from the issue)
- [Bun v1.0.18](https://bun.sh/blog/bun-v1.0.18) — Bun release with more Node compatibility work (summary from the issue)
- [Bun's 2024 goal](https://twitter.com/bunjavascript/status/1732945030007099510) — Bun states its aim to replace Node as the default backend JavaScript runtime (summary from the issue)
- [Eleventy v3 alpha](https://www.zachleat.com/web/eleventy-v3-alpha/) — First alpha of Eleventy v3, which adds ESM support (summary from the issue)
- [Log in to multiple GitHub accounts with the CLI](https://github.blog/changelog/2023-12-18-log-in-to-multiple-github-accounts-with-the-cli/) — The GitHub CLI now supports several logged-in accounts (summary from the issue)
- [npm_malware feed](https://twitter.com/npm_malware) — Account that posts malicious npm packages as they are detected (summary from the issue)
- [Socket](https://socket.dev/) — Supply-chain security service that powers the npm malware feed (summary from the issue)

## Packages and tools

- [nut.js](https://nutjs.dev/) — Desktop automation with keyboard, mouse and image matching. · area: utilities
- [Node.js](https://blog.rafaelgss.dev/state-of-nodejs-performance-2023) — Runtime; Node 20 benchmarked fastest of recent lines. · area: runtime
- [qnm](https://github.com/ranyitz/qnm) — node_modules explorer CLI. · area: cli-terminal
- [@deno/kv](https://deno.com/blog/kv-npm) — Deno KV client for Node. · area: databases-orms
- [Bun](https://bun.sh/blog/bun-v1.0.18) — Runtime; 1.0.18 released. · area: runtime
- [@11ty/eleventy](https://www.zachleat.com/web/eleventy-v3-alpha/) — Static site generator; v3 alpha adds ESM. · area: frontend-ui
- [GitHub CLI](https://github.blog/changelog/2023-12-18-log-in-to-multiple-github-accounts-with-the-cli/) — gh now supports multiple accounts. · area: cli-terminal
- [Socket](https://socket.dev/) — npm supply-chain security scanning. · area: security

## Worth learning next

- Re-read the Node.js Best Practices list and pick three items to adopt next year.
- Practise memory-leak hunting with heap snapshots on a test app.
- Try Deno KV from a Node script to compare with Redis for small workloads.

## Source

- Issue on the web: https://nodeweekly.com/issues/515
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18c824f2d4d77a79)
