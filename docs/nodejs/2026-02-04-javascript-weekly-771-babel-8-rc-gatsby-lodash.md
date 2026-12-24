---
title: "JavaScript Weekly #771: Babel 8 RC arrives, Gatsby lives, Lodash resets"
source: "JavaScript Weekly"
date: 2026-02-04
topic: nodejs
tags: [babel, lodash, supply-chain-security, nodejs-releases, explicit-resource-management, weekly-digest]
link: "https://javascriptweekly.com/issues/771"
gmail_thread: "19c24c55c2f6c880"
---

## Summary

Issue 771 leads with four big ecosystem releases: Gatsby 5.16 with React 19 support, the final Babel 7 minor alongside a Babel 8 release candidate, Rspress 2.0, and Lodash 4.17.23 as a "security reset" for the still widely used library. It also covers the OpenClaw AI assistant's explosive growth, JSBin's multi-day outage, the OpenJS security report, Node 25.6.0 and Bun 1.3.8, a version-by-version benchmark of Node 16 to 25, explicit resource management with `using`, and an interview with Anders Hejlsberg. Elsewhere: GitHub may let maintainers disable or restrict PRs to fight low-quality contributions, OpenAI shipped a desktop Codex app, and Notepad++ disclosed a suspected state-sponsored hijack of its updates.

## Key takeaways

- Babel 7.29.0 is the last Babel 7 minor and adds async APIs to ease the move to Babel 8, which reached release candidate the same day: plan the Babel 8 migration now.
- Lodash 4.17.23 is a security-focused reset of a library many backends still depend on; check you are on it.
- Node 25.6.0 lets `async_hooks` skip Promise hooks to cut overhead and supports Unicode 17 URL parsing; a RepoFlow benchmark shows large performance jumps from Node 16 to 25, especially in 25.
- `using` (explicit resource management) calls `Symbol.dispose`/`Symbol.asyncDispose` at scope exit, replacing `try`/`finally` cleanup for streams, locks and observers.
- Supply chain keeps coming up: Notepad++ update hijack, the OpenJS security report, and "securing npm is table stakes" from Nicholas Zakas.
- Chrome DevTools can now throttle individual network requests, handy for testing how a slow dependency affects a page.

## Links

### Top stories

