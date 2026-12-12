---
title: "Node Weekly #408: Is Node really 'hated'?"
source: "Node Weekly"
date: 2021-10-07
topic: nodejs
tags: [node-weekly, testing, web-streams, typescript, property-based-testing]
link: "https://nodeweekly.com/issues/408"
gmail_thread: "17c5bde0b90c6932"
---

## Summary

Yoni Goldberg's BASIC principles for clean JavaScript tests lead this issue, followed by Eleventy 1.0's first beta, a look at Web Streams across platforms, and a Hacker News thread asking why Node is disliked. Quick bits flag upcoming October security releases and the TypeScript 4.5 beta with Node ESM support, and tools include construct-js, leveldown, fast-check and kill-port.

## Key takeaways

- Keep tests short, flat and readable: the BASIC principles aim to cut complexity in JS and Node test suites.
- Node announced October 2021 security releases for two medium-severity issues across 12.x, 14.x and 16.x.
- TypeScript 4.5 beta brings ES module support for Node, a big step for dual or ESM-only packages.
- Node's streams can interoperate with the Web Streams API, which is only partly supported across runtimes.
- fast-check brings property-based testing to TypeScript and JavaScript; construct-js builds byte-level data structures such as a ZIP file.
- trash moves files to the system trash instead of deleting them and is now pure ESM; kill-port frees a port on any OS.

## Links

### Top stories

- [Writing Clean JavaScript Tests with the BASIC Principles](https://yonigoldberg.medium.com/fighting-javascript-tests-complexity-with-the-basic-principles-87b7622eac9a) — Yoni Goldberg's principles for shorter, cleaner and simpler test suites. (summary from the issue)
- [Eleventy 1.0 Beta 1 Released](https://www.11ty.dev/blog/eleventy-v1-beta/) — Beta of the Node static site generator that began as a JavaScript take on Jekyll. (summary from the issue)
- [Web Streams Everywhere (and Fetch for Node.js)](https://css-tricks.com/web-streams-everywhere-and-fetch-for-node-js/) — Ollie Williams on partial Web Streams support across platforms and how Node's streams fit in. (summary from the issue)
- [Ask HN: Why is Node.js 'Hated' So Much?](https://news.ycombinator.com/item?id=28728591) — A Hacker News thread with over 120 comments on criticism of Node. (summary from the issue)

### Quick bits

- [October 2021 Security Releases](https://nodejs.org/en/blog/vulnerability/oct-2021-security-releases/) — Advance notice of fixes for two medium-severity issues in Node 12.x, 14.x and 16.x. (summary from the issue)
- [Announcing TypeScript 4.5 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-4-5-beta/) — The beta of TypeScript 4.5, notable for ES module support in Node. (summary from the issue)
- [What's Up in the Node Community?](https://www.youtube.com/watch?v=6KPM1mHwXhA) — Red Hat's Michael Dawson and Stewart Addison discuss improving ARM builds and testing. (summary from the issue)

### Articles and videos

- [Sending iOS Push Notifications via APNs](https://blog.engineyard.com/ios-push-notifications-via-apns) — Sending iOS push notifications through APNs with a sample app and a simple Node script. (summary from the issue)
- [13 Advanced (but Useful) Git Techniques and Shortcuts](https://www.youtube.com/watch?v=ecK3EnyGD8o) — Fireship video of advanced git techniques. (summary from the issue)
- [Polymorphism Without Objects via Multimethods](https://blog.klipse.tech/javascript/2021/10/02/multimethod.html) — Yehonathan Sharvit shows polymorphism using multimethods instead of objects. (summary from the issue)

### Code and tools

- [construct-js](https://github.com/francisrstokes/construct-js) — Library for byte-level data structures, with an example that builds a .zip file in Node. (summary from the issue)
- [Leveldown](https://github.com/Level/leveldown) — Pure C++ Node bindings for Google's LevelDB key-value store. (summary from the issue)
- [Trash 8.0](https://github.com/sindresorhus/trash) — Moves files and folders to the trash on Windows, Linux and macOS; now pure ESM. (summary from the issue)
- [kill-port](https://github.com/tiaanduplessis/kill-port) — Kills the process listening on a given port on Unix, macOS and Windows. (summary from the issue)
- [actions/github-script](https://github.com/actions/github-script) — Write GitHub Actions steps that script the GitHub API in JavaScript. (summary from the issue)
- [emoji-regex](https://github.com/mathiasbynens/emoji-regex) — A regular expression matching all emoji-only symbols. (summary from the issue)
- [linq.js 4.0](https://github.com/mihaifm/linq) — A LINQ implementation for JavaScript. (summary from the issue)
- [fast-check](https://github.com/dubzzz/fast-check) — Property-based testing framework written in TypeScript. (summary from the issue)
- [Percollate](https://github.com/danburzo/percollate) — CLI tool that turns web pages into PDFs. (summary from the issue)

## Packages and tools

- [@11ty/eleventy](https://www.npmjs.com/package/@11ty/eleventy) — Static site generator; 1.0 beta. · area: frontend-ui
- [Node.js](https://nodejs.org/) — Runtime; October security releases announced for 12, 14 and 16. · area: runtime
- [typescript](https://www.npmjs.com/package/typescript) — 4.5 beta with Node ESM support. · area: build-tooling
- [construct-js](https://github.com/francisrstokes/construct-js) — Byte-level data structures. · area: utilities
- [leveldown](https://github.com/Level/leveldown) — LevelDB bindings. · area: databases-orms
- [trash](https://github.com/sindresorhus/trash) — Move files to the trash; 8.0. · area: cli-terminal
- [kill-port](https://github.com/tiaanduplessis/kill-port) — Kill a process by port. · area: cli-terminal
- [actions/github-script](https://github.com/actions/github-script) — Script the GitHub API in Actions workflows. · area: devops-infra
- [emoji-regex](https://github.com/mathiasbynens/emoji-regex) — Emoji-matching regex. · area: utilities
- [linq](https://github.com/mihaifm/linq) — LINQ for JavaScript; 4.0. · area: utilities
- [fast-check](https://github.com/dubzzz/fast-check) — Property-based testing. · area: testing
- [percollate](https://github.com/danburzo/percollate) — Web page to PDF CLI. · area: cli-terminal

## Worth learning next

- Property-based testing with fast-check for parsers and data transforms.
- TypeScript's node module resolution modes for ESM packages.

## Source

- Issue on the web: https://nodeweekly.com/issues/408
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17c5bde0b90c6932)
