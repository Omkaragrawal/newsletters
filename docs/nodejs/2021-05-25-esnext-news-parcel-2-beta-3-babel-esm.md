---
title: "ES.next News: Parcel 2 beta 3; Babel moves to ESM; private field checks; code consistency in Node.js; interview TC39er Mike Samuel"
source: "ES.next News"
date: 2021-05-25
topic: nodejs
tags: [esnext-news, javascript, parcel, babel, esm, nodejs-architecture]
link: ""
gmail_thread: "179a3aa608ea67bf"
---

## Summary

Parcel 2 beta 3 rewrites its JavaScript compilation in Rust for a tenfold speed-up, and BigBinary describes helping move Babel's code base to ES modules. The issue also notes ergonomic brand checks shipping in Firefox 90, part 3 of Red Hat's Node.js reference architecture on code consistency, and a TC39er podcast with Mike Samuel.

## Key takeaways

- Parcel 2 beta 3 compiles JavaScript about 10x faster thanks to a new compiler written in Rust.
- Babel's own source is being converted to ES modules, a big migration for one of the most depended-on JavaScript projects.
- Ergonomic brand checks for private fields (`#x in obj`) ship in Firefox 90, so the feature is now in both V8 and SpiderMonkey.
- Red Hat's Node.js reference architecture series shares the team's recommendations; part 3 covers keeping code consistent across projects with linting and formatting conventions.
- Mike Samuel is interviewed in a 22-minute TC39er episode.

## Links

- [Parcel 2 beta 3: 10× faster JS compilation, implemented in Rust](https://v2.parceljs.org/blog/beta3/) — Parcel's blog post on the third beta of version 2 and its Rust-based compiler. (summary from the issue)
- [Helping Babel move to ECMAScript modules](https://bigbinary.com/blog/helping-babel-move-to-esm) — BigBinary on its work converting Babel to ES modules. (summary from the issue)
- [Ergonomic brand checks will ship with Firefox 90](https://spidermonkey.dev/blog/2021/05/18/ergonomic-brand-checks.html) — SpiderMonkey's post on shipping private field `in` checks. (summary from the issue)
- [Introduction to Node.js reference architecture, part 3: code consistency](https://developers.redhat.com/articles/2021/05/17/introduction-nodejs-reference-architecture-part-3-code-consistency) — Red Hat's guidance on keeping Node.js code consistent. (summary from the issue)
- [TC39er Podcast: interview with Mike Samuel](https://tc39er.us/posts/episode-11-mike-samuel/) — A 22-minute interview with TC39 member Mike Samuel. (summary from the issue)

## Packages and tools

- [parcel](https://www.npmjs.com/package/parcel) — Zero-config bundler; 2.0 beta 3 adds a Rust-based JS compiler that is about 10x faster. · area: build-tooling
- [@babel/core](https://www.npmjs.com/package/@babel/core) — JavaScript compiler whose code base is moving to ES modules. · area: build-tooling
- [SpiderMonkey](https://spidermonkey.dev/) — Firefox's JavaScript engine; ships ergonomic brand checks in Firefox 90. · area: runtime

## Worth learning next

- The rest of Red Hat's Node.js reference architecture series (logging, metrics, testing).
- Migrating a large CommonJS code base to ESM step by step.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/179a3aa608ea67bf)
