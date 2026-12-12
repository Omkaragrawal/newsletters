---
title: "Node Weekly #640: Node is getting a built-in benchmark runner"
source: "Node Weekly"
date: 2026-09-10
topic: nodejs
tags: [node-weekly, benchmarking, cloudflare-workers, security-releases, orms, build-tooling]
link: "https://nodeweekly.com/issues/640"
gmail_thread: "1a08c68547eee7cc"
---

## Summary

Node core gains an experimental `node:bench` module, modelled on `node:test`, with a `node --bench` CLI and JSON reporter, and Cloudflare Workers adds an opt-in module registry aligned with Node's resolution rules. Node 26.8.2 and 24.21.0 ship an Undici security fix, GitLab finds a CVSS 10.0 sandbox escape in vm2, and the uncontested TSC elections keep Matteo Collina as chair. Tools include Rslib 1.0, Vercel's vgpu, MikroORM 7.2 with Postgres row-level security and Javet 6.

## Key takeaways

- `node:bench` has landed on main as an experimental built-in benchmark runner with `node --bench` and a JSON reporter.
- Node 26.8.2 and 24.21.0 include an Undici security release and OpenSSL 3.5.8; update both lines.
- vm2 had a CVSS 10.0 escape fixed in 3.11.7+, and the researchers argue vm2 should not run untrusted code at all.
- Fastify 5.12.2 fixes four high-severity issues including validation and auth bypasses.
- Property-based fuzzing with fast-check found 11 real bugs in an HTTP client that already had 206 passing tests.
- MikroORM 7.2 adds native Postgres row-level security and a WASM sql.js driver; Rslib 1.0 stabilises config and adds experimental Node SEA builds.

## Links

### Featured

