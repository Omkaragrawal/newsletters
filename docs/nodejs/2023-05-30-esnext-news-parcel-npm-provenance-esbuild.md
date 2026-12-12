---
title: "ES.next News: Parcel v2.9.0; npm provenance; try esbuild online"
source: "ES.next News"
date: 2023-05-30
topic: nodejs
tags: [esnext-news, bundlers, npm-provenance, supply-chain-security, ci-cd]
link: ""
gmail_thread: "1886ccc8dc627f28"
---

## Summary

Parcel 2.9.0 brings a new resolver with package exports support, ESM plugins and configs, an SWC minifier and incremental symbol propagation. NearForm explains how to build a simple, secure npm release pipeline that publishes provenance statements, and esbuild gets an online playground.

## Key takeaways

- Parcel 2.9.0 resolves package `exports`, accepts plugins and config files written as ES modules, and lets `.parcelrc` reference plugins by relative path instead of only npm packages.
- Parcel switches its default minifier from Terser to SWC, about 7x faster with similar or smaller output.
- Parcel's symbol propagation (which decides what can be tree-shaken) is now incremental, and build tracing shows time spent per phase and per plugin.
- npm provenance proves a package came from a specific commit and GitHub Actions workflow; add it to your existing pipeline or use NearForm's open-source Optic toolkit.
- esbuild has a browser-based "try" page for experimenting with its transforms and options.

## Links

- [Parcel v2.9.0](https://parceljs.org/blog/v2-9-0/) — Parcel's release post on the new resolver, ESM plugins and configs, relative plugin paths, the SWC minifier, incremental symbol propagation and build tracing. (summary from the issue)
- [npm provenance: How to get a simple and secure release pipeline](https://www.nearform.com/blog/npm-provenance-how-to-get-a-simple-and-secure-release-pipeline/) — NearForm shows how to generate provenance statements in a release pipeline, by hand or with its Optic toolkit. (summary from the issue)
- [Try esbuild online](https://esbuild.github.io/try/) — esbuild's in-browser playground. (summary from the issue)

## Packages and tools

- [parcel](https://www.npmjs.com/package/parcel) — Zero-config bundler; 2.9.0 adds package exports, ESM plugins and an SWC default minifier. · area: build-tooling
- [@swc/core](https://www.npmjs.com/package/@swc/core) — Rust-based compiler and minifier, now Parcel's default minifier. · area: build-tooling
- [terser](https://www.npmjs.com/package/terser) — JavaScript minifier Parcel replaced with SWC. · area: build-tooling
- [esbuild](https://github.com/evanw/esbuild) — Bundler with a new online playground. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Package manager supporting provenance statements from GitHub Actions. · area: security

## Worth learning next

- Set up a GitHub Actions release workflow that publishes internal packages with provenance.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1886ccc8dc627f28)
