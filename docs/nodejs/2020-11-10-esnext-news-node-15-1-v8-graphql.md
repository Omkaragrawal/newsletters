---
title: "ES.next News: Node.js 15.1.0; V8 performance; GraphQL Federation; JS operator reference; Worker Thread pooling"
source: "ES.next News"
date: 2020-11-10
topic: nodejs
tags: [esnext-news, nodejs-releases, diagnostics, v8, graphql, worker-threads]
link: ""
gmail_thread: "175b282cc70fd87b"
---

## Summary

Node.js 15.1.0 adds diagnostics channels and several new diagnostic features. The issue also links a collection of V8 performance notes, Netflix's write-up on scaling its API with GraphQL Federation, Josh Comeau's JavaScript operator lookup tool and a talk on worker threads with Piscina.

## Key takeaways

- Node.js 15.1.0 adds diagnostics channels, which work like global event emitters for publishing diagnostic data.
- 15.1.0 can also control V8 coverage at runtime, measure worker event loop utilization and take a heap snapshot just before running out of memory.
- A heap snapshot near the memory limit helps debug out-of-memory crashes in production.
- Netflix scales its API with GraphQL Federation, splitting the graph across teams' services.
- Piscina is a worker thread pool for Node.js that spreads CPU-heavy work across threads.

## Links

- [Node.js 15.1.0: diagnostics channels (global event emitters), and more](https://nodejs.org/en/blog/release/v15.1.0/) — Release notes for Node 15.1.0 listing diagnostics channels, runtime V8 coverage control, worker event loop utilization and near-OOM heap snapshots. (summary from the issue)
- [Notes and resources related to V8 performance](https://github.com/thlorenz/v8-perf) — A repo collecting notes and links about how V8 works and how to write fast code for it. (summary from the issue)
- [How Netflix scales its API with GraphQL Federation (Part 1)](https://netflixtechblog.com/how-netflix-scales-its-api-with-graphql-federation-part-1-ae3557c187e2) — Netflix engineering explains how it uses GraphQL Federation to scale its API. (summary from the issue)
- [Operator lookup – search JavaScript operators (reference app)](https://www.joshwcomeau.com/operator-lookup/) — A reference app where you type an operator to see what it does in JavaScript. (summary from the issue)
- [Jumping into the Worker Thread deep end with Piscina and pooling (29-min. video)](https://www.youtube.com/watch?v=yKilZFRx2_c) — A 29-minute NodeConf EU talk on using worker threads with the Piscina pool. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 15.1.0 adds diagnostics channels, runtime V8 coverage control, worker ELU and near-OOM heap snapshots. · area: runtime
- [v8-perf](https://github.com/thlorenz/v8-perf) — Notes and resources on V8 performance. · area: runtime
- [piscina](https://www.npmjs.com/package/piscina) — Worker thread pool for Node.js. · area: runtime
- [Operator lookup](https://www.joshwcomeau.com/operator-lookup/) — Searchable reference of JavaScript operators. · area: utilities

## Worth learning next

- Try `diagnostics_channel` to publish and subscribe to internal metrics in a Node.js app.
- Offload CPU-heavy tasks to a Piscina pool and measure event loop utilization before and after.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/175b282cc70fd87b)
