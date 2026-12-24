---
title: "Bytes: Nothing can kill jQuery"
source: "Bytes"
date: 2026-01-23
topic: nodejs
tags: [javascript, jquery, trusted-types, esm, unicode, bytes]
link: "https://bytes.dev/archives/456"
gmail_thread: "19be7fa070384972"
---

## Summary

Bytes #456 leads with jQuery 4.0, the library's first major release in almost ten years, released on its 20th birthday: it drops IE 10 and older, Edge Legacy and old mobile browsers, removes long-deprecated utilities, supports Trusted Types for strict CSP, and moves its source to ES modules built with Rollup. Cool Bits cover compiling JavaScript to C with Static Hermes, image-to-ASCII rendering, the 2025 Web Almanac, Dan Abramov's social filesystem, Svelte CVE patches, Chrome 144's geolocation element, bootstrapping Bun, early-stage team anti-patterns and the recurring dream of replacing developers. The Spot the Bug puzzle shows why `str.split("")` breaks emoji.

## Key takeaways

- jQuery 4.0 removes `jQuery.isArray`, `parseJSON`, `trim`, `type` and `now` in favour of native APIs, drops IE 10 and below (IE 11 goes in 5.0), and shrinks by more than 3 KB gzipped; run jQuery Migrate and read the 4.0 upgrade guide before upgrading.
- jQuery's manipulation methods now accept `TrustedHTML` and load most async scripts with `<script>` tags, so it works under `require-trusted-types-for` CSP instead of fighting it.
- `str.split("")` splits by UTF-16 code units and breaks surrogate pairs, so reversing "Hello, 👋!" produces garbage; use `Array.from(str)` or `[...str]` to iterate by code point (and `Intl.Segmenter` for full grapheme clusters).
- Static Hermes can compile a bundled JS library ahead of time into a native C object, which Rust can call through a small C++ wrapper with no JS VM or Node subprocess.

## Links

### The Main Thing

- [jQuery 4.0.0](https://blog.jquery.com/2026/01/17/jquery-4-0-0/) — Release post: drops IE 10 and older, Edge Legacy, old iOS/Firefox and Android Browser; removes deprecated utilities and array methods on the prototype; removes Deferreds and Callbacks from the slim build; follows W3C focus/blur order; adds Trusted Types; source moved from AMD to ES modules, built with Rollup; 3 KB+ smaller, slim build about 19.5 KB gzipped.
- [Usage statistics of JavaScript libraries](https://w3techs.com/technologies/overview/javascript_library) — W3Techs' survey of JavaScript library usage, cited to show how many websites still rely on jQuery. (not read: fetch limit)

### Cool Bits

- [Compiling JavaScript to C with Static Hermes](https://devongovett.me/blog/static-hermes.html) — Devon Govett compiles a Parcel-bundled Less.js ahead of time into a native C object, calls it from a C++ wrapper used by Rust, and runs it with no JS VM; an early proof of concept that hit problems with the React Compiler.
- [ASCII rendering](https://alexharri.com/blog/ascii-rendering) — Treating characters as pixels gives blurry edges; picking characters by visual shape (shape vectors matched to image cells, plus contrast boosting at boundaries) is sharper, with k-d trees, caching and GPU work for real-time speed.
- [Web Almanac 2025](https://almanac.httparchive.org/en/2025/) — HTTP Archive's yearly data-driven report on the state of the web across performance, JavaScript, security, accessibility and more. (not read: fetch limit)
- [A social filesystem](https://overreacted.io/a-social-filesystem/) — Dan Abramov argues social data should live in user-controlled repositories that apps read and write, like files, which is the premise of the AT Protocol; users can switch apps or hosts without losing content.
- [CVEs affecting the Svelte ecosystem](https://svelte.dev/blog/cves-affecting-the-svelte-ecosystem) — The Svelte team shipped patches for five CVEs across ecosystem packages; upgrade to the patched versions. (not read: fetch limit)
- [The geolocation HTML element](https://developer.chrome.com/blog/geolocation-html-element) — Chrome 144 adds a declarative HTML element for requesting location, changing how sites ask users for location permission. (not read: fetch limit)
- [Bootstrapping Bun](https://walters.app/blog/bootstrapping-bun) — Bradley Walters on bootstrapping the Bun runtime (building it from source without an existing Bun). (not read: fetch limit)
- [No management needed](https://www.ablg.io/blog/no-management-needed) — Antoine Boulanger on anti-patterns in early-stage engineering teams. (not read: fetch limit)
- [The recurring dream of replacing developers](https://www.caimito.net/en/blog/2025/12/07/the-recurring-dream-of-replacing-developers.html) — Stephan Schwab traces attempts since 1969 (COBOL, CASE tools, low-code, now AI) to replace developers and why they keep falling short. (not read: fetch limit)

## Packages and tools

- [jquery](https://www.npmjs.com/package/jquery) — DOM utility library; 4.0 drops old browsers and deprecated APIs, adds Trusted Types, ships ES module source. · area: frontend-ui
- [jquery-migrate](https://www.npmjs.com/package/jquery-migrate) — Plugin that flags removed or changed APIs while upgrading jQuery. · area: frontend-ui
- [Rollup](https://www.npmjs.com/package/rollup) — ES module bundler now used to package jQuery. · area: build-tooling
- [Static Hermes](https://github.com/facebook/hermes) — Ahead-of-time compiler mode of Meta's Hermes JS engine that emits native code. · area: runtime
- [Parcel](https://www.npmjs.com/package/parcel) — Zero-config bundler, being ported to Rust. · area: build-tooling
- [Less](https://www.npmjs.com/package/less) — CSS preprocessor used as the Static Hermes test case. · area: build-tooling
- [Bun](https://github.com/oven-sh/bun) — JavaScript runtime, bundler and package manager. · area: runtime
- [Svelte](https://www.npmjs.com/package/svelte) — UI framework; ecosystem packages patched for five CVEs. · area: frontend-ui
- [Temporal Playground](https://temporal-playground.vercel.app/) — Browser sandbox for trying the TC39 Temporal date/time API. · area: utilities
- [stfu](https://github.com/Pankajtanwarbanna/stfu) — Tiny app that plays back what it hears with a 2-second delay. · area: utilities

## Worth learning next

- Unicode handling in JavaScript: code units vs code points vs grapheme clusters, and `Intl.Segmenter`.
- Trusted Types and strict CSP for Node-rendered pages.
- The Temporal API as the replacement for `Date` in backend date handling.

## Source

- Issue on the web: https://bytes.dev/archives/456
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19be7fa070384972)
