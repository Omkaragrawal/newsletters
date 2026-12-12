---
title: "ES.next News: Bundler for Deno; import assertions; chaining errors; JSON modules; podcast with Yulia Startsev; interview TC39er Tab Atkins-Bittner"
source: "ES.next News"
date: 2021-06-22
topic: nodejs
tags: [esnext-news, javascript, deno, import-assertions, error-handling, json-modules]
link: ""
gmail_thread: "17a33dc6f5f052b1"
---

## Summary

Packup is a Parcel-inspired web app bundler for Deno. The rest of the issue is about proposals: V8's explainer of import assertions, Axel Rauschmayer on error cause (chaining errors) and JSON modules, plus podcasts with Mozilla's Yulia Startsev and TC39er Tab Atkins-Bittner.

## Key takeaways

- Packup bundles web applications for Deno and is modelled on Parcel's zero-config approach.
- Import assertions add a `assert { type: 'json' }` clause to imports so the host checks the module type before running it; V8 now supports them.
- JSON modules build on import assertions: `import config from './config.json' assert { type: 'json' }` loads JSON as a module.
- Error cause lets you write `throw new Error('Could not load config', { cause: err })`, so the original error travels with the new one.
- Yulia Startsev talks compilers, Firefox and TC39 work in a 70-minute JS Party episode.

## Links

- [Packup: web application bundler for Deno, inspired by Parcel](https://packup.deno.dev/) — Homepage of a Deno bundler for web apps. (summary from the issue)
- [ECMAScript proposal “import assertions”](https://v8.dev/features/import-assertions) — V8's feature explainer for import assertions. (summary from the issue)
- [ECMAScript proposal: Error cause (chaining errors)](https://2ality.com/2021/06/error-cause.html) — Axel Rauschmayer on the error cause proposal. (summary from the issue)
- [ECMAScript proposal: JSON modules](https://2ality.com/2021/06/json-modules.html) — Axel Rauschmayer on importing JSON as modules. (summary from the issue)
- [JS Party Podcast: Mozilla's Yulia Startsev on compilers, Firefox, TC39, and more](https://changelog.com/jsparty/180) — A 70-minute JS Party episode with Yulia Startsev. (summary from the issue)
- [TC39er Podcast: interview with Tab Atkins-Bittner](https://tc39er.us/posts/episode-14-tab-atkins-bittner/) — A 23-minute TC39er interview with Tab Atkins-Bittner. (summary from the issue)

## Packages and tools

- [Packup](https://packup.deno.dev/) — Parcel-inspired web application bundler for Deno. · area: build-tooling
- [Deno](https://deno.land/) — JavaScript/TypeScript runtime that Packup targets. · area: runtime
- [V8](https://v8.dev/) — JavaScript engine; supports import assertions. · area: runtime

## Worth learning next

- Importing JSON in Node ESM today (import attributes `with { type: "json" }` vs. `createRequire`).
- Logging error cause chains in Node services.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17a33dc6f5f052b1)
