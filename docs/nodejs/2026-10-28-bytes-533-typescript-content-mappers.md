---
title: "Bytes: TypeScript Can Read Your Weird Files"
source: "Bytes"
date: 2026-10-28
topic: nodejs
tags: [bytes, typescript, javascript, tooling]
link: "https://bytes.dev/archives/533"
---

## Summary

Bytes #533 explains TypeScript 7.1 beta's "content mappers": a new plugin type that lets the compiler type-check non-TS files (.vue, .svelte, .astro, .sql, .html) by translating them into virtual TypeScript files, replacing the old approach of wrapping the compiler (vue-tsc) or building a Volar language server. The rest is a short roundup (TanStack's slimmer React runtime, Remix 3.1, Firefox 159) and a URLSearchParams spot-the-bug.

## Key takeaways

- Content mappers are registered in `tsconfig.json` against file extensions and run via `tsc --runExternalCode`.
- A mapper converts a matching file into a virtual TS file with span mappings back to the original, so errors, completions, hover and go-to-definition point at the right place in the source file.
- Practical use: typed `.sql` files (the reylo project uses it for query type inference), CSS modules, `.graphql` files, and framework component formats.
- Spot the bug: `URLSearchParams.set()` overwrites earlier values for the same key, so building `?tag=js&tag=ts` in a loop needs `append()` instead.
- Firefox 159 ships scroll-driven animations, making them available in all major browsers.

## Worth learning next

- Typed SQL files in a Node.js/TypeScript backend (sqlc-style codegen vs content-mapper type inference).
- Multi-value query parameter handling in Express/Fastify handlers.
