---
title: "ES.next News: Bun v0.5; manipulating URLs; speeding up JavaScript"
source: "ES.next News"
date: 2023-01-24
topic: nodejs
tags: [esnext-news, javascript, bun, performance, module-resolution]
link: ""
gmail_thread: "185e422332a53b4a"
---

## Summary

A three-story issue: Bun 0.5 adds workspaces and more Node.js API compatibility, a Builder.io post shows how the `URL` and `URLSearchParams` classes make URL handling safer, and Marvin Hagemeister continues his series on speeding up JavaScript tooling, this time module resolution.

## Key takeaways

- Bun 0.5 supports package.json workspaces, `node:dns`, `node:net`, `node:tls` and `node:readline`, custom WebSocket headers and the `HTTPS_PROXY`, `HTTP_PROXY` and `NO_PROXY` variables.
- Bun's test runner (`bun wiptest` at the time) keeps moving toward Jest compatibility.
- Build URLs with `new URL()` and edit query strings via `url.searchParams` instead of string concatenation, to avoid missing separators, unencoded values and stray whitespace.
- Module resolution sits under bundling, testing and linting alike; optimising it alone sped tools up by as much as 30%.

## Links

- [Bun v0.5](https://bun.sh/blog/bun-v0.5.0) — Bun release post listing workspaces, DNS and socket APIs, readline support, WebSocket headers, proxy variables and test-runner progress. (summary from the issue)
- [Safer URL reading and writing in modern JavaScript](https://www.builder.io/blog/new-url) — Steve Sewell shows the pitfalls of hand-built URLs and how the URL and URLSearchParams classes avoid them. (summary from the issue)
- [Speeding up the JavaScript ecosystem – module resolution](https://marvinh.dev/blog/speeding-up-javascript-ecosystem-part-2/) — Part two of Marvin Hagemeister's series, showing how faster module resolution can make JS tools up to 30% quicker. (summary from the issue)

## Packages and tools

- [Bun](https://bun.sh/) — JavaScript runtime and toolkit; 0.5 adds workspaces, node:dns/net/tls/readline and proxy environment variables. · area: runtime

## Worth learning next

- Replace string-built URLs in HTTP clients with `URL` and `URLSearchParams`.
- Profile module resolution in a slow Node.js test or lint run.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/185e422332a53b4a)
