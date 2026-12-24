---
title: "JavaScript Weekly #786: Dr. Axel's blog is gone (for now)"
source: "JavaScript Weekly"
date: 2026-05-20
topic: nodejs
tags: [javascript, npm, supply-chain, bun, nodejs-internals, coding-agents]
link: "https://javascriptweekly.com/issues/786"
gmail_thread: "19e4189b198b24cd"
---

## Summary

Issue #786 is dominated by npm supply-chain security: a GitHub engineer's RFC to make dependency install scripts opt-in, another Mini Shai-Hulud wave hitting 300+ packages, and TanStack's follow-up on hardening after its own compromise the week before. Also: Axel Rauschmayer pulled 2ality offline because of AI crawlers, Bun's AI-ported Rust rewrite was merged amid quality questions, Deno 2.8 and Angular 22 RC are close, Express got a new site, and TypeORM reached 1.0. Articles include Mark Erikson's coding-agent workflow, the free NodeBook guide to Node.js internals, and the TC39 ShadowRealm proposal.

## Key takeaways

- npm is the only major package manager that runs dependency `postinstall`-style scripts by default; an RFC from GitHub proposes making them opt-in, and tools like `npq` can audit packages (including install scripts) before you install them today.
- The May 19 Mini Shai-Hulud wave came from one hijacked maintainer account: 637 malicious versions across 317 packages, a `preinstall` hook that steals cloud, GitHub, npm, SSH and password-manager secrets and plants persistence; check lockfiles and rotate anything a build could reach.
- TanStack's post-incident hardening is a good checklist for any repo that publishes packages: remove GitHub Actions caches from release jobs, pin actions to commit SHAs, drop `pull_request_target`, disallow SMS 2FA, use pnpm 11's install delay, and gate `.github/` changes behind CODEOWNERS.
- Wasp's founder says a custom language was the wrong bet ("language was never the moat"); the value is a compiler that understands the whole app, so the spec is moving to TypeScript.
- TypeORM 1.0 shipped, and Express has a new site and refreshed v5 docs.

## Links

