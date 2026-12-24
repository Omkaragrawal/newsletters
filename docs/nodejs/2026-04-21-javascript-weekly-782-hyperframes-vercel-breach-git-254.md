---
title: "JavaScript Weekly #782: Create videos with HTML and JavaScript via HyperFrames"
source: "JavaScript Weekly"
date: 2026-04-21
topic: nodejs
tags: [javascript, supply-chain, bun, node-releases, typescript, git]
link: "https://javascriptweekly.com/issues/782"
gmail_thread: "19db113cdbffb744"
---

## Summary

Issue #782 leads with HyperFrames, HeyGen's open-source framework for rendering video from HTML and JavaScript, and the April 2026 Vercel breach, where malware on a third-party AI tool vendor's machine led, through an OAuth grant and Google Workspace, to some customers' environment variables. Also: Node.js moving toward Temporal by default, Node.js 24.15.0 LTS stabilising `require(esm)`, Bun 1.3.13's much stronger test runner, untangling 15,000 circular dependencies in a TypeScript monorepo, the case for a vertical (domain-first) codebase, OWASP's npm security cheat sheet, and Git 2.54's new `git history` command and config-defined hooks.

## Key takeaways

- The Vercel breach chain was: infostealer on a Context.ai employee's machine, then a broad OAuth grant into a Vercel employee's Google Workspace, then Vercel internal systems, where non-sensitive environment variables could be decrypted. Rotate any secret not marked "sensitive", mark secrets as sensitive, and audit third-party OAuth grants in Workspace, since that weak link exists almost everywhere.
- Node.js 24.15.0 LTS marks `require(esm)` and the module compile cache as stable, moves `node:sqlite` to release candidate and adds `--max-heap-size`; Temporal is being enabled by default in Node builds, likely from Node 26.
- OWASP's npm checklist: set `ignore-scripts=true` and allowlist the few packages that need install scripts, install with `npm ci`, check that AI-suggested package names really exist (slopsquatting), scope internal packages to a private registry to block dependency confusion, and publish with trusted publishing (OIDC) instead of long-lived tokens.
- Group code by feature or domain ("vertical"), not by type (`components/`, `hooks/`, `utils/`): type folders scatter related code and blur ownership; enforce boundaries with monorepo packages or `eslint-plugin-boundaries`.
- `bun test` gains `--isolate`, `--parallel`, `--shard` and `--changed` (run only tests affected by recent changes), and the runtime uses about 5% less memory.
- Git 2.54 adds `git history` to reword or split commits, and lets hooks be defined in config at repo, user or system level, with several hooks per event.

## Links

