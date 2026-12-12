---
title: "ES.next News: Vite 2.6.0; web streams; Retool"
source: "ES.next News"
date: 2021-10-05
topic: nodejs
tags: [esnext-news, javascript, build-tools, web-streams, fetch]
link: ""
gmail_thread: "17c509819a9e92ca"
---

## Summary

A two-item issue: the Vite 2.6.0 changelog, and a CSS-Tricks article on web streams now being available across browsers and Node.js, along with fetch for Node. The remaining slot is a sponsor.

## Key takeaways

- Vite 2.6.0 was released on 2021-09-29; the changes are listed in the Vite changelog.
- Web streams (ReadableStream, WritableStream, TransformStream) are becoming a common API across browsers, Node.js and other runtimes.
- Node.js has an experimental Web Streams implementation since 16.5.0, which makes code that streams data more portable between environments.
- The article also covers using `fetch` in Node.js, which at the time meant a library or experimental work rather than a stable built-in.

## Links

- [Vite 2.6.0 changelog](https://github.com/vitejs/vite/blob/main/packages/vite/CHANGELOG.md#260-2021-09-29) — The Vite changelog entry for the 2.6.0 release. (summary from the issue)
- [Web streams everywhere (and fetch for Node.js)](https://css-tricks.com/web-streams-everywhere-and-fetch-for-node-js/) — An article on the web streams API spreading to Node.js and other platforms, and on fetch for Node. (summary from the issue)

## Packages and tools

- [vite](https://github.com/vitejs/vite) — Frontend build tool and dev server; 2.6.0 released. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime with an experimental Web Streams API. · area: runtime

## Worth learning next

- Convert between Node.js streams and web streams with `Readable.toWeb()` and `Readable.fromWeb()`.
- Learn how fetch became built into Node.js and how it uses web streams for bodies.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17c509819a9e92ca)
