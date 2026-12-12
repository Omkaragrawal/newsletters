---
title: "ES.next News: Parcel v2.6.0; Lerna 5; processing Arrays non-destructively; managing local dependencies; converting libraries from Node.js to Deno"
source: "ES.next News"
date: 2022-05-31
topic: nodejs
tags: [esnext-news, parcel, lerna, deno, local-dependencies]
link: ""
gmail_thread: "1811a41e87a87acb"
---

## Summary

Parcel 2.6.0 and Lerna 5 are the releases of the week. 2ality compares `for-of`, `.reduce()` and `.flatMap()` for processing arrays without mutation, relative-deps offers an alternative to `npm link` for local dependencies, and EdgeDB explains how it converted its Node.js client library to Deno.

## Key takeaways

- Parcel 2.6.0 adds an error overlay for React, source maps during hot module reloading, and locally scoped variables in CSS modules.
- Lerna 5, announced with the Nx team now stewarding the project, updates outdated dependencies, deprecates support for Node.js 10 and 12, and improves local publishing of the Lerna repo.
- `for-of`, `.reduce()` and `.flatMap()` can each filter, map, expand, filter-map, summarise, find and check array elements; the 2ality post compares how.
- relative-deps installs dependencies from a local checkout and keeps them in sync, avoiding the limits of `npm link` and `yarn link`.
- EdgeDB "Denoified" its Node.js client with Deno's Node compatibility library and a codemod that adds `.ts` extensions to imports and replaces Node globals such as `process` and `Buffer` with imports.

## Links

- [Parcel v2.6.0](https://parceljs.org/blog/v2-6-0/) — Parcel's release post: React error overlay, HMR source maps and local CSS module variables. (summary from the issue)
- [Lerna v5.0.0 release](https://github.com/lerna/lerna/releases/tag/v5.0.0) — Release notes for Lerna 5 with updated dependencies and deprecated Node 10/12 support. (summary from the issue)
- [Processing Arrays non-destructively: for-of vs. .reduce() vs. .flatMap()](https://2ality.com/2022/05/processing-arrays-non-destructively.html) — A 2ality comparison of three ways to process arrays without changing them, with the same tasks implemented in each. (summary from the issue)
- [relative-deps](https://github.com/mweststrate/relative-deps) — Repo for a tool that manages local dependencies without the drawbacks of npm/yarn link. (summary from the issue)
- [How we converted our Node.js library to Deno (using Deno)](https://www.edgedb.com/blog/how-we-converted-our-node-js-library-to-deno-using-deno) — EdgeDB describes generating a Deno module from its Node.js client with minimal refactoring. (summary from the issue)

## Packages and tools

- [parcel](https://www.npmjs.com/package/parcel) — Bundler; 2.6.0 adds a React error overlay, HMR source maps and local CSS module variables. · area: build-tooling
- [lerna](https://www.npmjs.com/package/lerna) — Monorepo tool; v5 updates dependencies and deprecates Node 10/12. · area: build-tooling
- [relative-deps](https://github.com/mweststrate/relative-deps) — Installs and syncs dependencies from local checkouts instead of linking. · area: build-tooling
- [edgedb](https://www.npmjs.com/package/edgedb) — EdgeDB's client library for Node.js, now also generated for Deno. · area: databases-orms
- [Deno](https://deno.com/) — JavaScript/TypeScript runtime with a Node.js compatibility library. · area: runtime

## Worth learning next

- Compare relative-deps, `npm link` and workspaces for developing a library alongside an app.
- Look at codemods (jscodeshift or ts-morph) for large mechanical refactors such as adding import extensions.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1811a41e87a87acb)
