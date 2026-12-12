---
title: "Node Weekly #388: A ready-to-launch Node user and auth system"
source: "Node Weekly"
date: 2021-05-13
topic: nodejs
tags: [node-weekly, nodejs-releases, authentication, docker, shell-scripting]
link: "https://nodeweekly.com/issues/388"
gmail_thread: "179666caedd49caa"
---

## Summary

Node 14.17.0 LTS backports features from Node 15 and 16, such as diagnostics channel, `crypto.randomUUID()` and experimental AbortController, and Google's zx makes shell scripting in Node pleasant. The issue also covers the TypeScript 4.3 RC, Deno 1.10, a case against JWTs as the default for sessions, OWASP's Node Docker cheatsheet, and a12n-server, a ready-to-launch user and authentication system.

## Key takeaways

- Node 14.17.0 LTS gains diagnostics channel, UUID generation in crypto, experimental AbortController/AbortSignal and Apple Silicon V8 patches.
- zx wraps child processes with `$` template literals plus helpers for output and directory changes, for writing scripts in JavaScript instead of Bash.
- JWTs are a poor default for sessions: they are hard to revoke and bring extra security trade-offs, so opaque session IDs are often simpler.
- OWASP's Node.js Docker cheatsheet turns the Snyk best practices into an official reference.
- a12n-server provides OAuth2-style auth with MFA via TOTP or WebAuthn/YubiKeys.
- Deno 1.10 adds `localStorage` and `sessionStorage` on the server.

## Links

