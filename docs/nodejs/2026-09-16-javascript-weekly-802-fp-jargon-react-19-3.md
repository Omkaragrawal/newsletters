---
title: "Functional programming jargon, mapped out"
source: "JavaScript Weekly"
date: 2026-09-16
topic: nodejs
tags: [javascript-weekly, javascript, typescript, npm-security, node-releases]
link: "https://javascriptweekly.com/issues/802"
gmail_thread: "1a0a675fae5b3a69"
---

## Summary

Issue #802 leads with an explorable map of functional programming terms, a drop-in TypeScript lib.dom replacement for newer web APIs, and React 19.3. Security items include attackers scanning for exposed Vite dev servers, the OpenJS CVE team pausing because of AI-generated report volume, and npm's new 72-hour hold after recovery-code sign-ins. Releases cover Node.js v26.8.2 and v24.21.0 (Undici security fixes), pnpm 12.4, Playwright 1.63 and Zod 4.6, plus articles on async/await semantics across languages and Shopify's move back to native mobile.

## Key takeaways

- Upgrade Node.js to v26.8.2 (Current) or v24.21.0 (LTS): both ship a security release of Undici, the engine behind Node's fetch.
- Vite dev servers exposed beyond localhost are being mass-scanned for a server.fs.deny bypass that leaks .env files; patched in Vite 7.3.2 and 8.0.5, so check versions and bind addresses.
- npm now puts a 72-hour security hold on any account after a recovery-code sign-in, which slows takeover-then-publish attacks.
- Zod 4.6 adds .validate(), a boolean check that skips building errors and is up to 35x faster than .safeParse().success on invalid input with compiled schemas; useful on hot request-validation paths.
- Playwright 1.63 lets tests declare a named lock so tests sharing a resource never run at the same time.
- Top-level await now works reliably in all major browsers with Safari 27's module loader rewrite.

## Links

### Featured

