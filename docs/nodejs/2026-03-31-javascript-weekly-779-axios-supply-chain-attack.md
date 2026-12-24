---
title: "A new, major npm supply chain attack via Axios"
source: "JavaScript Weekly"
date: 2026-03-31
topic: nodejs
tags: [supply-chain, npm, security, dependency-management, webgpu]
link: "https://javascriptweekly.com/issues/779"
gmail_thread: "19d450ed36e2b0b8"
---

## Summary

Issue #779 leads with the compromise of Axios on npm: an attacker published versions that pulled in a malicious dependency carrying a remote access trojan, while Axios' own code stayed clean. With 100M+ weekly downloads, many projects are exposed through transitive dependencies. The issue also covers Transformers.js v4 moving to a WebGPU runtime, Node.js security releases for every supported line, a diagrammed explanation of the push-pull algorithm behind signals, npm workspaces, Trigger.dev replacing Node with Bun for 5x throughput, Knip v6 on oxc, Pretext for text layout, and news that GitHub will train on Copilot Free/Pro data by default from late April.

## Key takeaways

- The Axios attack shipped malware through a new dependency, not through Axios' code, so check lockfiles for the bad versions even if you never import Axios directly.
- Three cheap defences against this class of attack: pin exact dependency versions, block install scripts (default in pnpm and Bun, configurable in npm), and add a release cooldown so brand-new versions aren't installed immediately (`minimumReleaseAge` in npm, pnpm's supply-chain settings).
- Node.js shipped security releases on March 24, 2026 for v25.8.2, v24.14.1, v22.22.2 and v20.20.2; update every supported line you run.
- Trigger.dev reports 5x throughput after moving a service from Node.js to Bun, a data point for runtime choice on hot paths.
- GitHub Copilot Free/Pro/Pro+ interaction data (including inputs and snippets) will be used for model training by default from late April unless you opt out.

## Links

### Top stories

