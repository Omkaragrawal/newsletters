---
title: "Node Weekly #646: Node 27's first alpha brings breaking changes"
source: "Node Weekly"
date: 2026-11-05
topic: nodejs
tags: [node-weekly, nodejs-releases, security-releases, supply-chain-security, npm]
link: "https://nodeweekly.com/issues/646"
gmail_thread: "1a1ac5b036ad386d"
---

## Summary

Node.js 27 is the first release under the new schedule: six months in alpha (built from main, meant for library authors and testing) with the stable release due next April. It brings V8 15.6, a new default heap limit, a new serialization format, native fs.glob and bundled npm 12. The issue also covers a busy week of server-framework security fixes (Express, Fastify, Hono, Nuxt/Nitro), supply-chain hardening, and releases like Postgres.js 4.0 and a NestJS node:http adapter.

## Key takeaways

- New default heap limit is half of physical memory, clamped to 256 MB-4 GB, and Buffer memory now counts toward it; set --max-old-space-size explicitly in containers if you relied on the old defaults.
- v8.serialize(), structuredClone() and postMessage() use a new format older Node versions can't read, so beware mixed-version clusters and caches.
- V8 15.6 adds Math.sumPrecise(), Iterator.zip() and iterator helpers; npm 12 ships bundled with breaking changes; --allow-env joins the permission model.
- Security: Express fixes DoS issues in body-parser and multer, Fastify has a critical http-proxy prefix escape, and express-fileupload fixes a ReDoS that could stall the event loop.
- Supply chain: a 7-day release cooldown proxy, Vercel blocking known-malicious npm versions, and a survey of signing/provenance across registries.
- Postgres.js 4.0 adds a scheduler so fast queries don't wait behind slow ones, AbortSignal support, and goes ESM-only.
- npm 12 (bundled in Node 27) turns off dependency install scripts by default and refuses git and remote-URL dependencies unless allowed, so check builds that rely on postinstall steps.

## Links

### Featured: Node.js 27 alpha

