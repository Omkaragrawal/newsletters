---
title: "ES.next News: JavaScript on WebAssembly; Node.js v16.5.0 with Web Streams; array method .at(); Vite frontend tooling; TC39…"
source: "ES.next News"
date: 2021-07-20
topic: nodejs
tags: [esnext-news, javascript, nodejs-releases, webassembly, web-streams, tc39]
link: ""
gmail_thread: "17ac493514887bc2"
---

## Summary

This issue is heavy on talks and podcasts: JS Party on running JavaScript on WebAssembly, Evan You on Vite and rethinking frontend tooling, and a TC39er interview with Yulia Startsev. On the news side it covers Node.js 16.5.0 with an experimental Web Streams API, V8's explainer for the `.at()` method, and a recap of the July 2021 TC39 meeting.

## Key takeaways

- Node.js 16.5.0 adds an experimental implementation of the WHATWG Web Streams API (`stream/web`), the same streams model browsers use.
- `.at()` gives arrays, strings and typed arrays relative indexing: `arr.at(-1)` returns the last element instead of `arr[arr.length - 1]`.
- JavaScript can run inside WebAssembly by compiling an engine to Wasm, which is the topic of the JS Party episode with Nick Fitzgerald.
- Vite's approach is to serve native ES modules in development and bundle only for production.
- The 84th TC39 meeting (July 2021) moved several proposals forward; the dev.to recap lists them by stage.

## Links

- [JS Party #183: JavaScript on WebAssembly](https://changelog.com/jsparty/183) — A 51-minute podcast episode about running JavaScript on top of WebAssembly. (summary from the issue)
- [Node.js v16.5.0](https://nodejs.org/en/blog/release/v16.5.0/) — Release notes for Node 16.5.0, whose headline is an experimental Web Streams API. (summary from the issue)
- [.at() method for relative indexing](https://v8.dev/features/at-method) — V8's feature explainer for the `.at()` method, which accepts negative indexes counted from the end. (summary from the issue)
- [Vite: rethinking frontend tooling](https://portal.gitnation.org/contents/vite-rethinking-frontend-tooling) — A 31-minute talk by Evan You on the ideas behind Vite. (summary from the issue)
- [Updates from the 84th meeting of TC39](https://dev.to/hemanth/updates-from-the-84th-meeting-of-tc39-c41) — Hemanth's summary of what happened to proposals at the July 2021 TC39 meeting. (summary from the issue)
- [TC39er podcast: episode 15 with Yulia Startsev](https://tc39er.us/posts/episode-15-yulia-startsev/) — A 27-minute interview with TC39 delegate Yulia Startsev. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 16.5.0 adds an experimental Web Streams API. · area: runtime
- [V8](https://v8.dev/) — JavaScript engine that ships the `.at()` method. · area: runtime
- [vite](https://github.com/vitejs/vite) — Frontend build tool built on native ES modules. · area: build-tooling

## Worth learning next

- Compare Node's classic streams with the Web Streams API in `stream/web`.
- Follow the TC39 proposal stages to know which features are safe to use.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17ac493514887bc2)