- [Axios compromised on npm: malicious versions drop a remote access trojan](https://www.stepsecurity.io/blog/axios-compromised-on-npm-malicious-versions-drop-remote-access-trojan) — StepSecurity's write-up of the compromised releases, the trojan-carrying dependency and an "am I affected" check. (not read: fetch limit)
- [Socket: Axios npm package compromised](https://socket.dev/blog/axios-npm-package-compromised) — A more accessible breakdown of the same incident. (not read: fetch limit)
- [Axios GitHub issue #10604](https://github.com/axios/axios/issues/10604) — Maintainer and community discussion of the compromise. (not read: fetch limit)
- [Pin your dependencies](https://maxleiter.com/blog/pin-dependencies) — Max Leiter's case for exact version pinning. (not read: fetch limit)
- [npm introduces minimumReleaseAge and bulk OIDC configuration](https://socket.dev/blog/npm-introduces-minimumreleaseage-and-bulk-oidc-configuration) — npm's new setting to delay installing freshly published versions. (not read: fetch limit)
- [pnpm supply chain security](https://pnpm.io/supply-chain-security) — pnpm's documented protections, including release-age limits and blocked build scripts. (not read: fetch limit)
- [Transformers.js v4.0.0 release](https://github.com/huggingface/transformers.js/releases/tag/4.0.0) — Hugging Face's library for running NLP, vision and audio models in JavaScript moves to a WebGPU runtime. (not read: fetch limit)
- [Transformers.js v4 demos](https://huggingface.co/collections/webml-community/transformersjs-v4-demos) — Live in-browser demos. (not read: fetch limit)
- [Voxtral real-time transcription on WebGPU](https://huggingface.co/spaces/mistralai/Voxtral-Realtime-WebGPU) — Speech-to-text demo running in the browser. (not read: fetch limit)
- [Qwen 3.5 on WebGPU](https://huggingface.co/spaces/webml-community/Qwen3.5-WebGPU) — Running a Qwen 3.5 model in the browser. (not read: fetch limit)
- [LFM2-VL real-time video captioning on WebGPU](https://huggingface.co/spaces/LiquidAI/LFM2-VL-WebGPU) — Vision-language captioning demo in the browser. (not read: fetch limit)

### Releases

- [Inertia.js v3 beta announcement](https://laravel.com/blog/inertiajs-v3-is-now-in-beta) — What changes in v3 of the glue between JS SPAs and server frameworks. (not read: fetch limit)
- [Node.js March 2026 security releases](https://nodejs.org/en/blog/vulnerability/march-2026-security-releases) — The vulnerabilities fixed across all supported release lines. (not read: fetch limit)
- [Node.js v25.8.2](https://nodejs.org/en/blog/release/v25.8.2) — Current line security release. (not read: fetch limit)
- [Node.js v24.14.1](https://nodejs.org/en/blog/release/v24.14.1) — LTS security release. (not read: fetch limit)
- [Node.js v22.22.2](https://nodejs.org/en/blog/release/v22.22.2) — LTS security release. (not read: fetch limit)
- [Node.js v20.20.2](https://nodejs.org/en/blog/release/v20.20.2) — LTS security release. (not read: fetch limit)
- [TanStack DB 0.6](https://tanstack.com/blog/tanstack-db-0.6-app-ready-with-persistence-and-includes) — Adds persistence, offline support and hierarchical data. (not read: fetch limit)
- [Astro 6.1](https://astro.build/blog/astro-610/) — Minor release of the content-site framework. (not read: fetch limit)
- [Mantine 9.0 changelog](https://mantine.dev/changelog/9-0-0/) — Major release of the React component library. (not read: fetch limit)
- [Ky 2.0 prerelease](https://github.com/sindresorhus/ky/releases/tag/v2.0.0-0) — First prerelease of the fetch-based HTTP client's v2. (not read: fetch limit)
- [CKEditor 48.0](https://github.com/ckeditor/ckeditor5/releases/tag/v48.0.0) — New major of the rich text editor. (not read: fetch limit)
- [pnpm 10.33](https://github.com/pnpm/pnpm/releases/tag/v10.33.0) — Package manager point release. (not read: fetch limit)

### Articles and videos

- [Signals: the push-pull based algorithm](https://willybrauner.com/journal/signal-the-push-pull-based-algorithm) — A diagrammed, from-scratch explanation of how signals propagate changes, the reactivity core of Solid, Vue and Angular. (not read: fetch limit)
- [Introducing Signals (Preact)](https://preactjs.com/blog/introducing-signals/) — Background on the signals model. (not read: fetch limit)
- [Your options for preloading images with JavaScript](https://macarthur.me/posts/preloading-images/) — Compares several ways to preload images on demand and their trade-offs. (not read: fetch limit)
- [A gentle intro to npm workspaces (with visuals)](https://wasp.sh/blog/2026/03/25/gentle-intro-npm-workspaces) — How workspaces link local packages in one repo and how npm hoists and deduplicates shared dependencies. (not read: fetch limit)
- [npm workspaces docs](https://docs.npmjs.com/cli/v8/using-npm/workspaces) — Official reference for workspaces. (not read: fetch limit)
- [I decompiled the White House's new app](https://blog.thereallo.dev/blog/decompiling-the-white-house-app) — Finds a cookie/paywall bypass injector and JavaScript loaded at runtime from a random user's GitHub Pages in a React Native app. (not read: fetch limit)
- [Building a scroll-reactive 3D gallery with Three.js](https://tympanus.net/codrops/2026/03/09/building-a-scroll-reactive-3d-gallery-with-three-js-velocity-and-mood-based-backgrounds/) — Codrops tutorial on a velocity-driven 3D gallery. (not read: fetch limit)
- [Why we replaced Node.js with Bun for 5x throughput](https://trigger.dev/blog/firebun) — Trigger.dev's account of moving a service to Bun. (not read: fetch limit)

### Code and tools

- [Pretext, by Simon Willison](https://simonwillison.net/2026/Mar/29/pretext/) — Notes on Cheng Lou's multiline text measurement and layout library and why it excited people about real-time web layouts. (not read: fetch limit)
- [Cheng Lou's Pretext announcement on X](https://x.com/_chenglou/status/2037713766205608234) — The launch post that drew 22M impressions. (not read: failed)
- [Pretext demos](https://chenglou.me/pretext/) — Live layout demos. (not read: fetch limit)
- [Knip v6](https://knip.dev/blog/knip-v6) — Knip moves to oxc for 2-4x faster unused-code detection, largely drop-in. (not read: fetch limit)
- [Semiotic choropleth map](https://semiotic.nteract.io/charts/choropleth-map/) — One of Semiotic's less common chart types. (not read: fetch limit)
- [Semiotic Sankey diagram](https://semiotic.nteract.io/charts/sankey-diagram) — Flow chart type. (not read: fetch limit)
- [Semiotic flow map](https://semiotic.nteract.io/charts/flow-map) — Geographic flow chart type. (not read: fetch limit)
- [Semiotic violin plot](https://semiotic.nteract.io/charts/violin-plot) — Distribution chart type. (not read: fetch limit)
- [numpy-ts 1.2](https://github.com/dupontcyborg/numpy-ts/releases/tag/v1.2.0) — Reaches about 50% of native NumPy performance and adds Float16. (not read: fetch limit)
- [RxDB 17.0 release notes](https://rxdb.info/releases/17.0.0.html) — New major of the local-first reactive database. (not read: fetch limit)

### Elsewhere in the ecosystem

- [IntelliJ IDEA adds free JS/TS support](https://blog.jetbrains.com/idea/2026/03/js-ts-free-support/) — Core JavaScript and TypeScript features no longer need an Ultimate subscription. (not read: fetch limit)
- [Next.js across platforms](https://nextjs.org/blog/nextjs-across-platforms) — Vercel's Adapter API lets OpenNext, Netlify, Cloudflare, AWS Amplify and Google Cloud adapt Next.js apps to their platforms. (not read: fetch limit)
- [Updates to GitHub Copilot interaction data usage policy](https://github.blog/news-insights/company-news/updates-to-github-copilot-interaction-data-usage-policy/) — Copilot Free/Pro/Pro+ data will train models by default from late April, with an opt-out. (not read: fetch limit)
- [Copilot edited an ad into my PR](https://notes.zachmanson.com/copilot-edited-an-ad-into-my-pr/) — A developer found Copilot inserted promotional text into a pull request. (not read: fetch limit)
- [GitHub's Martin Woodward on the Copilot PR ad](https://x.com/martinwoodward/status/2038612131084464521) — Explains the cause and says the behaviour was disabled. (not read: failed)
- [CodingFont](https://www.codingfont.com/) — Pick a programming font through a bracket-style faceoff. (not read: fetch limit)

## Packages and tools

- [axios](https://www.npmjs.com/package/axios) — Popular HTTP client; malicious versions were published with a trojan-carrying dependency (check your lockfile). · area: http-networking
- [@huggingface/transformers](https://www.npmjs.com/package/@huggingface/transformers) — Transformers.js v4: runs Hugging Face models in browser and JS with a WebGPU runtime. · area: ai-llm
- [Inertia.js](https://inertiajs.com/) — Glue between React, Vue and Svelte SPAs and server frameworks like Laravel, Rails and Django; v3.0 released. · area: web-frameworks
- [@tanstack/db](https://www.npmjs.com/package/@tanstack/db) — Reactive client store; 0.6 adds persistence, offline and hierarchical data. · area: databases-orms
- [astro](https://www.npmjs.com/package/astro) — Content-focused web framework; 6.1 released. · area: web-frameworks
- [@mantine/core](https://www.npmjs.com/package/@mantine/core) — React component library; 9.0 released. · area: frontend-ui
- [ky](https://www.npmjs.com/package/ky) — Small fetch-based HTTP client; 2.0 prerelease. · area: http-networking
- [ckeditor5](https://www.npmjs.com/package/ckeditor5) — Rich text editor; 48.0 released. · area: frontend-ui
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager that blocks install scripts by default; 10.33 released. · area: build-tooling
- [@chenglou/pretext](https://github.com/chenglou/pretext) — Multiline text measurement and layout library from Cheng Lou. · area: frontend-ui
- [knip](https://www.npmjs.com/package/knip) — Finds unused files, exports and dependencies; v6 uses oxc for 2-4x speed. · area: build-tooling
- [artplayer](https://www.npmjs.com/package/artplayer) — Customisable HTML5 video player. · area: frontend-ui
- [semiotic](https://www.npmjs.com/package/semiotic) — React + D3 data visualisation framework; 3.0 adds streaming data and unusual chart types. · area: frontend-ui
- [Heat.js](https://github.com/williamtroup/Heat.js) — Heat maps and charts for date-based activity; 5.1 adds point and line charts. · area: frontend-ui
- [numpy-ts](https://www.npmjs.com/package/numpy-ts) — NumPy for TypeScript/JavaScript; 1.2 adds Float16. · area: utilities
- [ts-blank-space](https://github.com/bloomberg/ts-blank-space) — Pure-JS TypeScript type stripper; 0.8 uses the TypeScript 6 parser. · area: build-tooling
- [rxdb](https://www.npmjs.com/package/rxdb) — Local-first reactive NoSQL database; 17.0 released. · area: databases-orms
- [filesize](https://www.npmjs.com/package/filesize) — Turns byte counts into human-readable sizes; 11.0.15. · area: utilities
- [@stripe/react-stripe-js](https://www.npmjs.com/package/@stripe/react-stripe-js) — React components for Stripe.js and Elements; 6.0 released. · area: frontend-ui
- [css-select](https://www.npmjs.com/package/css-select) — CSS selector compiler and engine; 7.0 is ESM. · area: utilities
- [@eslint/markdown](https://www.npmjs.com/package/@eslint/markdown) — Lint Markdown with ESLint; 8.0 released. · area: build-tooling
- [bun](https://bun.sh/) — JavaScript runtime that Trigger.dev moved to for 5x throughput. · area: runtime

## Worth learning next

- Hardening your Node.js supply chain: lockfile audits, `npm config set ignore-scripts true`, release-age cooldowns and provenance checks in CI.
- How signals-based reactivity works, useful background even for backend event propagation.

## Source

- Issue on the web: https://javascriptweekly.com/issues/779
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d450ed36e2b0b8)
