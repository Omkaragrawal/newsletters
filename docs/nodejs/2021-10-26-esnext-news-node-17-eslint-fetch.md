---
title: "ES.next News: Node.js 17; ESLint 8.10.0; fetch(); interview TC39er J. S. Choi; NodeConf Remote videos"
source: "ES.next News"
date: 2021-10-26
topic: nodejs
tags: [esnext-news, javascript, nodejs-releases, eslint, fetch, nodeconf]
link: ""
gmail_thread: "17cbcbdb7d4ba757"
---

## Summary

The lead story is the Node.js 17 release announcement. The issue also links an ESLint release with the new `no-unused-private-class-members` rule, a guide to retry, timeout and cancellation with `fetch()`, a TC39er interview with J. S. Choi and the video playlist from NodeConf Remote 2021.

## Key takeaways

- Node.js 17 became the new Current release in October 2021; as an odd-numbered line it never becomes LTS.
- The subject and blurb say "ESLint 8.10.0", but the linked post is the ESLint 8.1.0 release, which adds `no-unused-private-class-members`.
- `fetch()` has no built-in retry or timeout: implement timeouts with `AbortController` (abort after a timer) and retries with a loop or backoff around the call.
- NodeConf Remote ran 18-21 October 2021 and its talks are on YouTube.

## Links

- [Node.js 17 is here!](https://medium.com/the-node-js-collection/node-js-17-is-here-8dba1e14e382) — The Node.js project's announcement of the Node 17 release and its highlights. (summary from the issue)
- [ESLint v8.1.0 released](https://eslint.org/blog/2021/10/eslint-v8.1.0-released) — ESLint release post adding the `no-unused-private-class-members` rule plus bug fixes (the issue labels it 8.10.0). (summary from the issue)
- [Retry, timeout and cancel with fetch()](https://www.chrisarmstrong.dev/posts/retry-timeout-and-cancel-with-fetch) — Chris Armstrong shows how to add retries, timeouts and cancellation around `fetch()`. (summary from the issue)
- [TC39er podcast: episode 16 with J. S. Choi](https://tc39er.us/posts/episode-16-js-choi/) — A 32-minute interview with TC39 delegate J. S. Choi. (summary from the issue)
- [NodeConf Remote 2021 video playlist](https://www.youtube.com/playlist?list=PL0CdgOSSGlBbvNDKMs1RTA-NS-ZwtUm0G) — The YouTube playlist of talks from NodeConf Remote, 18-21 October 2021. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; version 17 released as the new Current line. · area: runtime
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; 8.1.0 adds no-unused-private-class-members. · area: build-tooling

## Worth learning next

- Wrap outgoing HTTP calls in Node services with timeouts and bounded retries.
- Check the Node.js release schedule to decide when to move from 14 or 16 LTS.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17cbcbdb7d4ba757)