- [Node.js 27 Alpha: The First Release Under Node's New Schedule](https://nodejs.org/en/blog/release/v27.0.0-alpha.0.0.0) — Release notes for 27.0.0-alpha.0.0.0 with the V8 15.6 upgrade, new heap-limit defaults, a serialization format older Nodes can't read, behaviour changes in Math and `Array.prototype.sort()`, and a raised OpenSSL requirement.
- [Evolving the Node.js release schedule](https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule) — Explains the move to one major per year from 2027, with six months of Alpha, then Current, then 30 months of LTS for every major.
- [`Math.sumPrecise()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/sumPrecise) — MDN reference for the method that sums an iterable of numbers without losing precision in intermediate results; an empty input returns -0.
- [`Iterator.zip()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/zip) — MDN reference for zipping several iterables into tuples, with shortest, longest and strict modes for inputs of different lengths.
- [`import defer` proposal](https://github.com/tc39/proposal-defer-import-eval) — Stage 3 TC39 proposal that loads a module graph but delays running it until a property of the namespace is first used, to cut startup work.
- [Immutable ArrayBuffer proposal](https://github.com/tc39/proposal-immutable-arraybuffer) — TC39 proposal adding `transferToImmutable()`, `sliceToImmutable()` and an `immutable` getter so buffers can be made unchangeable and shared without defensive copies.
- [PR: Buffer memory counts toward the heap limit](https://github.com/nodejs/node/pull/66601) — The V8 15.6 update PR for Node, which bumps `NODE_MODULE_VERSION` to 153 and carries build fixes; the issue cites it for the new heap accounting of Buffers.
- [`fs.glob`](https://nodejs.org/docs/v27.0.0-alpha.0.0.0/api/fs.html#fsglobpattern-options-callback) — The Node 27 fs docs entry for glob matching, now implemented natively.
- [`net/promises` API](https://nodejs.org/docs/v27.0.0-alpha.0.0.0/api/net.html#netpromises-api) — Node 27 net docs section on the experimental promise-based API for TCP and IPC servers and sockets.
- [`--allow-env`](https://nodejs.org/docs/v27.0.0-alpha.0.0.0/api/cli.html#--allow-env) — Node 27 CLI docs entry for the new permission-model flag that controls access to environment variables.
- [npm 12.0.0 release](https://github.com/npm/cli/releases/tag/v12.0.0) — Release page for npm 12, now bundled with Node 27 (12.1 in the alpha).
- [Upcoming breaking changes for npm v12](https://github.blog/changelog/2026-06-09-upcoming-breaking-changes-for-npm-v12/) — GitHub explains that npm 12 turns off dependency install scripts by default and refuses git and remote-URL dependencies unless allowed, with warnings available from npm 11.16.
- [Notable V8 Changes from Node.js 26 to 27](https://nodejs.org/en/blog/announcements/notable-v8-changes-from-node-js-26-to-27-alpha) — Joyee Cheung's roundup of the jump from V8 14.6 to 15.6: new language features, Math and Date behaviour changes, PowerSort for arrays, GC changes and Wasm and string performance work.
- ['Nothing Installs at Our Company Until It's a Week Old'](https://brunoj.com/nothing-installs-at-our-company-until-its-a-week-old/) — Bruno Jurković describes a registry proxy that holds back npm and PyPI releases for seven days, why a week catches most hijacks, what it broke in CI, and cooldown settings for npm, pnpm, Yarn, Bun, uv and pip.

### In brief

- [Express October security roundup](https://expressjs.com/en/blog/2026-10-31-security-releases/) — Express released body-parser 2.4.0/1.20.9 and multer 2.5.0 for two high-risk DoS bugs, and recommends upgrading Node for the Brotli flaw, with a workaround if you can't.
- [Vercel blocks known-malicious npm versions](https://vercel.com/changelog/blocking-malicious-npm-packages-before-and-during-installation) — Vercel now checks lockfiles against a blocklist before install and blocks affected downloads during install, failing the build with a suggested safe version.
- [Fastify 5.12.8 release](https://github.com/fastify/fastify/releases/tag/v5.12.8) — The Fastify release leading a wave of security advisories this week.
- [@fastify/http-proxy critical advisory (GHSA-h3vp-4jfr-v364)](https://github.com/fastify/fastify-http-proxy/security/advisories/GHSA-h3vp-4jfr-v364) — Decoded route params inserted into `rewritePrefix` can inject upstream path segments and escape the enforced prefix; rated critical (CVSS 9.1), fixed in 11.6.6.
- [Hono 4.13.16 release](https://github.com/honojs/hono/releases/tag/v4.13.16) — Hono patch release fixing several security issues.
- [Nuxt 4.6.4 release](https://github.com/nuxt/nuxt/releases/tag/v4.6.4) — Nuxt release that, with Nitro 2.13.6, closes eleven more security issues.
- [Signing and Attestations Across Package Registries](https://nesbitt.io/2026/10/30/signing-and-attestations-across-package-registries.html) — Andrew Nesbitt surveys which registries sign packages, produce provenance attestations and support OIDC-based trusted publishing, ending with a comparison table.
- [mise v2026.11.1 release](https://github.com/jdx/mise/releases/tag/v2026.11.1) — mise now verifies npm provenance by default and pins installed tools to the repos that built them.
- [Parcel 3 Alpha: The Bundler Now Rewritten in Rust](https://v3.parceljs.org/blog/v3-alpha/) — Parcel 3 is a Rust rewrite up to 100x faster than v2, with native plugins in Rust, Go, Swift or C, better code splitting, library mode and centralised config.
- [Fuzzers vs. AI: Six Months of Hunting V8 Bugs](https://projectzero.google/2026/10/fuzzing-v-AI.html) — Project Zero compares Fuzzilli and the BigSleep LLM agent on V8: BigSleep found 45 bugs to Fuzzilli's 37, with partial overlap, so the two complement each other.
- [No, npm, `estee` Is Not a Typo of `testem`](https://smoores.dev/post/no_npm_estee_is_not_a_typo/) — An author's short package name was rejected by npm's edit-distance typosquat check, which the post argues blocks too many legitimate short names.

### Code and tools

- [Wiki.js 3](https://js.wiki/) — Site for the self-hosted Node wiki with a Markdown editor, real-time collaboration, permissions, audit trails and Docker or Kubernetes deployment.
- [Wiki.js GitHub repo](https://github.com/Requarks/wiki) — Source code for Wiki.js (AGPL licensed per the issue).
- [Postgres.js 4.0 release](https://github.com/porsager/postgres/releases/tag/v4.0.0) — The ground-up rewrite with a scheduler so fast queries don't wait behind slow ones, AbortSignal support, ESM only and changed param typing.
- [Postgres.js upgrade guide](https://github.com/porsager/postgres#upgrading-from-v3) — The Postgres.js README (tagged-template queries, pooling, transactions); the upgrade section itself did not appear in the copy read. (not read: failed)
- [NestJS 12.3 release](https://github.com/nestjs/nest/releases/tag/v12.3.0) — NestJS release adding a native node:http platform adapter.
- [NestJS PR #18063: node:http adapter](https://github.com/nestjs/nest/pull/18063) — Adds `@nestjs/platform-node` on top of node:http/https with Express-style helpers, body parsers, CORS, static files and multer support, about 5% faster than the Fastify adapter in one benchmark.
- [jsdom 31.0 release](https://github.com/jsdom/jsdom/releases/tag/v31.0.0) — jsdom gains an integrated CSS engine with cascade layers, nesting and @scope, moves to @napi-rs/canvas and pauses parsing at blocking scripts.
- [Vitest 5.1](https://vitest.dev/blog/vitest-5-1) — Adds `--since-last-run` and `--last-failed`, interactive snapshot review, step traces for failures, faster mocking and new HTML coverage reports.
- [Nitro v3 Reaches Release Candidate](https://nitro.build/blog/v3-rc) — Nitro v3 RC freezes the API, shrinks the install about 5x to six direct deps, adds Vitest route testing and an experimental `nitro serve` that runs source in production without a build.
- [ora](https://github.com/sindresorhus/ora) — Repo for the terminal spinner; v10 needs Node 22 and clears only its own frame.
- [Vite+ 1.5 release](https://github.com/voidzero-dev/vite-plus/releases/tag/v1.5.0) — Adds a `node --import vite-plus/register` hook so other runners can execute TypeScript through its loader.
- [Got 16.2 release](https://github.com/sindresorhus/got/releases/tag/v16.2.0) — `.json()` now accepts a Standard Schema validator to validate and type responses in one step.
- [fast-json-stringify 7.3 release](https://github.com/fastify/fast-json-stringify/releases/tag/v7.3.0) — Adds an option to use V8's fast native `JSON.stringify` path on Node 25+.
- [fast-json-stringify PR #906](https://github.com/fastify/fast-json-stringify/pull/906) — The opt-in `objectMechanism: 'native'` mode copies input into schema-shaped objects for native stringify, reporting roughly 2x to 2.5x throughput on Node 26.12.
- [express-fileupload 1.6 release](https://github.com/richardgirges/express-fileupload/releases/tag/v1.6.0) — Fixes a ReDoS in the Content-Type check where many semicolons could block the event loop.
- [marked-terminal 8.0 release](https://github.com/mikaelbr/marked-terminal/releases/tag/v8.0.0) — TypeScript rewrite with an `mt` CLI and image support via Kitty and iTerm2 graphics protocols.
- [Koa 3.3 release](https://github.com/koajs/koa/releases/tag/v3.3.0) — A hardening-focused minor release of Koa.

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 27.0.0 alpha brings V8 15.6, a new heap-limit default, a new serialization format, native fs.glob, net/promises, --allow-env and bundled npm 12. · area: runtime
- [V8](https://v8.dev/) — JavaScript engine; 15.6 adds Math.sumPrecise, Iterator.zip and iterator helpers, with import defer and immutable ArrayBuffers behind flags. · area: runtime
- [npm](https://www.npmjs.com/package/npm) — Package manager; v12 blocks install scripts and git/remote dependencies by default. · area: build-tooling
- [body-parser](https://www.npmjs.com/package/body-parser) — Express body parser; DoS fix in 2.4.0 and 1.20.9. · area: web-frameworks
- [multer](https://www.npmjs.com/package/multer) — Multipart upload middleware; 2.5.0 fixes a crash when requests abort during async file filters. · area: web-frameworks
- [Vercel](https://vercel.com/) — Hosting platform that now blocks known-malicious npm versions during builds. · area: security
- [fastify](https://www.npmjs.com/package/fastify) — Web framework; 5.12.8 heads a set of security advisories. · area: web-frameworks
- [@fastify/http-proxy](https://www.npmjs.com/package/@fastify/http-proxy) — Proxy plugin for Fastify; 11.6.6 fixes a critical rewritePrefix escape. · area: http-networking
- [hono](https://www.npmjs.com/package/hono) — Multi-runtime web framework; 4.13.16 fixes several issues. · area: web-frameworks
- [nuxt](https://www.npmjs.com/package/nuxt) — Vue meta-framework; 4.6.4 is a security release. · area: web-frameworks
- [nitro](https://www.npmjs.com/package/nitro) — Server toolkit under Nuxt; 2.13.6 has security fixes and v3 RC adds a frozen API, a smaller install and nitro serve. · area: web-frameworks
- [mise](https://github.com/jdx/mise) — Dev tool and runtime version manager; now verifies npm provenance by default. · area: devops-infra
- [parcel](https://www.npmjs.com/package/parcel) — Bundler; 3 alpha is a Rust rewrite up to 100x faster with native plugins and HMR for Node targets. · area: build-tooling
- [Fuzzilli](https://github.com/googleprojectzero/fuzzilli) — JavaScript engine fuzzer compared with an LLM agent for finding V8 bugs. · area: security
- [Wiki.js](https://github.com/Requarks/wiki) — Self-hosted wiki app built on Node; v3 released, AGPL licensed. · area: utilities
- [postgres](https://www.npmjs.com/package/postgres) — Postgres.js client; 4.0 rewrite adds a query scheduler and AbortSignal and goes ESM only. · area: databases-orms
- [@nestjs/core](https://www.npmjs.com/package/@nestjs/core) — NestJS server framework; 12.3 adds a native node:http platform adapter. · area: web-frameworks
- [jsdom](https://www.npmjs.com/package/jsdom) — Pure-JS DOM for tests; 31.0 adds a CSS engine and switches to @napi-rs/canvas. · area: testing
- [@napi-rs/canvas](https://www.npmjs.com/package/@napi-rs/canvas) — Skia-based canvas for Node, now used by jsdom. · area: utilities
- [vitest](https://www.npmjs.com/package/vitest) — Test runner; 5.1 adds --since-last-run to rerun only affected tests. · area: testing
- [ora](https://www.npmjs.com/package/ora) — Terminal spinner; 10 requires Node 22 and erases only its own frame. · area: cli-terminal
- [vite-plus](https://github.com/voidzero-dev/vite-plus) — VoidZero's all-in-one toolchain; 1.5 adds a register hook to run TypeScript through its loader. · area: build-tooling
- [got](https://www.npmjs.com/package/got) — HTTP request library; 16.2 validates JSON responses with Standard Schema validators. · area: http-networking
- [fast-json-stringify](https://www.npmjs.com/package/fast-json-stringify) — Schema-based JSON serializer; 7.3 can use V8's native JSON.stringify fast path for about double throughput. · area: utilities
- [express-fileupload](https://www.npmjs.com/package/express-fileupload) — Upload middleware for Express; 1.6 fixes a ReDoS. · area: security
- [marked-terminal](https://www.npmjs.com/package/marked-terminal) — Renders Markdown in the terminal; 8.0 is a TypeScript rewrite with an mt CLI and image support. · area: cli-terminal
- [koa](https://www.npmjs.com/package/koa) — Web framework; 3.3 is a hardening release. · area: web-frameworks
- [zod](https://www.npmjs.com/package/zod) — Schema validation, one of the Standard Schema validators Got now accepts. · area: data-validation
- [valibot](https://www.npmjs.com/package/valibot) — Modular schema validation library usable with Got 16.2. · area: data-validation
- [arktype](https://www.npmjs.com/package/arktype) — Runtime type validation library usable with Got 16.2. · area: data-validation

## Worth learning next

- Audit memory limits for Node services on Kubernetes against the new heap-limit default.
- npm provenance and trusted publishing for internal packages.

## Source

- Issue on the web: https://nodeweekly.com/issues/646
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1ac5b036ad386d)
