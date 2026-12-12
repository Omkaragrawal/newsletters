---
title: "ES.next News: Learn ES modules in Node.js; inline caching and delete operator; Snowpack v1.7.0"
source: "ES.next News"
date: 2020-04-21
topic: nodejs
tags: [esnext-news, es-modules, nodejs, javascript-engines, build-tooling]
link: ""
gmail_thread: "1719ce9158a616e6"
---

## Summary

A three-item issue: an hour-long video in which Myles Borins teaches ECMAScript modules in Node.js, a WebKit post on how JavaScriptCore handles inline caching when properties are deleted, and the Snowpack 1.7.0 release with notes on the road to 2.0.

## Key takeaways

- Myles Borins, who worked on Node's ESM implementation, walks through using ES modules in Node.js in a 62-minute session.
- JavaScriptCore uses inline caches to speed up property access, and the `delete` operator interacts with them; the WebKit post explains how the engine keeps that fast.
- Snowpack 1.7.0 shipped as the project worked toward its 2.0 release.

## Links

- [Learn ECMAScript Modules in Node.js with Myles Borins](https://www.youtube.com/watch?v=qeCncjPWD1A) — A 62-minute video session teaching how ES modules work in Node.js. (summary from the issue)
- [Inline caching and the `delete` operator in JavaScriptCore](https://webkit.org/blog/10298/inline-caching-delete/) — A WebKit blog post on how JavaScriptCore's inline caching deals with deleted properties. (summary from the issue)
- [Snowpack v1.7.0 and the road to v2.0](https://github.com/pikapkg/snowpack/releases/tag/v1.7.0) — Release notes for Snowpack 1.7.0 with a look ahead to 2.0. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime whose ES module support is taught in the lead video. · area: runtime
- [JavaScriptCore](https://webkit.org/blog/10298/inline-caching-delete/) — WebKit's JavaScript engine, explained in the inline caching post. · area: runtime
- [snowpack](https://github.com/pikapkg/snowpack) — No-bundle build tool; 1.7.0 released on the way to 2.0. · area: build-tooling

## Worth learning next

- How hidden classes and inline caches make property access fast, and why `delete` can slow it down.
- Migrating a Node.js service from CommonJS to native ES modules.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1719ce9158a616e6)
