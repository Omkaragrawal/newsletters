---
title: "Bytes: The Spiritual Successor to JSX"
source: "Bytes"
date: 2026-04-30
topic: nodejs
tags: [typescript, jsx, frontend-frameworks, react, compilers]
link: "https://bytes.dev/archives/482"
gmail_thread: "19ddb06d7bc35811"
---

## Summary

Bytes #482 leads with TSRX (TypeScript Render Expressions), a new UI language from Dominic Gannaway, who has worked on the React and Svelte core teams and created Inferno and Ripple. TSRX is a compiler shipped as a Vite plugin that turns its syntax into idiomatic React, Solid or Ripple code. Its pitch is partly that coding agents write it more reliably, and partly that it removes long-standing JSX quirks: hooks inside conditionals, component-scoped styles in the same file, and statement-style templates with `if`/`else` and `try`/`pending`/`catch` async boundaries. The Cool Bits round up a file-tree renderer, Warp going open source, new agentic coding models, agent skills, a Preact meta-framework, RSC thoughts and Analog.js 2.5.

## Key takeaways

- TSRX treats a component as a block of statements rather than a function returning JSX, so conditionals, local variables and even `<style>` live inline; the compiler rewrites conditional hook calls into wrapper components so the React output stays valid under the rules of hooks.
- `try { ... } pending { ... } catch (e) { ... }` in TSRX maps to Suspense-style loading and error boundaries, which makes async UI read like ordinary control flow.
- New syntaxes are now being designed around what LLMs generate well, not only around human ergonomics; expect "agent-friendliness" to be a selling point for frameworks and APIs.
- Because TSRX compiles to existing frameworks, adopting it does not mean leaving the React or Solid runtime and ecosystem.
- Warp, the Rust terminal, has published its source on GitHub, and Matt Pocock has shared a public set of agent skills.

## Links

### The Main Thing

- [TSRX](https://tsrx.dev/) — Project site for TypeScript Render Expressions, a TypeScript-based UI language and Vite plugin that compiles to React, Solid or Ripple, with conditional hooks, single-file components and async boundaries. (not read: fetch limit)
- [Streaming pixels from the model](https://x.com/zan2434/status/2046982383430496444) — A post the issue cites as a joke that UIs may soon be generated as pixels by an LLM rather than written as code. (not read: failed)

### Cool Bits

- [Trees](https://trees.software/) — A new file-tree rendering library from the Pierre team. (not read: fetch limit)
- [Mastering tech lead management](https://cpojer.net/posts/mastering-tech-lead-management) — Christoph Nakazawa's (cpojer) older essay on being a tech lead manager, which the issue says reads like a description of software engineering in 2026, where engineers direct work more than write it. (not read: fetch limit)
- [warpdotdev/warp](https://github.com/warpdotdev/warp) — The Warp terminal's source code, now open source. (not read: fetch limit)
- [Poolside models](https://poolside.ai/models) — Poolside, the startup led by former GitHub CTO Jason Warner, released its own agentic coding models. (not read: fetch limit)
- [mattpocock/skills](https://github.com/mattpocock/skills) — Matt Pocock's collection of agent skills for coding agents. (not read: fetch limit)
- [Pracht](https://pracht.resynapse.dev/) — A full-stack framework built on Preact. (not read: fetch limit)
- [My thoughts on RSC: is it just serialization?](https://newsletter.daishikato.com/p/my-thoughts-on-rsc-is-it-just-serialization) — Daishi Kato (Waku, Jotai, Zustand) reflects on whether React Server Components are fundamentally a serialization format. (not read: fetch limit)
- [Analog.js 2.5](https://dev.to/analogjs/analogjs-25-runtime-i18n-fast-compilation-mode-hierarchical-content-and-more-3ocj) — Release post for the Angular meta-framework, adding runtime i18n, a fast compilation mode and hierarchical content. (not read: fetch limit)
- [The Last Software Engineer](https://www.epicproduct.engineer/the-last-software-engineer) — Kent C. Dodds' essay on how the software engineer's role changes as AI takes over writing code, pointing towards product engineering. (not read: fetch limit)

## Packages and tools

- [TSRX](https://tsrx.dev/) — TypeScript UI language and Vite plugin compiling to React, Solid or Ripple. · area: frontend-ui
- [Vite](https://www.npmjs.com/package/vite) — Frontend build tool that TSRX plugs into. · area: build-tooling
- [react](https://www.npmjs.com/package/react) — UI library; one of TSRX's compile targets. · area: frontend-ui
- [solid-js](https://www.npmjs.com/package/solid-js) — Fine-grained reactive UI library; a TSRX compile target. · area: frontend-ui
- [Ripple](https://github.com/trueadm/ripple) — Dominic Gannaway's TypeScript UI framework; a TSRX compile target. · area: frontend-ui
- [Trees](https://trees.software/) — File-tree rendering library. · area: frontend-ui
- [Warp](https://github.com/warpdotdev/warp) — Rust terminal with AI features; now open source. · area: cli-terminal
- [Poolside](https://poolside.ai/models) — Agentic coding models from Poolside. · area: ai-llm
- [mattpocock/skills](https://github.com/mattpocock/skills) — Reusable agent skills for coding agents. · area: ai-llm
- [Pracht](https://pracht.resynapse.dev/) — Full-stack Preact framework. · area: web-frameworks
- [preact](https://www.npmjs.com/package/preact) — Small React-compatible UI library that Pracht builds on. · area: frontend-ui
- [Analog.js](https://analogjs.org/) — Angular meta-framework; 2.5 adds runtime i18n and a fast compilation mode. · area: web-frameworks

## Worth learning next

- How React Server Components serialize data between server and client, and what that means for a Node.js backend serving them.
- Writing agent skills for your own repo conventions (compare Matt Pocock's set with what your team needs).
- How compilers like TSRX rewrite code to keep framework rules (rules of hooks) intact.

## Source

- Issue on the web: https://bytes.dev/archives/482
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ddb06d7bc35811)