- [Functional Programming Jargon, mapped and explained](https://hemanth.github.io/functional-programming-jargon/) — An explorable map of FP concepts (currying, purity, functors, monads) showing how they relate, each with a definition and a JavaScript example. (not read: from issue text)
- [Modern Web Types](https://philipwalton.com/articles/modern-web-types/) — Why TypeScript's DOM types omit APIs shipped in only one engine, and a drop-in lib.dom replacement that adds them. (not read: from issue text)
- [React 19.3 released](https://react.dev/blog/2026/09/09/react-19-3) — Minor release making view transitions and Fragment Refs stable and adding Trusted Types support. (not read: from issue text)

### In brief

- [Mass scanning for exposed Vite endpoints](https://www.f5.com/labs/articles/cloud-takeover-mass-scanning-for-exposed-vite-endpoints-cve-2026-39364) — Attackers exploit a server.fs.deny bypass in unpatched Vite dev servers to read credentials from .env files. (not read: from issue text)
- [Safari 27 release notes](https://developer.apple.com/documentation/safari-release-notes/safari-27-release-notes) — Ships the module loader rewrite that fixes top-level await. (not read: from issue text)
- [Fixing top-level await in Safari](https://webkit.org/blog/18227/fixing-top-level-await-in-safari/) — WebKit's write-up of the module loader rewrite. (not read: from issue text)
- [TC39 September 2026 agenda](https://github.com/tc39/agendas/blob/main/2026/09.md) — Tokyo meeting with three iterator helper follow-ups up for Stage 4. (not read: from issue text)
- [Iterator join proposal](https://github.com/tc39/proposal-iterator-join) — Follow-up iterator helper up for Stage 4. (not read: from issue text)
- [Iterator includes proposal](https://github.com/tc39/proposal-iterator-includes) — Follow-up iterator helper up for Stage 4. (not read: from issue text)
- [Iterator chunking proposal](https://github.com/tc39/proposal-iterator-chunking) — Follow-up iterator helper up for Stage 4. (not read: from issue text)
- [The OpenJS Foundation CNA is taking a coordinated break](https://openjsf.org/blog/the-openjs-foundation-cna-is-taking-a-coordinated-break) — The CVE team pauses until October 6 due to burnout from a surge of AI-generated reports; actively exploited issues still get a response. (not read: from issue text)
- [npm extends recovery-code security holds to all accounts](https://github.blog/changelog/2026-09-09-npm-extends-recovery-code-security-holds-to-all-accounts/) — A 72-hour hold after any successful recovery-code sign-in. (not read: from issue text)

### Releases

- [pnpm 12.4](https://pnpm.io/blog/releases/12.4) — Manages Rust crates and Python packages alongside npm packages in one workspace. (not read: from issue text)
- [Playwright 1.63](https://github.com/microsoft/playwright/releases/tag/v1.63.0) — Named locks for tests that share a resource. (not read: from issue text)
- [Node.js v26.8.2](https://nodejs.org/en/blog/release/v26.8.2) — Current release with an Undici security update. (not read: from issue text)
- [Node.js v24.21.0](https://nodejs.org/en/blog/release/v24.21.0) — LTS release with an Undici security update. (not read: from issue text)
- [React Router 8.4](https://reactrouter.com/changelog#v840) — New minor release. (not read: from issue text)
- [Vite 8.3](https://github.com/vitejs/vite/releases/tag/v8.3.0) — New minor release. (not read: from issue text)
- [Moment.js 2.31.0](https://github.com/moment/moment/releases/tag/2.31.0) — Security release. (not read: from issue text)

### Articles and videos

- [A design space exploration of async/await](https://cel.cs.brown.edu/blog/design-space-async-await/) — A quiz showing one async/await example behaving differently in JavaScript, Rust, Python and Swift, then the design choices behind it. (not read: from issue text)
- [Native is now the future of mobile at Shopify](https://shopify.engineering/back-to-native) — Shopify rewrites its React Native apps in Swift and Kotlin because coding agents cut the cost of building twice. (not read: from issue text)
- [A deep dive into StyleX](https://flaviocopes.com/stylex/) — Hands-on tour of Meta's build-time atomic CSS library and why it suits coding agents. (not read: from issue text)
- [Nobody pays for open source: we can force them to](https://seldo.com/posts/nobody-pays-for-open-source-we-can-force-them-to/) — A former npm leader argues registries could be the lever for funding maintainers. (not read: from issue text)
- [Anecdotally, programmers dislike reduce](https://evanhahn.com/posts/2026-09-13-programmers-dislike-reduce/) — Theories on why reduce draws review complaints while map and filter do not. (not read: from issue text)

### Elsewhere

- [js13kGames 2026](https://js13kgames.com/2026/) — A record 317 games in 13KB each, with public repos. (not read: from issue text)
- [New things you should know about HTML in mid-2026](https://blog.master.dev/new-things-you-should-know-about-html-here-in-mid-2026/) — Roundup of new elements like geolocation and install, HTML-in-Canvas and select customisation. (not read: from issue text)
- [Inside the first Three.js conference in Paris](https://tympanus.net/codrops/2026/09/10/inside-the-first-three-js-conference-in-paris/) — Live-blog of both days. (not read: from issue text)
- [Tailwind is joining Shopify](https://tailwindcss.com/blog/tailwind-is-joining-shopify) — Tailwind CSS stays maintained and open source. (not read: from issue text)

## Packages and tools

- [modern-web-types](https://github.com/philipwalton/modern-web-types) — Drop-in lib.dom replacement adding web APIs shipped in any single browser engine. · area: build-tooling
- [react](https://www.npmjs.com/package/react) — 19.3 makes view transitions and Fragment Refs stable and adds Trusted Types support. · area: frontend-ui
- [vite](https://www.npmjs.com/package/vite) — 8.3 released; 7.3.2 and 8.0.5 patched the server.fs.deny bypass being scanned for. · area: build-tooling
- [pnpm](https://www.npmjs.com/package/pnpm) — 12.4 manages Rust crates and Python packages in the same workspace. · area: build-tooling
- [@playwright/test](https://www.npmjs.com/package/@playwright/test) — 1.63 adds named locks for tests sharing a resource. · area: testing
- [undici](https://www.npmjs.com/package/undici) — Node's HTTP client; security release bundled in Node v26.8.2 and v24.21.0. · area: http-networking
- [react-router](https://www.npmjs.com/package/react-router) — 8.4 released. · area: frontend-ui
- [moment](https://www.npmjs.com/package/moment) — 2.31.0 security release. · area: utilities
- [snapdom](https://snapdom.dev/) — Zero-dependency DOM-to-image capture; 3.0 adds incremental recapture, web font embedding and fromString(). · area: frontend-ui
- [Fallow](https://github.com/fallow-rs/fallow) — Rust binary that finds dead code, duplication, circular dependencies and complexity hotspots in JS/TS; pitched as a deterministic check in agent loops. · area: build-tooling
- [category-colors](https://github.com/ilikescience/category-colors) — Generates "least wrong" categorical chart palettes. · area: frontend-ui
- [StyleX](https://stylexjs.com/) — Meta's build-time atomic CSS from JS style objects. · area: frontend-ui
- [React DevTools 8.0](https://github.com/react/react/blob/main/packages/react-devtools/CHANGELOG.md#800) — Suspense tab on by default, Timeline profiler removed, DOM inspection shows the matching component. · area: frontend-ui
- [zod](https://www.npmjs.com/package/zod) — 4.6 adds .validate(), a fast boolean-only check. · area: data-validation
- [Javet](https://www.caoccao.com/Javet/) — 6.0 embeds the Node.js v26 runtime in the JVM. · area: runtime
- [parse-xml](https://rgrove.github.io/parse-xml/) — Fast, compliant XML parser; 5.0 is ESM-only. · area: utilities
- [n64js](https://github.com/hulkholden/n64js) — 1.0 of a Nintendo 64 emulator in pure JavaScript. · area: utilities

## Worth learning next

- Patching Node.js and Undici promptly: tracking security releases in CI
- Fast validation paths with Zod compiled schemas in Express or Fastify
- Hardening local dev servers (bind address, fs allowlists) and .env handling

## Source

- Issue on the web: https://javascriptweekly.com/issues/802
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0a675fae5b3a69)
