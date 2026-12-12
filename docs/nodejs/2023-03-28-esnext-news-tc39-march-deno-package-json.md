---
title: "ES.next News: TC39 meeting March; esbuild v0.17.14; why package.json in Deno; `eslint-community` GitHub organization"
source: "ES.next News"
date: 2023-03-28
topic: nodejs
tags: [esnext-news, tc39, deno, esbuild, eslint]
link: ""
gmail_thread: "187285bfd4bbb690"
---

## Summary

The March 2023 TC39 meeting advanced explicit resource management and import attributes to stage 3, and `Promise.withResolvers()` entered stage 1. The issue also covers esbuild 0.17.14's CSS-nesting work, Deno's reasons for adding package.json support, and ESLint's new eslint-community organization for key ecosystem projects.

## Key takeaways

- Stage 3: explicit resource management (`using` declarations) and import attributes; stage 2: async context, `Float16Array` and `Iterator.range()`.
- Stage 1 additions include awaiting a dictionary of promises, decorators for method and constructor parameters, `Promise.withResolvers()` and time-zone canonicalization handling.
- esbuild 0.17.14 accepts TypeScript 5.0's `const` modifier in object types, starts lowering CSS nesting and removes redundant nesting selectors and duplicate selectors when minifying.
- Deno explains that package.json support is about better Node and npm compatibility, not a change of direction, and lays out its goals.
- ESLint created the eslint-community GitHub organization to host high-value ecosystem projects, after first donating to them.

## Links

- [Updates from the TC39 meeting in March 2023](https://dev.to/hemanth/updates-from-the-95th-tc39-meeting-ne5) — Hemanth's summary of proposal stage changes from the 95th TC39 meeting. (summary from the issue)
- [esbuild v0.17.14](https://github.com/evanw/esbuild/releases/tag/v0.17.14) — Release adding TS 5.0 const modifier support in object types and early CSS-nesting lowering and minification. (summary from the issue)
- [Why we added package.json support to Deno](https://deno.com/blog/package-json-support) — Ryan Dahl addresses concerns that Deno is drifting towards Node and outlines Deno's future goals. (summary from the issue)
- [Announcing the eslint-community GitHub organization](https://eslint.org/blog/2023/03/announcing-eslint-community-org/) — ESLint's post on a new home for important community plugins and tools. (summary from the issue)

## Packages and tools

- [esbuild](https://github.com/evanw/esbuild) — Bundler; 0.17.14 adds TS 5.0 const modifier support and CSS-nesting lowering. · area: build-tooling
- [Deno](https://deno.com/) — Runtime that now reads package.json for Node and npm compatibility. · area: runtime
- [eslint](https://www.npmjs.com/package/eslint) — Linter whose team launched the eslint-community organization. · area: build-tooling

## Worth learning next

- Explicit resource management (`using`) for closing DB connections and file handles.
- `Promise.withResolvers()` and where it replaces hand-rolled deferreds.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/187285bfd4bbb690)
