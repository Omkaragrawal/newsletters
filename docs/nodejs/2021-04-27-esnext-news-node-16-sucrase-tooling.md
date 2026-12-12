---
title: "ES.next News: Node.js 16; alternative to Babel; non-JS-based JS tooling; TC39 meeting; Guy Bedford interview"
source: "ES.next News"
date: 2021-04-27
topic: nodejs
tags: [esnext-news, nodejs-releases, v8, build-tools, tc39]
link: ""
gmail_thread: "17913783f74492a2"
---

## Summary

Node.js 16 is out with V8 9.0, promise-based timers and Apple Silicon binaries. The issue also features Sucrase as a fast Babel alternative, a list of JavaScript tools written in other languages, Hemanth's notes on the 82nd TC39 meeting and a TC39er podcast with Guy Bedford of jspm and SystemJS.

## Key takeaways

- Node.js 16 upgrades V8 to 9.0, which brings RegExp match indices (the `d` flag).
- Promise-based timers are available from `timers/promises`, so you can write `await setTimeout(5000)` instead of wrapping a callback.
- Node.js 16 ships prebuilt binaries for Apple Silicon.
- Sucrase is a TypeScript-written alternative to Babel for development builds; its repo cites a benchmark where it is 1.84x faster than esbuild and 16.6x faster than Babel.
- A curated list tracks JavaScript tooling written in Go, Rust and other non-JS languages, such as esbuild and swc.

## Links

- [Node.js 16 available now](https://nodejs.medium.com/node-js-16-available-now-7f5099a97e70) — The Node.js release announcement for version 16. (summary from the issue)
- [V8 release v9.0](https://v8.dev/blog/v8-release-90) — Release notes for the V8 version that Node.js 16 ships. (summary from the issue)
- [RegExp match indices](https://2ality.com/2019/12/regexp-match-indices.html) — Axel Rauschmayer's explainer of the match indices feature highlighted in Node 16. (summary from the issue)
- [Sucrase: fast alternative to Babel](https://github.com/alangpierce/sucrase) — Repo for a fast compiler that handles only modern syntax transforms, with its benchmark against esbuild and Babel. (summary from the issue)
- [JavaScript tooling not written in JavaScript](https://github.com/RobinCsl/awesome-js-tooling-not-in-js) — A curated list of JavaScript tools implemented in other languages. (summary from the issue)
- [Updates from 82nd meeting of TC39 (19–22 April 2021)](https://dev.to/hemanth/updates-from-82nd-meeting-of-tc39-4032) — Hemanth's summary of proposal progress at the April 2021 TC39 meeting. (summary from the issue)
- [TC39 Podcast: Guy Bedford](https://tc39er.us/posts/episode-10-guy-bedford/) — A 19-minute TC39er episode with Guy Bedford, creator of jspm and SystemJS. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; v16 ships V8 9.0, `timers/promises` and Apple Silicon binaries. · area: runtime
- [V8](https://v8.dev/) — JavaScript engine; 9.0 is the version in Node.js 16. · area: runtime
- [sucrase](https://github.com/alangpierce/sucrase) — Fast Babel alternative for modern-syntax transforms, written in TypeScript. · area: build-tooling
- [awesome-js-tooling-not-in-js](https://github.com/RobinCsl/awesome-js-tooling-not-in-js) — Curated list of JS tools written in other languages. · area: build-tooling
- [JSPM](https://jspm.org/) — Import map and package CDN tooling by Guy Bedford. · area: build-tooling
- [SystemJS](https://github.com/systemjs/systemjs) — Module loader by Guy Bedford that brings import-map style loading to older browsers. · area: build-tooling

## Worth learning next

- Migrating callback timers to `timers/promises` and AbortSignal-based cancellation.
- Node.js release lines: when 16 became LTS and its end-of-life date.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17913783f74492a2)
