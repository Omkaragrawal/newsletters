---
title: "ES.next News: Parcel 2 (bundler); benchmark runner; Deno 1.15; Retool; Pino 7 (Node.js logger); import assertions"
source: "ES.next News"
date: 2021-10-19
topic: nodejs
tags: [esnext-news, javascript, bundlers, deno, logging, import-assertions]
link: ""
gmail_thread: "17c98b15fc75d8b1"
---

## Summary

The headline is Parcel 2, the bundler's stable release with plugins, faster builds, automatic code splitting and image optimisation. The issue also covers Tachometer for statistically rigorous browser benchmarks, Deno 1.15, Pino 7 with transports that run in a worker thread, and an explainer on import assertions for JSON and CSS modules.

## Key takeaways

- Parcel 2 is stable: it adds a plugin system, faster performance, automatic code splitting and image optimisation.
- Tachometer runs benchmarks in real browsers and reports results with statistical confidence, so you can tell real speed-ups from noise.
- Deno 1.15 adds new Web Crypto APIs, `deno uninstall`, `deno lint --watch` and a nested testing API (test steps).
- Pino 7 runs log transports in a `worker_thread`, so log formatting and shipping no longer block the main event loop.
- Import assertions use syntax like `import data from './data.json' assert { type: 'json' }` to load JSON or CSS modules safely.

## Links

- [Parcel v2](https://parceljs.org/blog/v2/) — The Parcel 2 release post covering plugins, performance, automatic code splitting and image optimisation. (summary from the issue)
- [Tachometer](https://github.com/Polymer/tachometer) — Repo for a benchmark runner for the web that gives statistically rigorous results. (summary from the issue)
- [Deno 1.15](https://deno.com/blog/v1.15) — Release post for Deno 1.15 with new crypto APIs, `deno uninstall`, `deno lint --watch` and nested tests. (summary from the issue)
- [Pino 7.0.0 and the worker_thread transport](https://www.nearform.com/blog/pino7-0-0-pino-transport-worker_thread-transport/) — NearForm introduces Pino 7 and its new transports that run in a worker thread. (summary from the issue)
- [ES.next: import assertions (JSON modules, CSS modules, …)](https://www.bram.us/2021/10/14/esnext-import-assertions-json-modules-css-modules/) — Bramus explains import assertions and how they enable JSON and CSS module imports. (summary from the issue)

## Packages and tools

- [parcel](https://parceljs.org/) — Zero-config bundler; v2 stable with plugins, code splitting and image optimisation. · area: build-tooling
- [tachometer](https://github.com/Polymer/tachometer) — Statistically rigorous benchmark runner for the web. · area: testing
- [Deno](https://deno.com/) — JavaScript/TypeScript runtime; 1.15 adds crypto APIs, deno uninstall, lint watch mode and nested tests. · area: runtime
- [pino](https://www.npmjs.com/package/pino) — Low-overhead JSON logger for Node.js; v7 adds worker_thread transports. · area: observability

## Worth learning next

- Move Pino log shipping to a transport in a worker thread in Node.js services.
- Benchmark performance changes with confidence intervals instead of single runs.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17c98b15fc75d8b1)
