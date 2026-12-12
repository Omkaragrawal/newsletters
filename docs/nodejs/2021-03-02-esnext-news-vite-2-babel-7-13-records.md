---
title: "ES.next News: Vite 2.0; Babel 7.13.0; Tuples and Records; streams; displaying dates; JS performance"
source: "ES.next News"
date: 2021-03-02
topic: nodejs
tags: [esnext-news, javascript, build-tools, babel, streams, performance]
link: ""
gmail_thread: "177f34b121a1fddc"
---

## Summary

A tooling-heavy issue: Vite 2.0 is announced as a framework-agnostic frontend build tool, and Babel 7.13.0 adds Records and Tuples support, compiler assumptions and top-level targets. It also explains the Records and Tuples proposal, the Streams web API, showing dates in the user's time zone with Intl, and JavaScript performance costs beyond bundle size.

## Key takeaways

- Vite 2.0 is a rewrite that is no longer tied to Vue; it serves native ES modules in development and bundles with Rollup for production.
- Babel 7.13.0 can transform the Records and Tuples proposal, lets you declare "assumptions" about your code so it emits smaller output, and accepts a top-level `targets` option.
- Records (`#{}`) and Tuples (`#[]`) are a proposal for deeply immutable values compared by content, not by identity.
- The Streams API (readable, writable and transform streams) lets code process data in chunks as it arrives; Node later shipped the same web streams API.
- `Intl.DateTimeFormat` with the `timeZone` option formats dates in the user's local time zone without a date library.
- Bundle size is only one part of JavaScript performance; runtime costs such as parsing, execution and memory also matter.

## Links

- [Announcing Vite 2.0](https://dev.to/yyx990803/announcing-vite-2-0-2f0a) — Evan You's announcement of Vite 2.0, a build tool for frontend web development. (summary from the issue)
- [Babel 7.13.0: Records and Tuples, granular compiler assumptions, and top-level targets](https://babeljs.io/blog/2021/02/22/7.13.0) — Babel release post covering Records and Tuples support, compiler assumptions and top-level targets. (summary from the issue)
- [What are Tuples and Records in JavaScript?](https://www.webtips.dev/tuples-and-records-in-javascript/) — An introduction to the Records and Tuples proposal for immutable data structures. (summary from the issue)
- [Streams web API—definitive guide](https://web.dev/streams/) — Thomas Steiner's web.dev guide to readable, writable and transform streams. (summary from the issue)
- [How to display dates in your user's time zone with the Intl API](https://philna.sh/blog/2021/02/22/display-dates-in-your-users-time-zone/) — Phil Nash shows how to format dates for the user's time zone using Intl. (summary from the issue)
- [JavaScript performance beyond bundle size](https://nolanlawson.com/2021/02/23/javascript-performance-beyond-bundle-size/) — Nolan Lawson argues for measuring JavaScript performance costs other than download size. (summary from the issue)

## Packages and tools

- [vite](https://www.npmjs.com/package/vite) — Frontend build tool and dev server; 2.0 is framework-agnostic. · area: build-tooling
- [@babel/core](https://www.npmjs.com/package/@babel/core) — JavaScript compiler; 7.13.0 adds Records and Tuples, compiler assumptions and top-level targets. · area: build-tooling

## Worth learning next

- Web Streams in Node.js (`node:stream/web`) and how they interoperate with Node streams.
- Babel's `assumptions` option for smaller compiled output.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/177f34b121a1fddc)
