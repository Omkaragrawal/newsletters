---
title: "ES.next News: Deno in 2021; TC39 meeting in January; pipe operator; finding Node.js bottlenecks; npm package dependency trees"
source: "ES.next News"
date: 2022-02-01
topic: nodejs
tags: [esnext-news, deno, tc39, performance-profiling, supply-chain-security]
link: ""
gmail_thread: "17eb5a3d5d607d95"
---

## Summary

The issue opens with Deno's review of its 2021 and a roundup of the January 2022 TC39 meeting. It then introduces the proposed pipe operator for JavaScript, shows how to find bottlenecks in Node.js apps with Clinic Flame, and points to Node-secure, a tool for analysing an npm package's dependency tree.

## Key takeaways

- Deno published a look back at its year 2021, covering the runtime's progress and the company's work.
- The 88th TC39 meeting (January 2022) moved several proposals between stages; the dev.to roundup lists what changed.
- The pipe operator proposal (`|>`, Hack-style with a topic placeholder) aims to make chains of nested function calls read left to right.
- Clinic Flame generates flame graphs of a running Node.js process so you can see which functions take the most CPU time.
- Node-secure (nsecure) scans an npm package and its whole dependency tree, offering both a CLI and an API, to surface risky or suspicious dependencies.

## Links

- [Deno in 2021](https://deno.com/blog/deno-in-2021) — Deno's year-in-review post on what the runtime and the company shipped during 2021. (summary from the issue)
- [Updates from the 88th meeting of TC39](https://dev.to/hemanth/updates-from-the-88th-meeting-of-tc39-473n) — A summary of the January 2022 TC39 meeting and which ECMAScript proposals advanced. (summary from the issue)
- [A pipe operator for JavaScript: introduction and use cases](https://2ality.com/2022/01/pipe-operator.html) — A 2ality introduction to the proposed pipe operator, how it works and where it helps. (summary from the issue)
- [Find bottlenecks in Node.js apps with Clinic Flame](https://dev.to/mpangrazzi/find-bottlenecks-in-nodejs-apps-with-clinic-flame-3i0h) — A tutorial on profiling a Node.js app with Clinic Flame and reading the resulting flame graph to spot slow code. (summary from the issue)
- [Node-secure (nsecure)](https://github.com/ES-Community/nsecure) — GitHub repo of a tool and API that analyses the dependency tree of an npm package. (summary from the issue)

## Packages and tools

- [Deno](https://deno.com/) — JavaScript/TypeScript runtime, reviewing its 2021. · area: runtime
- [Clinic.js Flame](https://www.npmjs.com/package/@clinic/flame) — Flame-graph profiler for Node.js processes, part of Clinic.js. · area: observability
- [nsecure](https://github.com/ES-Community/nsecure) — CLI and API that analyses an npm package's dependency tree for security issues. · area: security

## Worth learning next

- Profile a slow Node.js endpoint with Clinic Flame (or `node --cpu-prof`) and learn to read flame graphs.
- Add dependency-tree auditing to the release checklist of backend services.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17eb5a3d5d607d95)
