---
title: "Node Weekly #573: Three petabytes a month"
source: "Node Weekly"
date: 2025-04-08
topic: nodejs
tags: [node-weekly, testing, infrastructure, llm, localstorage, runtimes]
link: "https://nodeweekly.com/issues/573"
gmail_thread: "196160b230f59ade"
---

## Summary

The Node team explains the infrastructure that serves more than 3 petabytes of Node.js downloads a month reliably. Yoni Goldberg and co-authors publish a free book-style guide to Node testing best practices, and Red Hat's Michael Dawson shows how to use Meta's Llama Stack from Node. Node 23.11 adds `process.execve`, work starts on enabling `localStorage` by default in Node 25, and Holepunch introduces Bare, a minimal V8-plus-libuv runtime.

## Key takeaways

- Node.js serves over 3 PB of downloads a month; status.nodejs.org shows live outages.
- The Node.js Testing Best Practices guide has 50+ tips, including the "Testing Diamond", microservice testing and simulating flaky networks.
- Node 23.11 adds `process.execve` to replace the current process with another program.
- `--experimental-webstorage` is slated to be unflagged so `localStorage` is on by default in Node 25.
- Axel Rauschmayer explains why a synchronous `await` isn't practical in JavaScript (performance and concurrency).
- Bare is a lightweight runtime that keeps the core tiny and leaves most features to modules; java-bridge lets Node call Java via Rust.

## Links

### Featured

- [Node.js Testing Best Practices](https://github.com/goldbergyoni/nodejs-testing-best-practices#readme) — A free GitHub guide with 50+ tips on modern Node testing (summary from the issue)
- [A Practical Guide to Llama Stack for Node Developers](https://developers.redhat.com/articles/2025/04/02/practical-guide-llama-stack-nodejs-developers) — Michael Dawson's findings on using Meta's Llama Stack from Node (summary from the issue)
- [Llama Stack docs](https://llama-stack.readthedocs.io/en/latest/) — Documentation for the unified LLM stack APIs (summary from the issue)
- [How the Node Team Makes Node.js Downloads Reliable](https://nodejs.org/en/blog/announcements/making-nodejs-downloads-reliable) — The infrastructure behind 3+ PB of monthly download traffic (summary from the issue)
- [Node.js status page](https://status.nodejs.org/) — Live status of Node's infrastructure (summary from the issue)
- [Could JavaScript Have Synchronous Await?](https://2ality.com/2025/03/sync-await.html) — Axel Rauschmayer explores sync await and why it's impractical (summary from the issue)

### In brief

- [Node v23.11.0 (Current)](https://nodejs.org/en/blog/release/v23.11.0) — Fixes plus a new `process.execve` method (summary from the issue)
- [PR: process.execve](https://github.com/nodejs/node/pull/56496) — The Node PR adding execve support (summary from the issue)
- [Issue: unflag --experimental-webstorage](https://github.com/nodejs/node/issues/57658) — Work to enable localStorage by default in Node 25 (summary from the issue)
- [Deno v. Oracle update](https://deno.com/blog/deno-v-oracle3) — Ryan Dahl's latest on the JavaScript trademark dispute (summary from the issue)
- [How to Easily Reproduce a Flaky Test in Playwright](https://www.charpeni.com/blog/how-to-easily-reproduce-a-flaky-test-in-playwright) — Nicolas Charpentier's technique for reproducing flaky tests (summary from the issue)
- [Unstructured-ish DOCX Parsing in Node](https://nguyenhuythanh.com/posts/unstructured-ish-docx-parsing/) — Parsing loosely structured Word documents in Node (summary from the issue)

### Code and tools

- [Bare](https://bare.pears.com/) — Holepunch's minimal runtime on V8 and libuv (summary from the issue)
- [Introducing Bare](https://pears.com/news/introducing-bare-actually-run-javascript-everywhere/) — Announcement explaining Bare's design (summary from the issue)
- [java-bridge](https://github.com/MarkusJx/node-java-bridge) — Rust-powered bridge for calling Java from Node (summary from the issue)
- [Nōdo](https://github.com/mtgrosser/nodo) — Last week's Ruby-to-Node bridge, referenced for comparison (summary from the issue)
- [ableton-live](https://github.com/ricardomatias/ableton-live) — Control Ableton Live from Node over WebSockets (summary from the issue)
- [InversifyJS](https://github.com/inversify/InversifyJS) — IoC container; 7.5 (summary from the issue)
- [Undici 7.7 release](https://github.com/nodejs/undici/releases/tag/v7.7.0) — Node's HTTP client release (summary from the issue)
- [pnpm 10.8 release](https://github.com/pnpm/pnpm/releases/tag/v10.8.0) — Package manager release (summary from the issue)
- [node-chromedriver](https://github.com/giggio/node-chromedriver) — ChromeDriver installer and wrapper; 135.0 (summary from the issue)
- [ldapts](https://github.com/ldapts/ldapts) — LDAP client for Node; 7.4 (summary from the issue)

### Elsewhere in JavaScript

- [Enum proposal](https://github.com/rbuckton/proposal-enum) — Ron Buckton's TypeScript-style enums proposal heading to TC39 (summary from the issue)
- [TC39 April 2025 agenda](https://github.com/tc39/agendas/blob/main/2025/04.md) — The meeting agenda where it will be presented (summary from the issue)
- [Git turns 20: a Q&A with Linus Torvalds](https://github.blog/open-source/git/git-turns-20-a-qa-with-linus-torvalds/) — Interview on Git's history (summary from the issue)
- [Exploring art with TypeScript and Jupyter](https://deno.com/blog/exploring-art-with-typescript-and-jupyter) — Notebook-style data visualization with Deno (summary from the issue)
- [ES2025 spec candidate](https://tc39.es/ecma262/2025/) — The ES2025 specification reaches candidate stage (summary from the issue)
- [How to Write Blog Posts that Developers Read](https://refactoringenglish.com/chapters/write-blog-posts-developers-read/) — Michael Lynch's guide to technical writing (summary from the issue)
- [JSHeroes](https://jsheroes.io/) — Conference in Cluj, Romania, May 29-30 (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 23.11 adds process.execve, localStorage planned on by default in 25. · area: runtime
- [Llama Stack](https://llama-stack.readthedocs.io/en/latest/) — Meta's unified APIs for LLM applications. · area: ai-llm
- [playwright](https://www.npmjs.com/package/playwright) — Browser testing; flaky test reproduction. · area: testing
- [Bare](https://bare.pears.com/) — Minimal JavaScript runtime from Holepunch. · area: runtime
- [java-bridge](https://github.com/MarkusJx/node-java-bridge) — Call Java from Node. · area: utilities
- [ableton-live](https://github.com/ricardomatias/ableton-live) — Control Ableton Live over WebSockets. · area: utilities
- [inversify](https://github.com/inversify/InversifyJS) — IoC container; 7.5. · area: utilities
- [undici](https://github.com/nodejs/undici) — HTTP client; 7.7. · area: http-networking
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 10.8. · area: build-tooling
- [chromedriver](https://github.com/giggio/node-chromedriver) — ChromeDriver wrapper; 135.0. · area: testing
- [ldapts](https://github.com/ldapts/ldapts) — LDAP client; 7.4. · area: security

## Worth learning next

- Adopt a few practices from the Node testing guide (component tests over unit-heavy suites).
- How large download infrastructure uses CDNs and fallback origins for reliability.
- process.execve and when replacing the process beats spawning a child.

## Source

- Issue on the web: https://nodeweekly.com/issues/573
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/196160b230f59ade)
