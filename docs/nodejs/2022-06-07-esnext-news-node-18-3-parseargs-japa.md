---
title: "ES.next News: Node v18.3.0; logging and error handling; monorepos; Node.js testing; Wasm in JS ecosystem"
source: "ES.next News"
date: 2022-06-07
topic: nodejs
tags: [esnext-news, nodejs-releases, cli, testing, webassembly]
link: ""
gmail_thread: "1813e4e347252ac9"
---

## Summary

Node.js 18.3.0's headline is `util.parseArgs()`, a built-in command-line argument parser. The issue also links a JS Party episode on logging and error handling, Robin Wieruch's guide to JavaScript and TypeScript monorepos, Japa (a backend-focused Node.js testing framework) and a talk on how much of the JS ecosystem already runs on WebAssembly.

## Key takeaways

- Node.js 18.3.0 adds `util.parseArgs()` (import from `node:util`): define options with `type` (`boolean` or `string`) and an optional `short` alias, and get back `values` and `positionals`.
- The JS Party episode (72 minutes) covers logging and error handling in Node and JavaScript beyond `console.log`.
- Robin Wieruch's monorepo guide covers structure, setup, tool choice, versioning, CI pipelines and running apps decoupled from the monorepo.
- Japa focuses on backend testing and needs no transpilation; it has test groups, datasets, suites, assertion planning, filtering and rerunning of failed tests, and works with ESM and TypeScript without extra setup.
- Many JavaScript dependencies already use WebAssembly behind the scenes; the talk weighs hybrid Wasm/JS tooling against fully native or fully JS solutions.

## Links

- [Node v18.3.0 (Current)](https://nodejs.org/en/blog/release/v18.3.0/) — Release notes for Node 18.3.0, led by the new `util.parseArgs()`. (summary from the issue)
- [util.parseArgs() (Node.js docs)](https://nodejs.org/api/util.html#utilparseargsconfig) — API docs for Node's built-in command-line argument parser. (summary from the issue)
- [JS Party #227: logging and error handling](https://changelog.com/jsparty/227) — A podcast episode on the details of logging and error handling in Node.js and JavaScript. (summary from the issue)
- [Monorepos in JavaScript & TypeScript](https://www.robinwieruch.de/javascript-monorepos/) — Robin Wieruch's tutorial on what monorepos are and how to structure, build, version and test them. (summary from the issue)
- [Japa](https://japa.dev/) — Homepage of a Node.js testing framework built for backend code with ESM and TypeScript support. (summary from the issue)
- [WebAssembly in the JavaScript ecosystem](https://www.youtube.com/watch?v=-sUWvPh5W5k) — A 31-minute talk on notable uses of Wasm in JS/TS tooling and the benefits of hybrid Wasm/JS designs. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 18.3.0 adds util.parseArgs() for parsing CLI arguments. · area: runtime
- [Japa](https://japa.dev/) — Backend-focused Node.js test runner with datasets, suites and zero-setup ESM/TypeScript. · area: testing

## Worth learning next

- Replace a small CLI's yargs or commander dependency with `util.parseArgs()`.
- Set up structured logging (pino) and consistent error classes in a Node.js service.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1813e4e347252ac9)
