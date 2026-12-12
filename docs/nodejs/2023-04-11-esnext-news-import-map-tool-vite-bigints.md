---
title: "ES.next News: Import map management tool; Vite 4.3 performance; set operations via bigints"
source: "ES.next News"
date: 2023-04-11
topic: nodejs
tags: [esnext-news, import-maps, vite, performance, bigint]
link: ""
gmail_thread: "1877074ed2ba11f0"
---

## Summary

The JSPM CLI relaunches as a package manager that writes import maps instead of filling node_modules. The issue also points to a benchmark showing Vite 4.3 is much faster than 4.2 and close to Turbopack, and a tip on using BigInt bitmasks for fast set operations.

## Key takeaways

- The JSPM CLI adds packages to a local import map much like `npm install`, respects package.json version ranges, and can map specifiers to node_modules, arbitrary URLs or CDNs.
- Vite 4.3 is much faster than 4.2.1 in the benchmark, and roughly level with Turbopack (sometimes ahead, sometimes behind).
- If every possible set element can be given an index, a BigInt can act as a bitmask, making set comparisons, unions and intersections very fast.

## Links

- [JSPM CLI relaunch](https://jspm.org/jspm-cli) — Guy Bedford's relaunched JSPM CLI, a package-management tool that generates and maintains import maps. (summary from the issue)
- [Vite 4.3 performance benchmark](https://gist.github.com/sapphi-red/db27f9c18ed31894e409224051119e1b) — A gist by sapphi-red comparing Vite 4.3 with Vite 4.2.1 and Turbopack. (summary from the issue)
- [Fast set operations via bigints](https://m.webtoo.ls/@lukastaegert/109882130362687971) — Lukas Taegert-Atkinson's Mastodon post on using BigInt bitmasks for high-performance set comparisons, merges and intersections. (summary from the issue)

## Packages and tools

- [JSPM CLI](https://jspm.org/jspm-cli) — Import-map package manager that maps packages to node_modules, URLs or CDNs. · area: build-tooling
- [vite](https://www.npmjs.com/package/vite) — Frontend build tool; 4.3 is much faster than 4.2. · area: build-tooling

## Worth learning next

- Bitmask techniques for permission flags and feature sets in backend code.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1877074ed2ba11f0)
