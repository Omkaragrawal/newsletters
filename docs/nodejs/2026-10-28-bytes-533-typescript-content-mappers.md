---
title: "Bytes: TypeScript Can Read Your Weird Files"
source: "Bytes"
date: 2026-10-28
topic: nodejs
tags: [bytes, typescript, javascript, tooling]
link: "https://bytes.dev/archives/533"
gmail_thread: "1a17ec28370e4928"
---

## Summary

Bytes #533 explains TypeScript 7.1 beta's "content mappers": a new plugin type that lets the compiler type-check non-TS files (.vue, .svelte, .astro, .sql, .html) by translating them into virtual TypeScript files, replacing the old approach of wrapping the compiler (vue-tsc) or building a Volar language server. The rest is a short roundup (TanStack's slimmer React runtime, Remix 3.1, Firefox 159) and a URLSearchParams spot-the-bug.

## Key takeaways

- Content mappers are registered in `tsconfig.json` against file extensions and run via `tsc --runExternalCode`.
- A mapper converts a matching file into a virtual TS file with span mappings back to the original, so errors, completions, hover and go-to-definition point at the right place in the source file.
- Practical use: typed `.sql` files (the reylo project uses it for query type inference), CSS modules, `.graphql` files, and framework component formats.
- Spot the bug: `URLSearchParams.set()` overwrites earlier values for the same key, so building `?tag=js&tag=ts` in a loop needs `append()` instead.
- Firefox 159 ships scroll-driven animations, making them available in all major browsers.

## Links

### The Main Thing

- [Announcing TypeScript 7.1 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1-beta/) — The 7.1 beta post: import attributes, source phase imports, an ES2026 target, a new structured API, performance gains over 7.0, and content mappers that let plugins map files such as `.vue` into TypeScript.
- [Reylo](https://reylo.dev/) — Colin McDonnell's engine that infers TypeScript types for imported `.sql` files from your live Postgres, MySQL, SQLite or SQL Server database, with a CLI that writes and runs migrations in a fixed order.
- [content-mapper-sample: html.ts](https://github.com/DanielRosenwasser/content-mapper-sample/blob/main/dhtml-content-mapper/src/html.ts) — Daniel Rosenwasser's sample mapper that scans HTML for inline `<script>` blocks and event-handler attributes and turns them into virtual JS/TS inputs mapped back to their positions in the HTML.

### Cool Bits

- [Introducing TanStack Redact](https://tanstack.com/blog/introducing-tanstack-redact) — A smaller, synchronous drop-in for React and React DOM in the browser that works with Start, Vite, Vinext and Next.js; 0.2.0 cuts client JS and CSS, with the trade-off that heavy renders can delay input.
- [webframe](https://github.com/tractordev/webframe) — A small Go tool that runs a web page like a command-line program by loading it in a hidden system webview wired to your terminal.
- [Remix v3.1.0](https://github.com/remix-run/remix/releases/tag/remix%403.1.0) — Release with faster server rendering, frame reload and prefetch options in `remix/component`, streaming multipart uploads with S3 storage, and an `ssr: false` option for mixins.
- [JPEG XL vs AVIF for web use-cases](https://jakearchibald.com/2026/jpeg-xl-vs-avif/) — Jake Archibald compares the two formats: AVIF is usually 15 to 25% smaller for photos and much smaller for illustrations, transparency and HDR, so default to AVIF 4:4:4 and test JPEG XL when files come out large.
- [Rune text vs native macOS text, pixel by pixel](https://jamesbox.exe.xyz/artifacts/rune-vs-macos-text/) — James Long measures glyph positions as identical but finds macOS text noticeably darker, mostly due to font smoothing, and explains what an exact match would require.
- [The Calculus of Interfaces](https://calculus-of-interfaces.vercel.app/) — Shu Ding turns a React dashboard layout into one mathematical function of its props, then uses it to analyse card visibility across device widths, smooth breakpoints and compress layout data with Fourier and wavelet methods.
- [Firefox 159 for developers (MDN)](https://developer.mozilla.org/en-US/docs/Mozilla/Firefox/Releases/159) — Release notes: scroll-driven animations on by default, legacy masonry syntax removed in favour of grid lanes, Sanitizer API parsing changes, new WebGL extensions and scoped custom element registries.
- [wterm](https://github.com/vercel-labs/wterm/) — Vercel Labs' experimental web terminal emulator that renders rows to the DOM so selection, find and screen readers work, with a Zig core compiled to WASM and an optional libghostty backend.
- [tstst](https://github.com/zzj3720/tstst) — Runs tsgo, the Go port of the TypeScript compiler, as type-level TypeScript and includes a compiler that turns those programs into native code; it passes tsgo's tests and runs about 7 to 8x slower than real tsgo.

## Packages and tools

- [typescript](https://www.npmjs.com/package/typescript) — TypeScript compiler; 7.1 beta adds content mappers, run with `tsc --runExternalCode`. · area: build-tooling
- [vue-tsc](https://www.npmjs.com/package/vue-tsc) — Wrapper around the TypeScript compiler for type-checking `.vue` files, the older approach content mappers replace. · area: build-tooling
- [@volar/typescript](https://www.npmjs.com/package/@volar/typescript) — Volar's TypeScript integration for building language servers over embedded languages. · area: build-tooling
- [Reylo](https://reylo.dev/) — Infers TypeScript types from raw `.sql` files against a live database and manages migrations. · area: databases-orms
- [TanStack Redact](https://tanstack.com/blog/introducing-tanstack-redact) — Smaller synchronous replacement for React and React DOM on the client. · area: frontend-ui
- [webframe](https://github.com/tractordev/webframe) — Run browser-dependent scripts from the command line through a hidden webview. · area: cli-terminal
- [remix](https://www.npmjs.com/package/remix) — Remix 3 web framework; 3.1 brings faster SSR, frame reload and prefetch options and streaming uploads. · area: web-frameworks
- [@wterm/core](https://www.npmjs.com/package/@wterm/core) — Core of wterm, a DOM-rendered terminal emulator for the web built in Zig and WASM. · area: cli-terminal
- [tstst](https://github.com/zzj3720/tstst) — Experimental port of the TypeScript compiler that runs inside TypeScript's type system. · area: build-tooling

## Worth learning next

- Typed SQL files in a Node.js/TypeScript backend (sqlc-style codegen vs content-mapper type inference).
- Multi-value query parameter handling in Express/Fastify handlers.

## Source

- Issue on the web: https://bytes.dev/archives/533
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a17ec28370e4928)