- [Cloudflare Workers module registry](https://blog.cloudflare.com/workers-module-registry-nodejs/) — Logan Gatlin and James Snell on an opt-in loader that resolves imports as URLs with Node's `import.meta` and `require(esm)` rules. (summary from the issue)
- [A node:bench Module](https://www.jasnell.me/posts/a-node-bench-module) — James Snell introduces the experimental built-in benchmark runner modelled on `node:test`. (summary from the issue)
- [node:bench PR #65606](https://github.com/nodejs/node/pull/65606) — The pull request that landed it. (summary from the issue)

### In brief

- [Node.js v26.8.2 (Current)](https://nodejs.org/en/blog/release/v26.8.2) — Includes an Undici security release, OpenSSL 3.5.8 and other fixes. (summary from the issue)
- [Undici v8.10.2 release](https://github.com/nodejs/undici/releases/tag/v8.10.2) — The bundled HTTP client's security release. (summary from the issue)
- [Node.js v24.21.0 (LTS)](https://nodejs.org/en/blog/release/v24.21.0) — The LTS release with the same fixes. (summary from the issue)
- [Critical remote code execution in vm2](https://about.gitlab.com/blog/critical-remote-code-execution-in-vm2/) — GitLab researchers report a CVSS 10.0 sandbox escape, patched in 3.11.7+. (summary from the issue)
- [vm2: the fundamental challenge](https://github.com/patriksimek/vm2#the-fundamental-challenge) — The vm2 README section on why safe in-process sandboxing is so hard. (summary from the issue)
- [Faster startup entropy seeding (PR #65796)](https://github.com/nodejs/node/pull/65796) — Zod's creator seeds V8's non-crypto entropy from the OS instead of OpenSSL, saving about a millisecond. (summary from the issue)
- [TSC elections (issue #1883)](https://github.com/nodejs/TSC/issues/1883) — Matteo Collina stays chair and Rafael Gonzaga becomes vice-chair. (summary from the issue)
- [Fuzzing the State Machines Inside My HTTP Client](https://blog.gaborkoos.com/posts/2026-09-05-Fuzzing-the-State-Machines-Inside-My-HTTP-Client/) — Gabor Koos finds 11 bugs in ffetch with fast-check property tests. (summary from the issue)
- [fast-check](https://github.com/dubzzz/fast-check) — Property-based testing library for JavaScript. (summary from the issue)
- [ffetch](https://github.com/fetch-kit/ffetch) — The HTTP client that was fuzzed. (summary from the issue)

### Articles

- [Is Prisma 8 Ready for Long-Lived Production Apps?](https://www.prisma.io/blog/is-prisma-8-ready-for-long-lived-production-apps) — Will Madden responds to concerns about Prisma 8's new migration model. (summary from the issue)
- [Containerizing and Slimming Node Apps with Paketo Buildpacks](https://blog.paketo.io/posts/containerizing-nodejs-apps) — A guide to building smaller Node images with Paketo. (summary from the issue)
- [What await fetch() Actually Waits For](https://blog.gaborkoos.com/posts/2026-09-08-Half-Past-Fetch/) — Gabor Koos explains when `fetch()` resolves versus when the body arrives. (summary from the issue)

### Code and tools

- [Rslib 1.0](https://rslib.rs/blog/v1-0) — Rspack's library and CLI build tool stabilises config and JS API, infers syntax targets, speeds up declarations and adds experimental Node SEA builds. (summary from the issue)
- [Rslib default syntax target update](https://rslib.rs/guide/upgrade/v0-to-v1#default-syntax-target-update) — Upgrade notes on the new target inference. (summary from the issue)
- [Rslib declaration generation](https://rslib.rs/blog/v1-0#declaration-generation) — Details of the faster `.d.ts` generation. (summary from the issue)
- [Rslib experiments.exe](https://rslib.rs/config/lib/experiments#experimentsexe) — Config for building Node single executable apps. (summary from the issue)
- [vgpu](https://vgpu.sh/) — Vercel's tool for running the same WebGPU shader in the browser or headlessly in Node to PNG or MP4. (summary from the issue)
- [MikroORM 7.2 released](https://mikro-orm.io/blog/mikro-orm-7-2-released) — Martin Adámek on Postgres row-level security, `through` relations and a WASM sql.js driver for browsers. (summary from the issue)
- [MikroORM first entity guide](https://mikro-orm.io/docs/guide/first-entity#-checkpoint-1) — The getting-started guide, which now runs in the browser. (summary from the issue)
- [Javet 6.0](https://www.caoccao.com/Javet/) — Embeds Node (now v26) and V8 in the JVM so Java can load npm packages. (summary from the issue)
- [Javet repo](https://github.com/caoccao/Javet) — Source for Javet. (summary from the issue)
- [eslint-plugin-regexp 3.3](https://github.com/ota-meshi/eslint-plugin-regexp) — Catches regex mistakes. (summary from the issue)
- [eslint-plugin-regexp playground](https://ota-meshi.github.io/eslint-plugin-regexp/playground/) — Try the rules online. (summary from the issue)
- [parse-xml 5.0](https://rgrove.github.io/parse-xml/) — The fast, compliant XML parser goes ESM-only with an unchanged API. (summary from the issue)
- [parse-xml v5.0.0 release](https://github.com/rgrove/parse-xml/releases/tag/v5.0.0) — Release notes. (summary from the issue)
- [dhcp.js 1.0](https://github.com/rawify/dhcp.js) — A DHCPv4 client, server and tools library. (summary from the issue)
- [dhcp.js explainer](https://raw.org/software/libraries/dhcp-js/) — An older post explaining the library. (summary from the issue)
- [pnpm 12.4.0 release](https://github.com/pnpm/pnpm/releases/tag/v12.4.0) — Manages npm, Python and Cargo dependencies in one workspace. (summary from the issue)
- [Nodemailer 10.0.0 release](https://github.com/nodemailer/nodemailer/releases/tag/v10.0.0) — Migrated to TypeScript with ESM and CJS builds. (summary from the issue)
- [Fastify 5.12.2 release](https://github.com/fastify/fastify/releases/tag/v5.12.2) — Fixes four high-severity issues. (summary from the issue)
- [tinybench 6.2](https://github.com/tinylibs/tinybench) — A lightweight benchmarking library with precise timing. (summary from the issue)
- [supercluster 9.1](https://github.com/mapbox/supercluster) — Mapbox's fast geospatial point clustering. (summary from the issue)

### Elsewhere in the ecosystem

- [React 19.3](https://react.dev/blog/2026/09/09/react-19-3) — Stable view transitions, fragment refs, Trusted Types support and a `browser()` API to skip SSR. (summary from the issue)
- [Trusted Types API](https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API) — MDN reference. (summary from the issue)
- [VS Code documentary](https://www.youtube.com/watch?v=kHL3XzjpT5w) — A movie-length film on VS Code's roots, including Node on Windows, node-webkit and Electron. (summary from the issue)
- [NW.js](https://nwjs.io/) — The successor to node-webkit. (summary from the issue)
- [Tailwind is joining Shopify](https://tailwindcss.com/blog/tailwind-is-joining-shopify) — The team says its open-source projects are unchanged. (summary from the issue)
- [TeamPCP arrests](https://www.aikido.dev/blog/teampcp-arrested-supply-chain) — Two men arrested over npm attacks suspected to clone Shai-Hulud. (summary from the issue)
- [A Mini Shai-Hulud has appeared](https://www.stepsecurity.io/blog/a-mini-shai-hulud-has-appeared) — StepSecurity on the copycat worm waves. (summary from the issue)
- [How can someone actually change JavaScript?](https://www.youtube.com/watch?v=OkuNJo9tTtg) — TC39 delegate Mikhail Barash's two-minute explainer. (summary from the issue)

## Packages and tools

- [Cloudflare Workers](https://blog.cloudflare.com/workers-module-registry-nodejs/) — Serverless platform with a new Node-aligned module registry. · area: devops-infra
- [Node.js](https://nodejs.org/) — Runtime; node:bench lands on main, 26.8.2 and 24.21.0 ship security fixes. · area: runtime
- [undici](https://github.com/nodejs/undici) — Node's HTTP client; 8.10.2 security release. · area: http-networking
- [vm2](https://github.com/patriksimek/vm2) — Sandbox library with a CVSS 10.0 escape fixed in 3.11.7. · area: security
- [fast-check](https://github.com/dubzzz/fast-check) — Property-based testing library. · area: testing
- [ffetch](https://github.com/fetch-kit/ffetch) — fetch wrapper with retries and timeouts. · area: http-networking
- [prisma](https://www.prisma.io/blog/is-prisma-8-ready-for-long-lived-production-apps) — ORM; Prisma 8 migration model discussed. · area: databases-orms
- [Paketo Buildpacks](https://blog.paketo.io/posts/containerizing-nodejs-apps) — Builds container images for Node apps. · area: devops-infra
- [rslib](https://rslib.rs/blog/v1-0) — Library build tool on Rspack; 1.0 released. · area: build-tooling
- [vgpu](https://vgpu.sh/) — WebGPU shader rendering in browser or Node. · area: frontend-ui
- [MikroORM](https://mikro-orm.io/blog/mikro-orm-7-2-released) — TypeScript ORM; 7.2 adds row-level security and a WASM driver. · area: databases-orms
- [Javet](https://github.com/caoccao/Javet) — Embeds Node and V8 in Java; 6.0 released. · area: runtime
- [eslint-plugin-regexp](https://github.com/ota-meshi/eslint-plugin-regexp) — Regex linting; 3.3 released. · area: build-tooling
- [@rgrove/parse-xml](https://rgrove.github.io/parse-xml/) — XML parser; 5.0 is ESM-only. · area: utilities
- [dhcp.js](https://github.com/rawify/dhcp.js) — DHCPv4 client and server; 1.0 released. · area: http-networking
- [pnpm](https://github.com/pnpm/pnpm/releases/tag/v12.4.0) — Package manager; 12.4 manages npm, Python and Cargo deps. · area: build-tooling
- [nodemailer](https://github.com/nodemailer/nodemailer) — Email library; 10.0 migrated to TypeScript. · area: messaging-queues
- [fastify](https://github.com/fastify/fastify) — Web framework; 5.12.2 security release. · area: web-frameworks
- [tinybench](https://github.com/tinylibs/tinybench) — Benchmarking library; 6.2 released. · area: testing
- [supercluster](https://github.com/mapbox/supercluster) — Geospatial point clustering; 9.1 released. · area: utilities
- [react](https://react.dev/blog/2026/09/09/react-19-3) — UI library; 19.3 adds view transitions and fragment refs. · area: frontend-ui
- [NW.js](https://nwjs.io/) — Desktop apps with Node and Chromium. · area: frontend-ui

## Worth learning next

- Benchmark hot paths with `node:bench` once it ships, and compare with tinybench.
- Property-based testing with fast-check for stateful code like retries and connection handling.
- Safer alternatives to vm2 for running untrusted code (isolates, separate processes, containers).

## Source

- Issue on the web: https://nodeweekly.com/issues/640
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a08c68547eee7cc)