- [HyperFrames](https://hyperframes.heygen.com/) — HeyGen's Apache-2.0 video tool: each scene is written as HTML, CSS and GSAP and rendered to video, with 200+ effects, templates and a CLI for local or cloud rendering; usable from coding agents such as Claude Code.
- [Remotion](https://www.remotion.dev/) — The React-based programmatic video framework that HyperFrames is a simpler, non-React alternative to. (not read: fetch limit)
- [HyperFrames block catalog](https://hyperframes.heygen.com/catalog/blocks/instagram-follow) — Example of the built-in blocks for common video elements. (not read: fetch limit)
- [HyperFrames compositions](https://hyperframes.heygen.com/concepts/compositions) — Docs on compositing existing video and audio clips into a render. (not read: fetch limit)
- [HyperFrames on GitHub](https://github.com/heygen-com/hyperframes#readme) — Source repository. (not read: fetch limit)
- [Vercel April 2026 security incident](https://vercel.com/kb/bulletin/vercel-april-2026-security-incident) — Attacker compromised Context.ai, a third-party AI tool, took over a Vercel employee's Google Workspace and Vercel accounts, pivoted internally and decrypted non-sensitive env vars for a limited set of customers; customers should rotate non-sensitive secrets, enable MFA, mark secrets sensitive, review logs and check Deployment Protection.
- [How a Roblox cheat and one AI tool brought down Vercel](https://webmatrices.com/post/how-a-roblox-cheat-and-one-ai-tool-brought-down-vercel-s-entire-platform) — Retells the chain from an infostealer bundled with a game cheat to broad OAuth access, arguing that convenience defaults and over-broad AI tool permissions made the breach avoidable.
- [Vercel recommendations](https://vercel.com/kb/bulletin/vercel-april-2026-security-incident#recommendations) — The remediation steps section of the same bulletin.

### In brief

- [Node.js PR: enable Temporal by default](https://github.com/nodejs/node/pull/61806) — Builds Node with Temporal on when `cargo` and `rustc` are found and adds a `--v8-disable-temporal-support` switch; it waited on a newer V8 and on Windows and x64 build fixes.
- [Node.js PR comment on Node 26 timing](https://github.com/nodejs/node/pull/62526#issuecomment-4282061307) — Comment suggesting Temporal lands in Node 26, expected the following week. (not read: fetch limit)
- [Salesforce Multi-Framework: build with React](https://developer.salesforce.com/blogs/2026/04/build-with-react-run-on-salesforce-introducing-salesforce-multi-framework) — Open-beta runtime that runs native React apps on Salesforce with auth and governance built in, GraphQL data access and Apex calls; beta apps can't yet go to production orgs.
- [crates.io moves to Svelte 5](https://blog.rust-lang.org/inside-rust/2026/04/17/crates-io-svelte-public-testing/) — The Rust registry's frontend is being ported from Ember.js to Svelte 5, with the new app open for public testing before it becomes the default.

### Releases

- [Node.js 24.15.0 (LTS)](https://nodejs.org/en/blog/release/v24.15.0) — Stabilises `require(esm)` and the module compile cache, makes `node:sqlite` a release candidate, and adds `--max-heap-size`, raw key formats for KeyObject, `fs.stat` `throwIfNoEntry`, socket TOS methods and test runner worker IDs.
- [Fable 5.0](https://github.com/fable-compiler/Fable/releases/tag/5.0.0) — F# to JavaScript (and other targets) transpiler adds .NET 10 and F# 10 support. (not read: fetch limit)
- [uuid 14.0](https://github.com/uuidjs/uuid) — RFC 9562 UUID generation, v1 to v7. (not read: fetch limit)

### Articles and videos

- [Evan You's State of Vue 2026 talk](https://www.youtube.com/watch?v=a9_Ud5MFTjU) — Annual address focused on the Vite ecosystem (Vite 8, Vite+ and Void) more than Vue, with Vapor Mode nearly ready. (not read: failed)
- [Vue 3.6.0 beta 1 (Vapor Mode)](https://github.com/vuejs/core/releases/tag/v3.6.0-beta.1) — Release bringing the compile-to-DOM Vapor Mode close to ready. (not read: fetch limit)
- [Announcing Vite 8](https://vite.dev/blog/announcing-vite8) — Vite 8 release post covered in the talk. (not read: fetch limit)
- [Vite+](https://viteplus.dev/) — VoidZero's unified toolchain product. (not read: fetch limit)
- [Void](https://void.cloud/) — VoidZero's deployment platform. (not read: fetch limit)
- [How I resolved 15K circular dependencies](https://stefanhaas.xyz/article/15k-circular-dependencies/) — A Microsoft engineer's retrospective on removing about 15,000 project-level cycles from a 7-million-line TypeScript monorepo, with ideas reusable in any large TS workspace. (not read: failed)
- [The vertical codebase](https://tkdodo.eu/blog/the-vertical-codebase) — Type-based folders scale badly (Sentry's 200+ file components folder); group by what the code does, often matching team ownership, keep shared code in its own vertical, and control coupling with explicit public interfaces and lint rules.
- [OWASP npm security cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/NPM_Security_Cheat_Sheet.html) — Checklist covering disabled lifecycle scripts, lockfile enforcement, typosquatting and slopsquatting checks, scoped internal packages against dependency confusion, trusted publishing, 2FA, granular tokens and regular audits.
- [How we made the Angular compiler faster using AI](https://voidzero.dev/posts/oxc-angular-compiler) — Two VoidZero developers built a very fast Angular compiler on Oxc with AI assistance. (not read: fetch limit)
- [Why I don't chain everything in JavaScript anymore](https://allthingssmitty.com/2026/04/20/why-i-dont-chain-everything-in-javascript-anymore/) — Long method chains versus a sequence of named steps that is easier to read and debug. (not read: fetch limit)
- [The scope of type guards and assertion functions](https://www.stefanjudis.com/today-i-learned/the-scope-of-type-guards-and-assertion-functions/) — Short TypeScript lesson on where narrowing from guards and assertion functions applies. (not read: fetch limit)

### Code and tools

- [Bun v1.3.13](https://bun.com/blog/bun-v1.3.13) — `bun test` adds `--isolate`, `--parallel`, `--shard` and `--changed`, the runtime uses about 5% less memory and installs stream faster. (not read: fetch limit)
- [Bun v1.3.12](https://bun.com/blog/bun-v1.3.12) — Adds headless browser automation with `Bun.WebView`, terminal Markdown rendering, an in-process `Bun.cron()` scheduler, async stack traces for native APIs, cgroup-aware parallelism, and faster `URLPattern` and `Glob.scan()`.
- [Animata](https://animata.design/) — 100+ animation-focused React components such as animated beams, spreading cards and a Slack-style intro. (not read: fetch limit)
- [officeParser](https://officeparser.harshankur.com/) — Parse docx, pptx, xlsx, odt and similar in browser or server; [repo](https://github.com/harshankur/officeParser). (not read: fetch limit)
- [Tiks](https://rexa-developer.github.io/tiks/) — Tiny procedural UI sounds (clicks, pops, pings) synthesised with the Web Audio API. (not read: fetch limit)

### Elsewhere

- [Highlights from Git 2.54](https://github.blog/open-source/git/highlights-from-git-2-54/) — New `git history` for rewording or splitting commits, and hooks defined in config files at repo, user or system level, several per event. (not read: fetch limit)
- [Vite on Rails without the proxy](https://evilmartians.com/chronicles/now-you-see-it-vite-on-rails-without-the-proxy) — Evil Martians' rails_vite brings Vite into the Rails asset pipeline. (not read: fetch limit)
- [GitHub fake stars investigation](https://awesomeagents.ai/news/github-fake-stars-investigation/) — Investigation of the paid "fake star" market that inflates GitHub project popularity. (not read: fetch limit)
- [DigitalOcean to Hetzner migration](https://isayeter.com/posts/digitalocean-to-hetzner-migration/) — A developer's move that cut the hosting bill by 84%. (not read: fetch limit)
- [Cloudflare cf CLI and local explorer](https://blog.cloudflare.com/cf-cli-local-explorer/) — Preview of a new unified `cf` CLI for Cloudflare services. (not read: fetch limit)

## Packages and tools

- [HyperFrames](https://github.com/heygen-com/hyperframes) — Render videos from HTML, CSS and JavaScript; non-React alternative to Remotion. · area: frontend-ui
- [Remotion](https://www.remotion.dev/) — Programmatic video with React. · area: frontend-ui
- [bun](https://github.com/oven-sh/bun) — JavaScript runtime; 1.3.13 adds parallel, sharded, isolated and changed-only test runs. · area: runtime
- [node](https://nodejs.org/en/blog/release/v24.15.0) — Node.js 24.15.0 LTS; stable `require(esm)` and compile cache, `--max-heap-size`. · area: runtime
- [Fable](https://github.com/fable-compiler/Fable) — F# to JavaScript transpiler; 5.0 adds .NET 10 and F# 10. · area: build-tooling
- [uuid](https://www.npmjs.com/package/uuid) — RFC 9562 UUIDs v1 to v7; 14.0. · area: utilities
- [eslint-plugin-boundaries](https://www.npmjs.com/package/eslint-plugin-boundaries) — Lint rules enforcing module boundaries between verticals. · area: build-tooling
- [animata](https://github.com/codse/animata) — Animated React components. · area: frontend-ui
- [officeparser](https://www.npmjs.com/package/officeparser) — Parse Office and OpenDocument formats in browser and Node. · area: utilities
- [Tiks](https://rexa-developer.github.io/tiks/) — Procedural UI sounds via Web Audio. · area: frontend-ui
- [TypeGPU](https://github.com/software-mansion/TypeGPU) — Type-safe WebGPU toolkit with shaders in TypeScript; 0.11. · area: frontend-ui
- [Shaka Player](https://github.com/shaka-project/shaka-player) — Adaptive DASH/HLS media playback; 5.1. · area: frontend-ui
- [TiddlyWiki](https://github.com/TiddlyWiki/TiddlyWiki5) — Self-contained JavaScript personal wiki; 5.4. · area: utilities
- [knip](https://www.npmjs.com/package/knip) — Find unused files, dependencies and exports; 6.6. · area: build-tooling
- [wasm-xlsxwriter](https://github.com/estie-inc/wasm-xlsxwriter) — Generate Excel files in browser or Node; 0.13. · area: utilities
- [React Three Fiber](https://github.com/pmndrs/react-three-fiber) — React renderer for Three.js; 9.6. · area: frontend-ui
- [np](https://github.com/sindresorhus/np) — A better `npm publish`; 11.2. · area: build-tooling
- [Git](https://github.blog/open-source/git/highlights-from-git-2-54/) — 2.54 adds `git history` and config-defined hooks. · area: devops-infra
- [rails_vite](https://evilmartians.com/chronicles/now-you-see-it-vite-on-rails-without-the-proxy) — Vite inside the Rails asset pipeline. · area: build-tooling
- [cf CLI](https://blog.cloudflare.com/cf-cli-local-explorer/) — Cloudflare's new unified CLI (preview). · area: cli-terminal

## Worth learning next

- Audit OAuth grants and secret classification in your own Google Workspace and deploy platform after the Vercel incident.
- `require(esm)` in Node 24 LTS: what it changes for CommonJS backends consuming ESM-only packages.
- Hardening npm installs in CI: `ignore-scripts`, `npm ci`, scoped registries and trusted publishing.

## Source

- Issue on the web: https://javascriptweekly.com/issues/782
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19db113cdbffb744)