- [It's time for npm to make install scripts opt-in (RFC)](https://github.com/npm/rfcs/pull/868) — Jamie Magee's RFC arguing default-on lifecycle scripts are too big a security hole, with discussion of the compatibility trade-offs. (not read: fetch limit)
- [Mini Shai-Hulud strikes again: 314 npm packages compromised](https://safedep.io/mini-shai-hulud-strikes-again-314-npm-packages-compromised/) — SafeDep's write-up: a compromised maintainer account published 637 malicious versions across 317 packages (including `size-sensor` and `echarts-for-react`); the `preinstall` payload steals credentials, hijacks AI coding tools for persistence and runs a GitHub-based backdoor, and the post lists the exfiltration domain and clean-up steps.
- [Shai-Hulud: ongoing supply-chain attack (Socket)](https://socket.dev/blog/ongoing-supply-chain-attack-targets-crowdstrike-npm-packages) — Socket's coverage of the original self-propagating Shai-Hulud worm that this wave descends from. (not read: fetch limit)

### In brief

- [2ality](https://2ality.com/) — Axel Rauschmayer's long-running JavaScript blog, taken offline because AI crawlers were overwhelming it. (not read: fetch limit)
- [Axel Rauschmayer's books](https://payhip.com/rauschma) — His JavaScript and TypeScript books, still for sale here. (not read: fetch limit)
- [Earlier HN thread playing down the Bun rewrite](https://news.ycombinator.com/item?id=48019226) — Discussion from when the Rust port was described as an experiment. (not read: fetch limit)
- [Bun PR #30412: the Rust rewrite](https://github.com/oven-sh/bun/pull/30412) — The merged pull request that replaces much of Bun's Zig code with AI-ported Rust. (not read: fetch limit)
- [Bun issue #30719](https://github.com/oven-sh/bun/issues/30719) — An issue questioning the quality of the AI-ported Rust code. (not read: fetch limit)
- [Hacker News discussion of the merge](https://news.ycombinator.com/item?id=48150900) — Long thread on reviewing a million-line AI-generated change. (not read: fetch limit)
- [Deno 2.8 teaser](https://bsky.app/profile/deno.land/post/3mm6clkq5uc22) — Deno previews 2.8: better Node.js compatibility, `import defer` and TypeScript 6.0.3. (not read: failed)
- [The `<install>` element origin trial](https://developer.chrome.com/blog/install-element-ot) — Chrome and Edge are trialling an HTML element that renders a browser-trusted install button for PWAs. (not read: fetch limit)
- [A new look for Express](https://expressjs.com/en/blog/2026-05-18-a-new-look-for-express/) — Express launches a redesigned site and logo. (not read: fetch limit)
- [Express 5 installing guide](https://expressjs.com/en/5x/starter/installing/) — The refreshed getting-started docs for Express 5. (not read: fetch limit)

### Releases

- [Angular 22 RC](https://github.com/angular/angular/releases/tag/v22.0.0-rc.0) — Release candidate ahead of an early-June final. (not read: fetch limit)
- [Angular signal-based forms](https://angular.dev/guide/forms/signals/overview) — Guide to the new forms API built on signals, coming in v22. (not read: fetch limit)
- [OnPush as the default change detection](https://github.com/angular/angular/discussions/66779) — Discussion of making OnPush the default strategy. (not read: fetch limit)
- [Bun 1.3.14](https://bun.com/blog/bun-v1.3.14) — Adds `Bun.Image`, more HTTP/2 and HTTP/3 support and Node compatibility fixes. (not read: fetch limit)
- [ESLint Config Inspector 3.0](https://github.com/eslint/config-inspector) — Visual tool for understanding ESLint flat configs. (not read: fetch limit)
- [TypeORM 1.0 release notes](https://typeorm.io/docs/releases/1.0/release-notes/) — The ORM's first 1.0 release. (not read: fetch limit)
- [ESLint 10.4.0](https://eslint.org/blog/2026/05/eslint-v10.4.0-released/) — Minor ESLint release. (not read: fetch limit)
- [Relay 21.0](https://github.com/facebook/relay/releases/tag/v21.0.0) — New major of Meta's GraphQL client. (not read: fetch limit)
- [Rolldown 1.0.1](https://github.com/rolldown/rolldown/releases/tag/v1.0.1) — First patch after Rolldown 1.0. (not read: fetch limit)

### Articles and videos

- [Mark Erikson's agent setup, workflow and tools](https://blog.isquaredsoftware.com/2026/05/ai-thoughts-part-2-agent-workflow-tools/) — The Redux maintainer runs OpenCode through the CodeNomad web UI with a long-lived orchestrator session that spawns subtasks, keeps plans, progress logs and hand-off files in a separate `dev-plans` repo driven by a Bun script, commits by hand, and trims context with code-search, caching and pruning plugins.
- [OpenCode](https://opencode.ai/) — Open-source, JavaScript-based coding agent used in Mark's setup. (not read: fetch limit)
- [The NodeBook: an advanced guide to Node.js internals](https://www.thenodebook.com/) — Eight free chapters on how Node.js works underneath. (not read: fetch limit)
- [NodeBook: the event loop](https://www.thenodebook.com/node-arch/event-loop-intro#what-the-nodejs-event-loop-does) — Chapter on what the event loop does and its phases. (not read: fetch limit)
- [NodeBook: V8](https://www.thenodebook.com/node-arch/v8-engine-intro) — Chapter on what V8 does for Node. (not read: fetch limit)
- [NodeBook: streams](https://www.thenodebook.com/streams/foundation-of-streams) — Chapter on stream foundations. (not read: fetch limit)
- [NodeBook: module resolution](https://www.thenodebook.com/modules/resolution-algorithm) — Chapter on how `require`/`import` find files. (not read: fetch limit)
- [NodeBook: async/await](https://www.thenodebook.com/async-patterns/async-await) — Chapter on async/await under the hood. (not read: fetch limit)
- [Soon we can banish JavaScript to the ShadowRealm](https://css-tricks.com/soon-we-can-finally-banish-javascript-to-the-shadowrealm/) — Tour of the TC39 proposal for running code in an isolated realm with its own globals, useful for third-party scripts. (not read: fetch limit)
- [TC39 ShadowRealm proposal](https://github.com/tc39/proposal-shadowrealm) — The proposal repository. (not read: fetch limit)
- [Hardening TanStack after the npm compromise](https://tanstack.com/blog/incident-followup) — TanStack removed Actions caches from releases, pinned actions to commit hashes, dropped `pull_request_target`, banned SMS 2FA on npm and GitHub and moved to pnpm 11 for its install delay; next it plans required zizmor checks, CODEOWNERS on `.github/` and a restore-only cache.
- [TanStack npm supply-chain compromise postmortem](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem) — The original postmortem of the malicious releases published through TanStack's own pipeline. (not read: fetch limit)
- [The TanStack Start story (video)](https://www.youtube.com/watch?v=6moPS3AAbe4) — 40-minute interview with Tanner Linsley on competing with Next.js. (not read: failed)
- [Cross-document view transitions: the gotchas](https://css-tricks.com/cross-document-view-transitions-part-1/) — Pitfalls of view transitions between separate pages. (not read: fetch limit)

### Elsewhere

- [JSONRegistry proposal](https://es.discourse.group/t/jsonregistry-allows-branded-instances-in-regular-json/2569) — Andrea Giammarchi's idea for a registry that serialises and revives custom types in JSON. (not read: fetch limit)
- [Inventing a new language for web dev was a mistake (Wasp)](https://wasp.sh/blog/2026/05/13/new-language-for-web-dev-was-a-mistake) — Wasp's co-founder says the custom language scared developers off and made IDE support far harder; the real value is whole-app understanding at compile time, so the spec moves to TypeScript with the same behaviour.
- [Browsers treat big sites differently](https://denodell.com/blog/browsers-treat-big-sites-differently) — Firefox and Safari ship per-site interventions for popular sites. (not read: fetch limit)
- [Firefox webcompat interventions list](https://searchfox.org/firefox-main/source/browser/extensions/webcompat/data/interventions) — The source of Firefox's site-specific fixes. (not read: fetch limit)
- [The last six months in LLMs in five minutes](https://simonwillison.net/2026/May/19/5-minute-llms/) — Simon Willison's quick recap of recent model developments. (not read: fetch limit)

## Packages and tools

- [npq](https://github.com/lirantal/npq) — Wrapper that audits packages (including pre/post install scripts) before npm installs them. · area: security
- [orval](https://www.npmjs.com/package/orval) — Generates type-safe clients, hooks and mocks from OpenAPI v3 or Swagger v2 specs for React, Vue, Svelte, Solid, Hono or plain fetch. · area: build-tooling
- [brownies](https://www.npmjs.com/package/brownies) — One small API over cookies, localStorage, sessionStorage and IndexedDB, with typed values and change events. · area: frontend-ui
- [pica](https://www.npmjs.com/package/pica) — High-quality in-browser image resizing via WASM and Web Workers; v10 adds ESM, split builds and TypeScript. · area: frontend-ui
- [SVAR Calendar](https://svar.dev/blog/svar-calendar-for-react-svelte-vue/) — Calendar component for React, Svelte and Vue with an MIT core. · area: frontend-ui
- [Schedule-X](https://schedule-x.dev/) — Calendar and scheduling component; v4.6 released. · area: frontend-ui
- [fate](https://fate.technology/posts/fate-1.0) — New React data framework from Christoph Nakazawa, now 1.0. · area: frontend-ui
- [alien-signals](https://www.npmjs.com/package/alien-signals) — Very small push-pull signals library whose core was merged into Vue. · area: frontend-ui
- [critical](https://www.npmjs.com/package/critical) — Extracts and inlines above-the-fold CSS; v8.0. · area: build-tooling
- [sql-formatter](https://www.npmjs.com/package/sql-formatter) — Pretty-printer for SQL queries; v15.8. · area: utilities
- [shiki](https://www.npmjs.com/package/shiki) — Syntax highlighter; v4.1. · area: utilities
- [@reduxjs/toolkit](https://www.npmjs.com/package/@reduxjs/toolkit) — Redux Toolkit 2.12.0 (and React Redux 9.3). · area: frontend-ui
- [Vue language tools](https://github.com/vuejs/language-tools) — Vue editor tooling; v3.3. · area: build-tooling
- [typeorm](https://www.npmjs.com/package/typeorm) — TypeScript ORM, now 1.0. · area: databases-orms
- [express](https://www.npmjs.com/package/express) — Node.js web framework; new site, logo and docs. · area: web-frameworks
- [Bun](https://github.com/oven-sh/bun) — JavaScript runtime; 1.3.14 adds Bun.Image and more HTTP/2 and HTTP/3, and the Rust rewrite was merged. · area: runtime
- [Deno](https://github.com/denoland/deno) — JavaScript runtime; 2.8 brings Node compatibility work, `import defer` and TypeScript 6.0.3. · area: runtime
- [Rolldown](https://github.com/rolldown/rolldown) — Rust bundler behind Vite; 1.0.1. · area: build-tooling
- [ESLint](https://www.npmjs.com/package/eslint) — JavaScript linter; 10.4.0, plus Config Inspector 3.0. · area: build-tooling
- [Angular](https://github.com/angular/angular) — Frontend framework; v22 RC with signal forms and OnPush by default. · area: frontend-ui
- [Relay](https://github.com/facebook/relay) — GraphQL client for React; v21.0. · area: frontend-ui
- [OpenCode](https://opencode.ai/) — Open-source terminal coding agent. · area: ai-llm
- [zizmor](https://github.com/zizmorcore/zizmor) — Static analyser for GitHub Actions workflows; TanStack plans to require it on PRs. · area: security
- [Wasp](https://wasp.sh/) — Rails-like full-stack framework for Node, React and Prisma. · area: web-frameworks

## Worth learning next

- Lock down your own CI: SHA-pinned actions, no `pull_request_target` on forks, no shared caches in release jobs, and trusted publishing.
- Run `npm install --ignore-scripts` (or pnpm's allow-list) in CI and see what breaks.
- Read the NodeBook event-loop and streams chapters alongside your backend work.

## Source

- Issue on the web: https://javascriptweekly.com/issues/786
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e4189b198b24cd)