- [Gatsby v5.16 release notes](https://www.gatsbyjs.com/docs/reference/release-notes/v5.16/) — Adds React 19 and Node.js 24 support without breaking changes, so sites can stay on React 18; partial hydration is not compatible with React 19.
- [Gatsby "is not dead" discussion](https://github.com/gatsbyjs/gatsby/discussions/39062) — Maintainer discussion on the project's future. (not read: fetch limit)
- [Babel 7.29.0](https://babeljs.io/blog/2026/01/31/7.29.0) — The final Babel 7 minor: `data-targets` support in `@babel/standalone` and async API support to smooth the Babel 8 migration, released the same day as 8.0.0-rc.1.
- [Babel v8.0.0-rc.1](https://github.com/babel/babel/releases/tag/v8.0.0-rc.1) — Release candidate for Babel 8 after years of work. (not read: fetch limit)
- [Rspress 2.0](https://rspress.rs/blog/rspress-v2) — Major release of the Rust-powered, JavaScript-facing static site generator. (not read: fetch limit)
- [Inside Lodash's security reset](https://socket.dev/blog/inside-lodash-security-reset) — Socket's account of Lodash 4.17.23 as a security reset meant to give the library a longer future. (not read: fetch limit)
- [OpenClaw on GitHub](https://github.com/openclaw/openclaw) — Open source TypeScript AI assistant (formerly Clawdbot) that passed 150k stars in a week. (not read: fetch limit)
- [Moltbook](https://simonwillison.net/2026/Jan/30/moltbook/) — Simon Willison on a social network built for OpenClaw-style agents to use autonomously. (not read: fetch limit)

### In brief

- [Why JSBin went down for 3 days](https://remysharp.com/2026/02/02/js-bin-down-in-2026) — Remy Sharp's war story of the JSBin outage. (not read: fetch limit)
- [OpenJS security annual report 2025](https://openjsf.org/blog/openjs-security-annual-report-2025) — The OpenJS Foundation's yearly report on securing the JS ecosystem. (not read: fetch limit)
- [Angular default change detection change](https://github.com/angular/angular/discussions/66779) — Angular is changing components' default change detection strategy. (not read: fetch limit)
- [What's new in Astro, January 2026](https://astro.build/blog/whats-new-january-2026/) — Astro's monthly roundup. (not read: fetch limit)
- [What's new in Svelte, February 2026](https://svelte.dev/blog/whats-new-in-svelte-february-2026) — Svelte's monthly roundup. (not read: fetch limit)

### Releases

- [Node.js v25.6.0](https://nodejs.org/en/blog/release/v25.6.0) — `async_hooks` can skip Promise hooks to reduce overhead; URL parsing supports Unicode 17. (not read: fetch limit)
- [jQuery UI 1.14.2](https://blog.jqueryui.com/2026/01/jquery-ui-1-14-2-released/) — First update in over a year, now working with jQuery 4.0. (not read: fetch limit)
- [Bun v1.3.8](https://bun.com/blog/bun-v1.3.8) — Adds native Markdown parsing. (not read: fetch limit)
- [Astro 5.17](https://astro.build/blog/astro-5170/) — Astro minor release. (not read: fetch limit)
- [ESLint v10.0.0-rc.2](https://eslint.org/blog/2026/01/eslint-v10.0.0-rc.2-released/) — Second release candidate for ESLint 10. (not read: fetch limit)

### Articles and videos

- [A Percise Parser](https://thedailywtf.com/articles/a-percise-parser) — The Daily WTF on a hand-rolled number parser full of string splits and coercions that breaks on edge cases; use locale-aware APIs instead. (not read: fetch limit)
- [Node.js 16 to 25 benchmarks](https://www.repoflow.io/blog/node-js-16-to-25-benchmarks-how-performance-evolved-over-time) — RepoFlow benchmarks each Node version; some areas jump sharply (especially in 25), others gain modestly. (not read: fetch limit)
- [Explicit Resource Management in JavaScript](https://allthingssmitty.com/2026/02/02/explicit-resource-management-in-javascript/) — Matt Smith on `using` and `Symbol.dispose` for deterministic cleanup without `try`/`finally`. (not read: fetch limit)
- [7 learnings from Anders Hejlsberg](https://github.blog/developer-skills/programming-languages-and-frameworks/7-learnings-from-anders-hejlsberg-the-architect-behind-c-and-typescript/) — GitHub's interview with the creator of C# and TypeScript: why TypeScript exists, Microsoft politics and the Go port of the compiler. (not read: fetch limit)
- [My opinionated ESLint setup for Vue projects](https://alexop.dev/posts/opinionated-eslint-setup-vue-projects/) — Alexander Opalic's example-packed ESLint config. (not read: fetch limit)
- [Scroll-revealed WebGL gallery](https://tympanus.net/codrops/2026/02/02/building-a-scroll-revealed-webgl-gallery-with-gsap-three-js-astro-and-barba-js/) — Codrops tutorial with GSAP, Three.js, Astro and Barba.js. (not read: fetch limit)
- [Predicting Math.random() in Firefox using Z3](https://yurichev.com/blog/xorshift/) — Dennis Yurichev recovers xorshift PRNG state with an SMT solver, a reminder that `Math.random()` is not for security. (not read: fetch limit)
- [Securing npm is table stakes](https://changelog.com/podcast/674) — Changelog podcast with Nicholas C. Zakas on npm security. (not read: fetch limit)
- [Building a simple RSS aggregator with Astro](https://www.raymondcamden.com/2026/02/02/building-an-rss-aggregator-with-astro) — Raymond Camden's walkthrough. (not read: fetch limit)

### Elsewhere

- [GitHub discussion on low-quality contributions](https://github.com/orgs/community/discussions/185387) — GitHub is exploring letting maintainers disable PRs or restrict them to collaborators. (not read: fetch limit)
- [Throttle individual network requests in Chrome](https://developer.chrome.com/blog/throttle-individual-network-requests) — DevTools can now slow specific requests rather than the whole page. (not read: fetch limit)
- [Introducing the Codex app](https://openai.com/index/introducing-the-codex-app/) — OpenAI's desktop app for its coding agent, macOS only at launch. (not read: fetch limit)
- [Codex ported to Linux by Codex](https://x.com/robzolkos/status/2018412778965315965) — Someone used Codex to port the app to Linux. (not read: failed)
- [Notepad++ hijack incident update](https://notepad-plus-plus.org/news/hijacked-incident-info-update/) — The editor's update channel suffered a suspected state-sponsored hijack in 2025; check your install. (not read: fetch limit)

## Packages and tools

- [gatsby](https://www.npmjs.com/package/gatsby) — React static site framework; v5.16 adds React 19 and Node 24 support. · area: frontend-ui
- [@babel/core](https://www.npmjs.com/package/@babel/core) — JavaScript compiler; 7.29 is the last Babel 7 minor and 8.0.0-rc.1 is out. · area: build-tooling
- [Rspress](https://rspress.rs/) — Rust-powered static site generator; 2.0 is a major release. · area: build-tooling
- [lodash](https://www.npmjs.com/package/lodash) — Utility library; 4.17.23 is a security reset. · area: utilities
- [OpenClaw](https://github.com/openclaw/openclaw) — Open source TypeScript personal AI assistant. · area: ai-llm
- [Node.js 25.6.0](https://nodejs.org/en/blog/release/v25.6.0) — Current release with cheaper `async_hooks` and Unicode 17 URLs. · area: runtime
- [Bun 1.3.8](https://bun.com/blog/bun-v1.3.8) — Runtime release adding native Markdown parsing. · area: runtime
- [jquery-ui](https://www.npmjs.com/package/jquery-ui) — Legacy UI library; 1.14.2 supports jQuery 4.0. · area: frontend-ui
- [astro](https://www.npmjs.com/package/astro) — Content-site framework; 5.17 released. · area: frontend-ui
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; v10.0.0-rc.2. · area: build-tooling
- [@trpc/server](https://www.npmjs.com/package/@trpc/server) — End-to-end typesafe APIs; v11.9.0. · area: web-frameworks
- [lexical](https://www.npmjs.com/package/lexical) — Meta's extensible text editor framework; 0.40.0. · area: frontend-ui
- [reka-ui](https://www.npmjs.com/package/reka-ui) — Vue headless UI components (formerly Radix Vue); 2.8. · area: frontend-ui
- [Heat.js](https://github.com/williamtroup/Heat.js) — Interactive heat map, line and bar chart rendering; 5.0. · area: frontend-ui
- [croner](https://www.npmjs.com/package/croner) — Cron scheduling and expression evaluation; 10.0 brings full OCPS 1.4 compliance. · area: utilities
- [DayFlow](https://github.com/dayflow-js/calendar) — React calendar component with drag and drop and infinite scrolling. · area: frontend-ui
- [Tsonic](https://tsonic.org/) — TypeScript to C# transpiler for native .NET executables. · area: build-tooling
- [EmbedPDF](https://github.com/embedpdf/embed-pdf-viewer) — Framework-agnostic PDF viewer; 2.4. · area: frontend-ui
- [JavaScriptKit](https://github.com/swiftwasm/JavaScriptKit) — Swift framework for talking to JavaScript via WASM; v0.40. · area: utilities
- [stackblur-canvas](https://github.com/flozz/StackBlur) — Gaussian blur library; 3.0 moves to ESM. · area: frontend-ui
- [knip](https://www.npmjs.com/package/knip) — Finds unused files, dependencies and exports; 5.83. · area: build-tooling
- [jspdf](https://www.npmjs.com/package/jspdf) — Generate PDFs in JavaScript; 4.1. · area: utilities
- [qrcode.vue](https://www.npmjs.com/package/qrcode.vue) — Vue QR code component; 3.8. · area: frontend-ui
- [focus-trap](https://www.npmjs.com/package/focus-trap) — Traps keyboard focus within a DOM node; 8.0. · area: frontend-ui
- [svelteesp32](https://github.com/BCsabaEngine/svelteesp32) — Embeds Svelte, React, Angular or Vue frontends into ESP32 firmware. · area: build-tooling
- [Codex app](https://openai.com/index/introducing-the-codex-app/) — OpenAI's desktop coding-agent app. · area: ai-llm

## Worth learning next

- `using` and `Symbol.asyncDispose` for cleaning up DB connections and file handles in Node services.
- Auditing dependency supply chains (Lodash reset, update-channel hijacks, npm security).
- Benchmarking your own service across Node versions before upgrading.

## Source

- Issue on the web: https://javascriptweekly.com/issues/771
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c24c55c2f6c880)
