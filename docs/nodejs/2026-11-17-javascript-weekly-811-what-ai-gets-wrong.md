---
title: "JavaScript Weekly #811: The top 10 things AI gets wrong in web development"
source: "JavaScript Weekly"
date: 2026-11-17
topic: nodejs
tags: [javascript, nodejs, supply-chain, csp, error-handling]
link: "https://javascriptweekly.com/issues/811"
gmail_thread: "1a1eac4da5479919"
---

## Summary

A JavaScript ecosystem roundup. The items most relevant to a backend Node engineer are new Node.js security releases, a third-party script supply-chain attack that CSP helped contain, an article on how much of an Error object survives serialisation and logging, and a Chrome team checklist of mistakes coding agents make in web code.

## Key takeaways

- Node.js 26.13.1, 24.22.3 and 22.23.5 are security releases fixing an HTTP/2 flaw that lets clients crash a server and an HTTPS bug that can leak other connections' memory; patch servers promptly.
- A compromised A/B-testing vendor injected a malicious script into major sites; Content Security Policy and Subresource Integrity limited the damage where configured.
- JSON.stringify(err) can return {} because Error properties are non-enumerable; check how stack, cause chains and worker boundaries survive in loggers such as Pino and Winston.
- Coding agents often fall back on dated patterns and miss modern platform features and security defences (passkeys, XSS protections), so review their output with a checklist.
- AWS released an official local emulator covering many service APIs, aimed partly at agent-driven development and testing.

## Links

### Lead stories

