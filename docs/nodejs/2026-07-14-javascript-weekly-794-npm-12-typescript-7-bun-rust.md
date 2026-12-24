---
title: "JavaScript Weekly #794: npm 12, TypeScript 7, and Bun in Rust"
source: "JavaScript Weekly"
date: 2026-07-14
topic: nodejs
tags: [npm, typescript, bun, supply-chain, javascript-runtimes, tc39]
link: "https://javascriptweekly.com/issues/794"
gmail_thread: "19f61b1fe165a4d6"
---

## Summary

A big release week. npm 12 goes GA with install-time lifecycle scripts off by default, TypeScript 7.0 ships the Go-based compiler (though most users are told to stay on 6.0 until its API returns), and Bun's creator explains porting Bun from Zig to Rust with fleets of Claude Code agents, the basis of Bun 1.4. Also: Node.js 26.5 can import text files in ES modules, Next.js starts a formal security release program, the jscrambler npm package was hijacked, Vercel acquires the Better Auth team, and articles on Proxy/Reflect, polyfills, OT-based collaborative editing and ChatGPT's web stack.

## Key takeaways

- npm 12 stops running `preinstall`/`install`/`postinstall` scripts by default, closing the most common route for malicious packages; expect breakage in packages that build native code on install, and consider moving through 11.18.0 first.
- TypeScript 7.0's native compiler is about 10x faster, but without a full compiler API yet, tools that embed TypeScript keep users on 6.0 for now.
- Bun 1.4 is a Rust rewrite done largely by many Claude Code instances, about $165k of usage at API prices; a data point on large agent-driven ports.
- Node.js 26.5.0 adds importing text files via import attributes (the TC39 import-text proposal) and `blob.textStream()`.
- Supply chain: Socket flagged the compromised jscrambler releases within six minutes; pair npm 12's script default with a scanner that also checks runtime code.
- Next.js now announces security releases monthly on a schedule (first on July 20), so patch windows become plannable.

## Links

### Featured

