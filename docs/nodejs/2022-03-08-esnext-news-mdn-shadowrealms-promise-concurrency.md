---
title: "ES.next News: MDN redesign; ShadowRealms; properties of primitives; controling Promise concurrency; detecting malicious npm packages"
source: "ES.next News"
date: 2022-03-08
topic: nodejs
tags: [esnext-news, mdn, shadowrealm, promises, supply-chain-security]
link: ""
gmail_thread: "17f69e28d08fe9b1"
---

## Summary

Mozilla introduces a redesigned MDN, and a dev.to post previews ShadowRealms, a proposal for running code in a separate global environment. The issue also explains how primitive values get their properties, shows how to limit how many promise-based tasks run at once in Node.js without dependencies, and introduces Socket, a service that detects malicious npm packages.

## Key takeaways

- MDN Web Docs got a new design and structure at the start of 2022.
- ShadowRealms let code run with its own fresh set of globals, isolated from the main realm, while staying synchronous and in the same thread.
- Primitives take their properties from the prototypes of their wrapper classes, such as `String.prototype`.
- A small task pool lets you run at most N promise-based jobs concurrently in Node.js, avoiding overload without adding a library.
- Socket uses static and dynamic analysis of npm packages to flag supply-chain risks such as install scripts, network access and obfuscated code.

## Links

- [A new year, a new MDN](https://hacks.mozilla.org/2022/03/a-new-year-a-new-mdn/) — Mozilla Hacks announces MDN's redesign and what changed for readers. (summary from the issue)
- [Future JavaScript: ShadowRealms](https://dev.to/smpnjn/future-javascript-shadowrealms-20mg) — An introduction to the ShadowRealm proposal for executing code in an isolated global environment. (summary from the issue)
- [How do primitive values get their properties?](https://2ality.com/2022/03/properties-of-primitives.html) — A 2ality explanation of how property access on primitives is resolved through wrapper-class prototypes. (summary from the issue)
- [Node.js: executing at most N Promise-based tasks at the same time](https://antoinevastel.com/nodejs/2022/02/26/task-pool-no-deps-nodejs.html) — Antoine Vastel builds a dependency-free task pool that caps the number of concurrent async jobs. (summary from the issue)
- [Introducing Socket](https://socket.dev/blog/introducing-socket) — The launch post for Socket, a service that detects malicious npm packages through static and dynamic analysis. (summary from the issue)

## Packages and tools

- [Socket](https://socket.dev/) — Service that analyses npm packages to detect malicious or risky dependencies. · area: security

## Worth learning next

- Add a concurrency limit to batch jobs in Node.js (hand-rolled pool or p-limit) to protect databases and APIs.
- Learn how supply-chain scanners flag risky package behaviour and add one to CI.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17f69e28d08fe9b1)