- [npkill 1.0: Not Just for node_modules Anymore](https://zaldih.com/en/post/npkill-1-0-0/) — The 1.0 release goes beyond node_modules with cleanup profiles for about 20 ecosystems, custom profiles in an .npkillrc file, new help, options and detail panels, and multi-select deletion.
- [npkill](https://npkill.js.org/) — Project homepage for the CLI that finds and removes node_modules folders, caches and build output; you run it with npx and pick what to delete.
- [Introducing UI SDK](https://ui-sdk.dev/docs/core/changelog/introducing-ui-sdk) — Announces a beta TypeScript library of 50+ reusable interface behaviors (keyboard navigation, popups, ARIA wiring) such as createPopup, designed to work across frameworks and to be easy for coding agents to use.
- [shadcn on shared UI behaviors](https://x.com/shadcn/status/2121778646956343344) — A short post arguing that teams rarely need identical interfaces but do need the same underlying behaviors, which is the gap UI SDK targets. (not read: failed)

### In brief

- [Solid 2.0](https://github.com/solidjs/solid) — The Solid repository; per the newsletter, 2.0.0 is now the stable release after a long RC period.
- [Solid docs](https://docs.solidjs.com/) — Updated documentation for Solid 2.0 covering JSX, signals, stores and guides for migrating from 1.x.
- [Solid 2.0 RC: The Big Reveal](https://www.solidjs.com/blog/solid-2-0-rc-the-big-reveal) — Explains the 2.0 design: async handling is built into the reactive graph, createResource, batch and startTransition are removed, the compiler is rewritten in Rust, and a new Vite plugin covers what used to need SolidStart.
- [Introducing Cross-Origin Storage](https://developer.chrome.com/blog/introducing-cross-origin-storage) — Chrome describes navigator.crossOriginStorage, which lets sites share large files such as AI models, Wasm binaries or libraries by content hash so they are downloaded once.
- [Val Town is winding down](https://blog.val.town/winding-down) — Billing stopped on Nov 10, the service goes read-only on Dec 10 and shuts down on Jan 10, 2027, after which the code will be open sourced.
- [How Bun AOT works](https://bun.com/bun-aot-how) — Describes compiling TypeScript and JavaScript ahead of time to machine code on JavaScriptCore without the JIT tiers, using SSA form, interprocedural analysis and type proofs.

### Releases

- [Prettier 3.10](https://prettier.io/blog/2026/11/11/3.10.0) — Adds support for newer Flow syntax and several JavaScript proposals, and introduces an official plugin that uses the Yuku parser.
- [Yuku](https://yuku.fyi/) — A dependency-free JavaScript and TypeScript toolchain written in Zig that aims at full ECMAScript compliance and, by its own benchmarks, parses faster than Oxc, SWC and Babel.
- [p5.js 2.4](https://github.com/processing/p5.js/releases/tag/v2.4.0) — Adds built-in SVG import and export, a loadingAnimation() function to replace or disable the loading screen, multi-material .obj models, and instancing plus transformation matrices in p5.strands.
- [p5.js 2.4 starter sketch](https://openprocessing.org/@p5js/3047798) — An OpenProcessing sketch for trying the 2.4 release candidate, with shader, WebGL and p5.strands examples.
- [Node.js v26.13.1](https://nodejs.org/en/blog/release/v26.13.1) — A security release fixing 19 CVEs across HTTP/2, TLS, HTTP, the permission model and zlib, plus updated brotli, llhttp, sqlite and undici.
- [Node.js v24.22.3](https://nodejs.org/en/blog/release/v24.22.3) — The LTS security update with HTTP/2 and TLS fixes, including a TLS server crash and an SNI change on session resumption.
- [Node.js v22.23.5](https://nodejs.org/en/blog/release/v22.23.5) — Maintenance-line security update covering HTTP/2 and TLS, an fs.watch permission leak and redaction of proxy credentials.
- [November 2026 security releases](https://nodejs.org/en/blog/vulnerability/november-2026-security-releases) — The Nov 11 advisory listing 16 vulnerabilities (7 high, 6 medium, 3 low) and which release lines get fixes.
- [PixiJS 3D open beta](https://pixijs.com/blog/pixi-3d-open-beta) — A new MIT add-on that treats a 3D scene as a normal Pixi display object, targeting WebGPU first with a WebGL2 fallback.

### Articles and videos

- [Launching the Framework Performance Project](https://e18e.dev/blog/launching-the-framework-performance-project/) — e18e starts tracking both development-time costs (build times, dependency weight) and runtime performance (rendering, throughput) across framework releases.
- [e18e](https://e18e.dev/) — The community initiative working on leaner, faster npm packages and ecosystem performance.
- [Framework performance dashboard](https://frameworks.e18e.dev/) — Compares 10 frameworks on dependency counts, node_modules size, build and startup time, and Core Web Vitals.
- [The Top 10 Things AI Gets Wrong in Web Development](https://developer.chrome.com/blog/top-10-things-ai-gets-wrong-in-web-dev) — Chrome found coding agents pass roughly half its checks unaided and around 90% with its Modern Web Guidance; the weak spots are accessibility, UX and performance, and security (XSS, CSP, passkeys), plus re-implementing features the platform already has.
- [Major brands infected with malware via Optimizely](https://blog.report-uri.com/worlds-largest-brands-infected-with-malware-via-optimizely/) — Injected JavaScript reached 178 organisations and did wallet swaps, card skimming and cookie theft; a strict CSP blocked it on 24 of 256 hosts and connect-src stopped data leaving on 17 more, while unsafe-eval and strict-dynamic let it run.
- [Optimizely incident report](https://status.optimizely.com/incidents/ftw0fh9wx43z) — Optimizely's status page traces the incident to a flaw in its signup flow, says the code was removed and that under 5% of Web Experimentation customers were affected.
- [Polymarket's CSP allowed every part of the theft](https://blog.report-uri.com/polymarkets-csp-allowed-every-part-of-the-2-6-million-crypto-theft/) — A compromised third-party script ran for about 50 minutes and drained roughly 2.6M dollars in POL; the site's CSP allowed every domain involved and had no reporting configured.
- [MDN: Content Security Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP) — Reference guide to delivering a CSP, writing a strict policy with nonces or hashes, Trusted Types and report-only mode.
- [MDN: Subresource Integrity](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Subresource_Integrity) — How integrity hashes, the crossorigin attribute and Integrity-Policy headers stop a tampered script from loading.
- [How we secure our analytics script](https://usefathom.com/blog/how-we-secure-our-analytics-script) — Fathom limits deploys to one person, locks the domain and DNS, puts the CDN behind 2FA, serves one identical file and checks it from several locations every five minutes.
- [How Promises Really Resolve](https://alistair.sh/thenables) — Walks through how resolve() reads a value's then property and follows thenables, using a throwing Symbol.species getter that made Bun and Safari hang.
- [JavaScriptCore deep dive](https://docs.webkit.org/Deep%20Dive/JSC/JavaScriptCore.html) — WebKit's overview of JSC's pipeline: lexer, parser, the LLInt interpreter and the Baseline, DFG and FTL JIT tiers.
- [The Web Is More Than Enough](https://ftrain.com/aboard-the-web-is-more-than-enough) — Paul Ford argues that modern browsers are capable and cheap enough to build on that they empower individuals and could undercut app stores.
- [Your JS Error Is Lying to You](https://blog.gaborkoos.com/posts/2026-11-12-Your-JS-Error-Is-Lying-to-You/) — Error message and cause are non-enumerable, so JSON.stringify gives an empty object and loggers keep only what their serializers allow; the advice is to always set cause, branch on error codes and log depth-limited named fields.
- [How 13,000 locals overflowed V8](https://tarides.com/blog/2026-11-12-fixing-a-stack-overflow-shrank-js-of-ocaml-output-by-16) — A huge js_of_ocaml initialisation function hit V8's stack limit; variable coalescing and constant sinking cut locals by up to 91% and shrank output by 16%.
- [uBlock Origin UXSS](https://iter.ca/post/ubo-uxss/) — A hidden iframe could trick the Firefox MV2 element picker into adding trusted filters that inject script on any site.
- [Migrating 10,144 tests from Jest to Vitest](https://dev.to/subito/we-migrated-10144-tests-from-jest-to-vitest-in-3-weeks-the-honest-ai-assisted-truth-527) — A team moved about 10k tests in 8 repos in three weeks with Claude Code; Vitest was not faster until workers were tuned, Jest automocking had hidden bugs, and rollbacks were part of the process.

### Code and tools

- [BrowserPod 4.0](https://browserpod.io/blog/browserpod-40/) — A free Wasm-based Linux-like microVM you add from npm without an account; 4.0 brings a fetch-based network, optional TCP through an edge proxy, SSH and pnpm 12.
- [unkernel.dev](https://unkernel.dev/) — A Linux kernel compiled to WebAssembly that boots to a shell in under a second in the browser.
- [unkernel repository](https://github.com/pithings/unkernel) — Source for running riscv64 Linux programs on an emulated CPU with a JIT, plus a JavaScript SDK.
- [Kitesurf](https://blog.cloudflare.com/kitesurf-open-source/) — Cloudflare open sources an Apache 2.0 browser engine for agents that runs on Workers without a container and speaks CDP.
- [File Viewer](https://github.com/flyfish-dev/file-viewer) — Read-only in-browser previews for Office files, PDF and OFD, CAD drawings, archives and email, with bindings for vanilla JS, Vue, React, Svelte and jQuery.
- [file-viewer.app](https://file-viewer.app/) — Project site showing the front-end-only previews and offline private deployment option.
- [Flashwright](https://flashwright.dev/) — A Playwright fork with the same API that claims 2 to 4 times faster test runs.
- [How Flashwright works](https://codebeast.io/blog/flashwright) — Explains the speedups: one browser context per worker with a fresh tab per test, re-checking actions when the page changes, and binary messaging.
- [React Flow 13](https://xyflow.com/blog/react-flow-13-major-release) — Major release with new store hooks and useNode/useEdge, ESM-only output, React 18+ as the minimum and automatic dark mode.
- [Vue Flow joins xyflow](https://xyflow.com/blog/vue-flow-joins-xyflow) — Vue Flow moves into the xyflow monorepo alongside React Flow and Svelte Flow, with Vue Flow 2 on the way.
- [SlickGrid 6.0](https://github.com/6pac/SlickGrid) — Repository of the fast JavaScript grid and spreadsheet component, which moved to TypeScript and ESM builds in v5; the repo page does not yet describe what 6.0 changes.
- [SlickGrid pinning example](https://6pac.github.io/SlickGrid/examples/example-pinning-columns-and-rows.html) — Demo of pinned rows and columns on a 50,000-row grid.
- [SlickGrid homepage](https://6pac.github.io/SlickGrid/) — Overview of the grid's virtualised rendering for very large datasets.
- [XState v6 beta](https://stately.ai/blog/2026-11-05-xstate-v6-beta) — Transition functions replace action creators, schemas drive typing, there is a slim xstate/fsm entry, a JSON CLI and experimental durable execution.
- [Excalibur 1.0](https://excaliburjs.com/blog/excalibur-1-0-0-released) — The TypeScript 2D game engine reaches 1.0 with 2D lighting, a pause system, shader pipelines, serialization and plugin APIs, a spatial audio mixer and a CLI.
- [Excalibur samples](https://excaliburjs.com/samples) — Sample games built with the engine, with source.
- [JSNES 3.0](https://github.com/bfirsh/jsnes/releases/tag/v3.0.0) — Swaps in a cycle-accurate core where CPU, PPU and APU run in lockstep, passing 134 of 134 AccuracyCoin tests and running slightly faster, at the cost of breaking 2.x save states.
- [jsnes.org](https://jsnes.org/) — Demo site where you can run the emulator in the browser; only page metadata could be read.
- [type-fest 6.0](https://github.com/sindresorhus/type-fest/releases/tag/v6.0.0) — Adds about 120 new utility types and many fixes; it now requires TypeScript 6, Node 22 and exactOptionalPropertyTypes, removes deprecated types and changes defaults such as PartialDeep recursing into arrays.
- [type-fest API list](https://github.com/sindresorhus/type-fest#api) — The README's index of every type the package provides.
- [Fontkit 3.0](https://github.com/foliojs/fontkit) — Repository of the font engine behind PDFKit, which handles many font formats, glyph layout, color emoji and subsetting; the repo page does not detail the 3.0 changes.
- [dts-bundle-generator 10.0](https://github.com/timocov/dts-bundle-generator/releases/tag/v10.0.0) — The declaration bundler becomes an ES module with a commander-based CLI and TypeScript 6 support, and now needs Node 24 and TypeScript 5.4 or later.

### Elsewhere in the ecosystem

- [You Don't Need jQuery](https://github.com/camsong/You-Dont-Need-jQuery) — A long-standing guide to doing common jQuery tasks with native DOM APIs.
- [You Don't Need jQuery v3.0](https://github.com/camsong/You-Dont-Need-jQuery/releases/tag/v3.0) — Drops IE, tests every snippet against jQuery 4, adds more native replacements and moves tests to Vitest with jsdom.
- [PropFLIP](https://nerdy.dev/prop-flip) — Adam Argyle animates layout changes with four registered custom properties inside a transform, letting CSS transitions play the motion while a small function measures positions.
- [Animating layouts with the FLIP technique](https://css-tricks.com/animating-layouts-with-the-flip-technique/) — Background on First, Last, Invert, Play, the transform-based approach PropFLIP builds on.
- [AWS Emulator](https://github.com/aws/aws-emulator) — An official local emulator of AWS API endpoints that needs no account; you point the SDK or CLI at it with environment variables or embed it in tests.
- [How autonomous agents built AWS Emulator](https://www.aboutamazon.com/news/aws/how-autonomous-ai-agents-built-aws-emulator) — Amazon describes three agent teams that wrote tests against real AWS, ran them and fixed failures, gated by automation rather than human review.
- [Svelte](https://svelte.dev/) — Homepage of the compiler-based UI framework, which turned ten this month.
- [Svelte's first commit](https://github.com/sveltejs/svelte/commit/fc7e6e6827c3e9f2a29ec1c6ec957bab9f195841) — Rich Harris's initial commit from November 2016: 206 lines in 7 files containing an early parser and compiler.

## Packages and tools

- [npkill](https://www.npmjs.com/package/npkill) — CLI to find and delete node_modules, caches and build output; 1.0 adds profiles for about 20 ecosystems and multi-select delete · area: cli-terminal
- [UI SDK](https://ui-sdk.dev/) — Framework-agnostic TypeScript library of reusable UI behaviors (popups, keyboard navigation, ARIA); new, in beta · area: frontend-ui
- [solid-js](https://www.npmjs.com/package/solid-js) — Fine-grained reactive UI library; 2.0 is stable with async in the reactive graph and a Rust compiler · area: web-frameworks
- [prettier](https://www.npmjs.com/package/prettier) — Code formatter; 3.10 adds new Flow syntax, more JS proposals and a Yuku-based plugin · area: build-tooling
- [Yuku](https://yuku.fyi/) — Zig-based JavaScript and TypeScript parser and toolchain with no dependencies · area: build-tooling
- [p5](https://www.npmjs.com/package/p5) — Creative coding library; 2.4 adds SVG import and export and multi-material 3D models · area: frontend-ui
- [Node.js](https://nodejs.org/) — Runtime; v26.13.1, v24.22.3 and v22.23.5 are security releases for HTTP/2, TLS and more · area: runtime
- [pixi.js](https://www.npmjs.com/package/pixi.js) — 2D rendering engine; PixiJS 3D add-on enters open beta with WebGPU-first rendering · area: frontend-ui
- [BrowserPod](https://browserpod.io/) — In-browser Wasm microVM for running Node and Linux tools; 4.0 adds a new network stack, optional TCP and SSH · area: runtime
- [unkernel](https://github.com/pithings/unkernel) — Linux kernel and riscv64 emulation running in WebAssembly, with a JS SDK · area: runtime
- [Kitesurf](https://blog.cloudflare.com/kitesurf-open-source/) — Open source browser engine for agents on Cloudflare Workers with CDP support · area: ai-llm
- [File Viewer](https://github.com/flyfish-dev/file-viewer) — Browser-side previewer for Office, PDF, CAD, archive and email files · area: frontend-ui
- [Flashwright](https://flashwright.dev/) — Faster Playwright fork with the same API · area: testing
- [@xyflow/react](https://www.npmjs.com/package/@xyflow/react) — React Flow node-graph library; 13 adds new hooks, goes ESM only and needs React 18+ · area: frontend-ui
- [@vue-flow/core](https://www.npmjs.com/package/@vue-flow/core) — Vue Flow node-graph library, now part of the xyflow monorepo · area: frontend-ui
- [slickgrid](https://www.npmjs.com/package/slickgrid) — Virtualised data grid; 6.0 released · area: frontend-ui
- [xstate](https://www.npmjs.com/package/xstate) — State machine and actor library; v6 beta replaces action creators with transition functions · area: utilities
- [excalibur](https://www.npmjs.com/package/excalibur) — TypeScript 2D game engine; 1.0 adds lighting, shader pipelines, a spatial audio mixer and a CLI · area: frontend-ui
- [jsnes](https://www.npmjs.com/package/jsnes) — JavaScript NES emulator; 3.0 moves to a cycle-accurate core and drops 2.x save states · area: utilities
- [type-fest](https://www.npmjs.com/package/type-fest) — Collection of TypeScript utility types; 6.0 adds about 120 types and needs TypeScript 6 · area: utilities
- [fontkit](https://www.npmjs.com/package/fontkit) — Font parsing and text layout engine; 3.0 released · area: utilities
- [dts-bundle-generator](https://www.npmjs.com/package/dts-bundle-generator) — Bundles TypeScript declaration files into one .d.ts; 10.0 goes ESM-only and needs Node 24 · area: build-tooling
- [AWS Emulator](https://github.com/aws/aws-emulator) — Local emulator of AWS APIs for development and tests, no account needed · area: devops-infra
- [svelte](https://www.npmjs.com/package/svelte) — Compiler-based UI framework, ten years since its first commit · area: web-frameworks
- [pino](https://www.npmjs.com/package/pino) — Fast JSON logger, mentioned for how its serializers decide which error fields get logged · area: observability
- [winston](https://www.npmjs.com/package/winston) — Logging library, mentioned alongside Pino for error serialization behaviour · area: observability

## Worth learning next

- Error serialisation and cause chains in Pino for structured Node.js logging.
- A CSP and SRI policy for any frontend your APIs serve.

## Source

- Issue on the web: https://javascriptweekly.com/issues/811
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1eac4da5479919)