- [TanStack npm download charts](https://tanstack.com/stats/npm) — Charts and compares npm package downloads over time, with preset sets like build tools and UI frameworks. (not read: fetch limit)
- [Rewriting Bun in Rust](https://bun.com/blog/bun-in-rust) — Jarred Sumner on porting the runtime from Zig to Rust with many Claude Code agents (~$165k at API prices); it becomes Bun 1.4. (not read: fetch limit)
- [npm v12: install-time security and granular token bypass-2FA deprecation](https://github.blog/changelog/2026-07-08-npm-install-time-security-and-gat-bypass2fa-deprecation/) — GitHub's changelog for npm 12 GA: lifecycle scripts off by default and other breaking changes. (not read: fetch limit)
- [npm CLI v12.0.0 release notes](https://github.com/npm/cli/releases/tag/v12.0.0) — The full list of breaking changes. (not read: fetch limit)
- [What npm 12 means in practice (Socket)](https://socket.dev/blog/npm-12) — Practical implications of the new defaults for projects and CI. (not read: fetch limit)
- [npm CLI v11.18.0](https://github.com/npm/cli/releases/tag/v11.18.0) — The suggested stepping-stone release before 12. (not read: fetch limit)

### In brief

- [TC39 July 2026 agenda](https://github.com/tc39/agendas/blob/main/2026/07.md) — Agenda for the 115th meeting. (not read: fetch limit)
- [Await Dictionary proposal](https://github.com/tc39/proposal-await-dictionary) — Awaiting an object of promises by key; aiming for Stage 3. (not read: fetch limit)
- [Decimal proposal](https://github.com/tc39/proposal-decimal/) — Exact decimal arithmetic for JavaScript, also on the agenda. (not read: fetch limit)
- [Map.take proposal](https://github.com/dcrousso/proposal-Map-take) — A proposal to read and remove a Map entry in one call. (not read: fetch limit)
- [Next.js security release program](https://nextjs.org/blog/next-security-release-program) — Monthly security announcements with scheduled releases, the first on July 20. (not read: fetch limit)
- [jscrambler supply chain attack (Socket)](https://socket.dev/blog/jscrambler-supply-chain-attack) — The weekend compromise of the jscrambler package and Socket's six-minute detection. (not read: fetch limit)
- [Porffor](https://porffor.dev/) — The ahead-of-time JavaScript compiler, now able to compile itself. (not read: fetch limit)
- [Vercel acquires Better Auth](https://vercel.com/blog/vercel-acquires-better-auth) — Vercel brings on the team behind the popular TypeScript auth library. (not read: fetch limit)

### Releases

- [Announcing TypeScript 7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/) — The final Go-powered compiler; many users should stay on 6.0 until the full API is back. (not read: fetch limit)
- [Node.js 26.5.0](https://nodejs.org/en/blog/release/v26.5.0) — Current line adds text imports in ESM via import attributes and `blob.textStream()`. (not read: fetch limit)
- [Import Text proposal](https://github.com/tc39/proposal-import-text) — The TC39 proposal behind Node's new text-file imports. (not read: fetch limit)
- [ESLint v10.7.0](https://eslint.org/blog/2026/07/eslint-v10.7.0-released/) — Minor ESLint release. (not read: fetch limit)

### Articles and videos

- [Proxy and Reflect: redefining how objects fundamentally work](https://piccalil.li/blog/proxy-and-reflect/) — Intercepting object internals, why Reflect exists, and a small reactive state system like Vue 3's. (not read: fetch limit)
- [Vue reactivity in depth](https://vuejs.org/guide/extras/reactivity-in-depth) — Vue's docs on Proxy-based reactivity. (not read: fetch limit)
- [In defense of polyfills](https://lea.verou.me/blog/2026/polyfills/) — Lea Verou answers claims that polyfilling is harmful, arguing ponyfills are just libraries and a polyfill-free web would stagnate. (not read: fetch limit)
- [Collaborative editing in Wordgard](https://marijnhaverbeke.nl/blog/collaborative-editing-wordgard.html) — Marijn Haverbeke's third design for collaborative editing in eleven years, still operational transformation rather than CRDTs. (not read: fetch limit)
- [Wordgard 0.1](https://marijnhaverbeke.nl/blog/wordgard-0.1.html) — Why and how he built the ProseMirror successor without LLMs and why it takes no pull requests. (not read: fetch limit)
- [Reverse engineering ChatGPT's web stack](https://performance.dev/chatgpt) — Teardown of ChatGPT's bundles and requests: React Router 7, TanStack Query, Radix and ProseMirror. (not read: fetch limit)
- [Playwright on GitHub Actions: a setup that actually runs fast](https://endform.dev/blog/playwright-github-actions) — Tuning Playwright CI runs. (not read: fetch limit)
- [Persistent page transitions with WebGPU and vanilla JS](https://tympanus.net/codrops/2026/06/30/building-persistent-page-transitions-with-webgpu-and-vanilla-javascript/) — Codrops tutorial. (not read: fetch limit)
- [SolidJS 2.0: a React developer's first look at signals and async](https://morello.dev/blog/solidjs-2-react-developers-first-look) — SolidJS 2.0 from a React viewpoint. (not read: fetch limit)

### Code and tools

- [LiteRT.js: Google's high-performance web AI inference](https://developers.googleblog.com/litertjs-googles-high-performance-web-ai-inference/) — JavaScript bindings for LiteRT to run models in the browser faster than TensorFlow.js. (not read: fetch limit)
- [LiteRT CodePen demo](https://codepen.io/LiteRT/pen/XJNNxZv) — In-browser image upscaling demo. (not read: fetch limit)
- [Babylon Lite](https://doc.babylonjs.com/lite/) — A smaller, faster, WebGPU-only rebuild of the Babylon.js 3D engine, with trade-offs. (not read: fetch limit)

### Elsewhere

- [FracturedJson](https://j-brooke.github.io/FracturedJson/) — JSON formatter for compact but readable output, with comment support. (not read: fetch limit)
- [Introducing Precursor (Cloudflare)](https://blog.cloudflare.com/introducing-precursor/) — Client-side verification that injects JS to collect behavioural signals like pointer movement for bot detection. (not read: fetch limit)
- [State of Devs 2026 survey](https://survey.devographics.com/en-US/survey/state-of-devs/2026) — Devographics' general developer survey. (not read: fetch limit)
- [The ~200ms life of an HTTP request](https://200ms.thenodebook.com/#act-0-prologue) — Scrolling visualisation of what happens during a request. (not read: fetch limit)

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — 12.0 GA: lifecycle scripts no longer run on install by default, plus other breaking changes. · area: build-tooling
- [typescript](https://www.npmjs.com/package/typescript) — 7.0 ships the Go-native compiler (about 10x faster), API still incomplete. · area: build-tooling
- [Bun](https://github.com/oven-sh/bun) — Runtime rewritten from Zig to Rust for 1.4. · area: runtime
- [Node.js](https://nodejs.org/en/blog/release/v26.5.0) — 26.5.0 adds text imports in ESM and `blob.textStream()`. · area: runtime
- [eslint](https://www.npmjs.com/package/eslint) — 10.7 released. · area: build-tooling
- [storybook](https://github.com/storybookjs/storybook/releases/tag/v10.5.0) — 10.5 released. · area: frontend-ui
- [Vite DevTools](https://github.com/vitejs/devtools/releases/tag/v0.4.0) — 0.4 released. · area: build-tooling
- [jscrambler](https://www.npmjs.com/package/jscrambler) — Obfuscation client hit by a supply chain attack. · area: security
- [Porffor](https://porffor.dev/) — Ahead-of-time JavaScript compiler, now self-hosting. · area: runtime
- [better-auth](https://www.npmjs.com/package/better-auth) — Framework-agnostic TypeScript auth library; team acquired by Vercel. · area: security
- [Ant](https://antjs.org/) — JavaScript runtime in C shipped as a 9 MB binary with fast cold starts; runs npm packages. · area: runtime
- [LiteRT.js](https://developers.google.com/edge/litert) — Browser bindings for Google's LiteRT on-device inference. · area: ai-llm
- [Babylon Lite](https://doc.babylonjs.com/lite/) — WebGPU-only lightweight 3D engine. · area: frontend-ui
- [fuse.js](https://www.npmjs.com/package/fuse.js) — Fuzzy search; 7.5 fixes scoring and ranking bugs, so result order may shift. · area: utilities
- [nanoid](https://www.npmjs.com/package/nanoid) — Tiny URL-safe ID generator; 6.0 makes `nanoid()` and `customAlphabet()` 4x faster. · area: utilities
- [Mantine Vue](https://mantine-vue.dev/getting-started) — Vue port of the Mantine component library. · area: frontend-ui
- [Wordgard](https://wordgard.net/) — Marijn Haverbeke's rich text editor and ProseMirror successor. · area: frontend-ui
- [FracturedJson](https://j-brooke.github.io/FracturedJson/) — Compact, readable JSON formatter. · area: utilities
- [TanStack npm stats](https://tanstack.com/stats/npm) — Package download trend charts. · area: utilities

## Worth learning next

- Upgrade a Node.js service to npm 12 in CI and list which dependencies relied on install scripts (native addons, prisma-style postinstalls).
- Watch Node's text-import support land in LTS and where it can replace `fs.readFile` for bundled templates or SQL files.

## Source

- Issue on the web: https://javascriptweekly.com/issues/794
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f61b1fe165a4d6)
