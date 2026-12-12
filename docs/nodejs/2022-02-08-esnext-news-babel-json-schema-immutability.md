---
title: "ES.next News: Babel 7.17.0; JSON Schema joins OpenJS Foundation; cost of immutability; retrying via fetch() and AbortSignal;…"
source: "ES.next News"
date: 2022-02-08
topic: nodejs
tags: [esnext-news, babel, json-schema, fetch, npm]
link: ""
gmail_thread: "17ed8590445d8d31"
---

## Summary

Babel 7.17.0 adds support for the new decorators proposal and the RegExp `/v` flag, and JSON Schema becomes an OpenJS Foundation project. The issue also covers the performance cost of immutability, a retry pattern built from `fetch()`, `AbortSignal` and `setTimeout()`, and a JS Party episode on the security and sustainability of npm packages.

## Key takeaways

- Babel 7.17.0 can transform the updated decorators proposal and the RegExp `/v` flag (set notation and properties of strings).
- JSON Schema has joined the OpenJS Foundation, giving the specification a neutral home alongside Node.js and other JS projects.
- Immutable updates create new objects on every change, which costs memory and CPU; it pays off for change detection but is not free in hot paths.
- A retry helper can combine `fetch()` with an `AbortSignal` for per-attempt timeouts and `setTimeout()` for delays between attempts.
- The JS Party episode (69 minutes) discusses what really lives in your package.json and the security and maintenance risks behind it.

## Links

- [Babel 7.17.0 released](https://babeljs.io/blog/2022/02/02/7.17.0.html) — Babel release post announcing support for the new decorators proposal and the RegExp `/v` flag. (summary from the issue)
- [JSON Schema joins OpenJS Foundation](https://openjsf.org/blog/2022/01/31/json-schema-joins-openjs-foundation/) — The OpenJS Foundation announces JSON Schema as a hosted project. (summary from the issue)
- [Immutability isn't free](https://swizec.com/blog/immutability-isnt-free/) — Swizec Teller looks at the performance cost of immutable data updates in JavaScript. (summary from the issue)
- [Using fetch(), AbortSignal, and setTimeout() to apply retry mechanics in JavaScript](https://www.bennadel.com/blog/4200-using-fetch-abortsignal-and-settimeout-to-apply-retry-mechanics-in-javascript.htm) — Ben Nadel builds request retries from fetch, abort signals and timers. (summary from the issue)
- [JS Party #210: What's in your package.json?](https://changelog.com/jsparty/210) — A podcast episode on the security and sustainability of npm packages and their dependencies. (summary from the issue)

## Packages and tools

- [Babel](https://babeljs.io/) — JavaScript compiler; 7.17.0 adds the new decorators proposal and the RegExp v flag. · area: build-tooling

## Worth learning next

- Write a small fetch wrapper with timeouts, retries and exponential backoff for calls to third-party APIs.
- Validate API request bodies with JSON Schema (for example with Ajv or Fastify's built-in schemas).

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17ed8590445d8d31)
