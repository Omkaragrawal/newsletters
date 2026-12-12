---
title: "ES.next News: Build tool WMR; Snowpack v3.0; ESM for package maintainers; TC39 delegate Ujjwal Sharma"
source: "ES.next News"
date: 2021-01-19
topic: nodejs
tags: [esnext-news, javascript, build-tools, esm, npm, tc39]
link: ""
gmail_thread: "1771afffc1982aaf"
---

## Summary

An issue about the new wave of unbundled frontend build tools: a podcast with Preact's Jason Miller about WMR and the Snowpack 3.0 release. It also carries Sindre Sorhus's call for package maintainers to get ready for ES modules and a TC39er podcast interview with delegate Ujjwal Sharma.

## Key takeaways

- WMR is a small all-in-one development tool from the Preact team for building web apps on native ES modules.
- Snowpack 3.0 is a frontend build tool built around serving unbundled ES modules during development.
- Sindre Sorhus announced that his popular npm packages would move to pure ESM, so Node package authors and users should plan for `import` instead of `require()`.
- Moving a dependency to pure ESM means CommonJS consumers must either migrate to ESM or stay on the last CommonJS major version.
- The TC39er podcast interviews committee delegates; this episode features Ujjwal Sharma.

## Links

- [Preact's Jason Miller on the frontend build tool WMR](https://changelog.com/jsparty/158) — A 64-minute JS Party episode in which Jason Miller talks about WMR, Preact's build tool. (summary from the issue)
- [Snowpack v3.0](https://www.snowpack.dev/posts/2021-01-13-snowpack-3-0) — The release post for version 3.0 of the Snowpack frontend build tool. (summary from the issue)
- [Node.js package maintainers: Get ready for ESM!](https://blog.sindresorhus.com/get-ready-for-esm-aa53530b3f77) — Sindre Sorhus tells package maintainers to prepare for ES modules in Node.js as his packages move to ESM. (summary from the issue)
- [Interview with TC39 delegate Ujjwal Sharma](https://tc39er.us/posts/episode-9-ujjwal-sharma/) — A 22-minute TC39er podcast episode interviewing delegate Ujjwal Sharma. (summary from the issue)

## Packages and tools

- [WMR](https://github.com/preactjs/wmr) — Preact team's all-in-one development tool for modern web apps built on ES modules. · area: build-tooling
- [snowpack](https://www.npmjs.com/package/snowpack) — Frontend build tool that serves unbundled ES modules; version 3.0 released. · area: build-tooling
- [Preact](https://www.npmjs.com/package/preact) — Small React-compatible UI library whose team builds WMR. · area: frontend-ui

## Worth learning next

- How to publish a dual or pure ESM package with the `exports` field in package.json.
- How Node.js resolves ESM versus CommonJS (`"type": "module"`, `.mjs`, `.cjs`).

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1771afffc1982aaf)