- [Node v14.17.0 (LTS) Released](https://nodejs.org/en/blog/release/v14.17.0/) — Node 14 LTS backports diagnostics channel, crypto UUIDs, experimental AbortController and Apple Silicon V8 patches (summary from the issue)
- [zx: A Tool for Writing Better Shell Scripts](https://github.com/google/zx) — Google's tool for writing shell scripts in Node with helpers for running programs, processing output and changing directories (summary from the issue)

### In short

- [Announcing TypeScript 4.3 RC](https://devblogs.microsoft.com/typescript/announcing-typescript-4-3-rc/) — The first release candidate of TypeScript 4.3 (summary from the issue)
- [Deno 1.10](https://deno.com/blog/v1.10) — Deno 1.10 adds the Web Storage API, including localStorage and sessionStorage on the server (summary from the issue)
- [Why JWT Should Not Be Your Default for Sessions](https://evertpot.com/jwt-is-a-bad-default/) — Evert Pot argues to use JWTs for sessions only deliberately, weighing security and functionality trade-offs (summary from the issue)
- [The Node.js Docker Cheatsheet](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/NodeJS_Docker_Cheat_Sheet.md) — OWASP's official Node Docker cheatsheet, derived from the Snyk best-practices article (summary from the issue)
- [Ten Best Practices to Containerize Node Web Apps with Docker](https://snyk.io/blog/10-best-practices-to-containerize-nodejs-web-applications-with-docker/) — The Snyk article by Liran Tal and Yoni Goldberg that the cheatsheet is based on (summary from the issue)
- [How to Implement a Simple Task Queue in Node](https://www.sitepoint.com/implement-task-queue-node-js/) — Builds a simple queue to manage long-running tasks and avoid bottlenecks (summary from the issue)
- [Have You Tried Deno Yet?](https://www.youtube.com/watch?v=4mS1yoPud1Q) — A 20-minute video showing Deno, how it differs from Node and how it feels to use (summary from the issue)
- [How to Test a Function That Works with Time](https://cri.dev/posts/2021-05-06-test-javascript-nodejs-function-time-date/) — Techniques for testing JavaScript functions that depend on dates and time (summary from the issue)
- [How to Install Node.js 16 on Ubuntu 20.04 LTS](https://joshtronic.com/2021/05/09/how-to-install-nodejs-16-on-ubuntu-2004-lts/) — Step-by-step install of Node 16 on Ubuntu 20.04 (summary from the issue)
- [How to Programmatically Change a Route in Next.js](https://flaviocopes.com/nextjs-programmatically-change-route/) — Changing Next.js routes from code (summary from the issue)

### Code and tools

- [a12n-server: A 'Ready-to-Launch' User and Authentication System](https://github.com/curveball/a12n-server) — A simple auth server following OAuth2 where it applies, with MFA via TOTP or WebAuthn/YubiKeys (summary from the issue)
- [ShellJS: Portable Unix Shell Commands for Node](https://github.com/shelljs/shelljs) — Portable Unix shell commands as a Node library, a common replacement for batch and shell scripts (summary from the issue)
- [Useful Tools for Parsing and Annotating PDFs in Node](https://spin.atomicobject.com/2021/05/04/tools-modifying-pdfs/) — Jing Fan reviews tools for parsing and annotating PDFs from Node (summary from the issue)
- [Meow 10.0: A Straightforward CLI App Helper](https://github.com/sindresorhus/meow) — A CLI helper where flags, help text and more are defined in one object (summary from the issue)
- [node-mssql 7.0: A Microsoft SQL Server Client for Node](https://github.com/tediousjs/node-mssql) — Cross-platform SQL Server client supporting two TDS drivers (summary from the issue)
- [Concurrently: Run Multiple Commands Concurrently](https://github.com/kimmobrunfeldt/concurrently) — Runs several commands at the same time from one script (summary from the issue)

### Other updated packages

- [Ghost 4.5.0](https://github.com/TryGhost/Ghost) — New release of the Node-based CMS (summary from the issue)
- [pnpm 6.3.0](https://github.com/pnpm/pnpm/releases/tag/v6.3.0) — Release of the fast, disk-efficient package manager (summary from the issue)
- [AutoCannon 7.3.0](https://github.com/mcollina/autocannon) — HTTP/1.1 benchmarking tool inspired by wrk (summary from the issue)
- [Mocha 8.4.0](https://github.com/mochajs/mocha/releases/tag/v8.4.0) — Release of the flexible test framework for Node and browsers (summary from the issue)
- [http-proxy-middleware 2.0](https://github.com/chimurai/http-proxy-middleware) — HTTP proxy middleware for Express, Connect and similar frameworks (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 14.17.0 LTS backports diagnostics channel, randomUUID and AbortController. · area: runtime
- [zx](https://github.com/google/zx) — Write shell scripts in JavaScript. · area: cli-terminal
- [TypeScript](https://devblogs.microsoft.com/typescript/announcing-typescript-4-3-rc/) — Typed JavaScript; 4.3 RC. · area: build-tooling
- [Deno](https://deno.com/blog/v1.10) — Runtime; 1.10 adds Web Storage. · area: runtime
- [a12n-server](https://github.com/curveball/a12n-server) — Ready-to-launch user and auth server with MFA. · area: security
- [shelljs](https://github.com/shelljs/shelljs) — Portable Unix shell commands. · area: cli-terminal
- [meow](https://github.com/sindresorhus/meow) — CLI helper; 10.0. · area: cli-terminal
- [mssql](https://github.com/tediousjs/node-mssql) — SQL Server client; 7.0. · area: databases-orms
- [concurrently](https://github.com/kimmobrunfeldt/concurrently) — Run commands concurrently. · area: cli-terminal
- [Ghost](https://github.com/TryGhost/Ghost) — Node CMS; 4.5.0. · area: web-frameworks
- [pnpm](https://github.com/pnpm/pnpm/releases/tag/v6.3.0) — Disk-efficient package manager; 6.3.0. · area: build-tooling
- [autocannon](https://github.com/mcollina/autocannon) — HTTP benchmarking; 7.3.0. · area: testing
- [mocha](https://github.com/mochajs/mocha/releases/tag/v8.4.0) — Test framework; 8.4.0. · area: testing
- [http-proxy-middleware](https://github.com/chimurai/http-proxy-middleware) — Proxy middleware; 2.0. · area: http-networking

## Worth learning next

- Server-side sessions versus JWTs for a Node API, including revocation and refresh strategies.
- Diagnostics channel and AbortController in Node 14+ for instrumentation and cancellation.
- Replacing brittle Bash deploy scripts with zx.

## Source

- Issue on the web: https://nodeweekly.com/issues/388
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/179666caedd49caa)
