---
title: "ES.next News: MDN platform; limit Promise concurrency; Moment.js alternative; BigDecimal"
source: "ES.next News"
date: 2020-11-03
topic: nodejs
tags: [esnext-news, javascript, promises, dates, bigdecimal, mdn]
link: ""
gmail_thread: "1758e7642d4940f4"
---

## Summary

Mozilla explains the new platform MDN Web Docs is moving to. The issue also points to Pool, a `Promise.all()` alternative with a concurrency limit, Day.js as a small Moment.js-compatible date library, and a talk on the BigDecimal proposal for avoiding decimal rounding errors.

## Key takeaways

- MDN Web Docs was moving to a new platform, and Mozilla shared the details of how it would work.
- Pool behaves like `Promise.all()` but lets you cap how many tasks run at once.
- Day.js is a small date-time library with the same API as Moment.js, so it is an easy swap when cutting bundle size.
- The BigDecimal proposal aims to give JavaScript a decimal type that avoids floating-point rounding errors such as `0.1 + 0.2 !== 0.3`.

## Links

- [MDN Web Docs evolves! Lowdown on the upcoming new platform](https://hacks.mozilla.org/2020/10/mdn-web-docs-evolves-lowdown-on-the-upcoming-new-platform/) — Mozilla Hacks post describing the new platform behind MDN Web Docs. (summary from the issue)
- [Pool: Promise.all() but concurrency can be limited](https://github.com/ricokahler/pool) — The repo for a small helper that runs promises like `Promise.all()` with a maximum concurrency. (summary from the issue)
- [Day.js: small date-time library with same API as Moment.js](https://github.com/iamkun/dayjs) — The repo for a lightweight date library that mirrors Moment.js's API. (summary from the issue)
- [BigDecimal: Avoid rounding errors on decimals in JavaScript (22-min. video)](https://www.youtube.com/watch?v=EcFjcYGwgnU) — A 22-minute talk on the proposed BigDecimal type for exact decimal arithmetic. (summary from the issue)

## Packages and tools

- [pool](https://github.com/ricokahler/pool) — Promise.all() with a concurrency limit. · area: utilities
- [dayjs](https://github.com/iamkun/dayjs) — Small date-time library with a Moment.js-compatible API. · area: utilities

## Worth learning next

- Replace Moment.js with Day.js (or Temporal later) in a service to cut dependency size.
- Use integer minor units or a decimal library for money until a native decimal type exists.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1758e7642d4940f4)
