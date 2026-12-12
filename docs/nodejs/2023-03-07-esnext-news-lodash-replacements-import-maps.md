---
title: "ES.next News: Lodash replacements; loading modules into web workers; types for JSON; import maps"
source: "ES.next News"
date: 2023-03-07
topic: nodejs
tags: [esnext-news, javascript, import-maps, web-workers, code-generation]
link: ""
gmail_thread: "186bc6d4726eb22f"
---

## Summary

The issue opens with a catalogue of vanilla JavaScript equivalents for every Lodash function. It also features Concurrent.js for calling modules loaded into web workers, quicktype for generating typed models from JSON samples or schemas, and the second part of SpiderMonkey's import-maps series.

## Key takeaways

- The "nolodash" catalogue on snap.js shows how to replace each Lodash function with plain modern JavaScript, useful when trimming dependencies.
- Concurrent.js loads a module into a web worker and lets you construct classes and call methods on it with `await`; its readme warns it is too early for real projects.
- quicktype generates strongly typed models and serializers from JSON, JSON Schema, TypeScript or GraphQL queries for over 20 languages, including TypeScript, Go, Rust and Java.
- Import maps have rules for validating entries, a resolution precedence and known limitations, covered in the SpiderMonkey deep dive.

## Links

- [Lodash replacements](https://thescottyjam.github.io/snap.js/#!/nolodash) — A catalogue of Lodash functions with roughly equivalent vanilla JavaScript snippets. (summary from the issue)
- [Concurrent.js](https://github.com/bitair-org/concurrent.js) — Library that dynamically loads modules into web workers and exposes them asynchronously to the main thread. (summary from the issue)
- [quicktype](https://github.com/quicktype/quicktype) — Repo for a generator of typed models and serializers from JSON, JSON Schema, TypeScript and GraphQL inputs. (summary from the issue)
- [JavaScript import maps, part 2: in-depth exploration](https://spidermonkey.dev/blog/2023/03/02/javascript-import-maps-part-2-in-depth-exploration.html) — SpiderMonkey's follow-up on validating import-map entries, resolution precedence and limitations. (summary from the issue)

## Packages and tools

- [lodash](https://www.npmjs.com/package/lodash) — Utility library; the issue links a catalogue of vanilla replacements for its functions. · area: utilities
- [Concurrent.js](https://github.com/bitair-org/concurrent.js) — Loads modules into web workers and calls them asynchronously; early, not production ready. · area: utilities
- [quicktype](https://github.com/quicktype/quicktype) — Generates typed models and serializers from JSON, JSON Schema, TypeScript and GraphQL for many languages. · area: data-validation

## Worth learning next

- Generate TypeScript types from sample webhook payloads with quicktype, then add runtime validation.
- Move CPU-heavy work off the main thread with worker_threads in Node.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/186bc6d4726eb22f)
