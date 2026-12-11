---
title: "Node.js & JavaScript runtime: concepts"
topic: nodejs
updated: 2026-12-12
---

# Node.js & JavaScript runtime

This page condenses what the archive says about running JavaScript and TypeScript on the server: release lines and patching, the npm supply chain, event-loop and memory behaviour, concurrency options, built-in platform features, frameworks and deploy targets, and the tooling shift to native code. It draws on 25 of the 26 notes in `nodejs/` (mostly Node Weekly, JavaScript Weekly and Bytes digests; the one left out is the frontend-only CSS Interop issue) plus about fifteen related notes from backend-apis, security, cloud-aws, architecture, ai-engineering, devops-observability, databases and llm-usage. Digest items are merged by theme; frontend-only news is left out.

## Key ideas

### Release lines and how fast to move
- Node 26 ("Lithium") became Active LTS at the end of October 2026 and is supported until April 2029. Node 24 is in maintenance, and 22 stays in maintenance until April 2027. Target 26 for production now, and expect libraries to drop older lines: Fastify 6 RC needs Node 24+.
  Sources: [Node Weekly #645](../nodejs/2026-10-29-node-weekly-645-brotli-security-node-26-lts.md), [Node Weekly #644](../nodejs/2026-10-15-node-weekly-644-nodeconf-eu-talks.md), [Node Weekly #651](../nodejs/2026-12-10-node-weekly-651-batched-http-server-mode.md)
- Node 27 is the first line on the new annual schedule: six months of alpha built from main, meant for library authors, then stable in April. Under this model each line spends half a year in alpha before it becomes Current. Treat the alpha as a place to test breaking changes early, not to run production.
  Sources: [Node Weekly #646](../nodejs/2026-11-05-node-weekly-646-node-27-first-alpha.md), [JavaScript Weekly #809](../nodejs/2026-11-04-javascript-weekly-809-ai-cost-of-js-frameworks.md)
- Security releases come roughly monthly across all supported lines. October fixed ten CVEs, November seven high-severity issues, and December 17 vulnerabilities (four high). Plan patching as routine work with a budget of days, not as an exception.
  Sources: [JavaScript Weekly #808](../nodejs/2026-10-27-javascript-weekly-808-gta-engine-typescript-7-1.md), [Node Weekly #647](../nodejs/2026-11-12-node-weekly-647-green-threads-security-releases.md), [Node Weekly #651](../nodejs/2026-12-10-node-weekly-651-batched-http-server-mode.md)
- AWS Lambda now offers Node 26 as a managed runtime and container base image, so the serverless upgrade path is the same as the container one.
  Sources: [Node Weekly #649](../nodejs/2026-11-26-node-weekly-649-node-sqlite-stable.md), [JavaScript Weekly #813](../nodejs/2026-12-02-javascript-weekly-813-table-libraries-vite-8-4.md)

### Where runtime vulnerabilities actually land
- The serious bugs sit in the parsing layers every server uses. Examples: "Node2Shell", an out-of-bounds write in the bundled Brotli decoder reachable through `node:zlib` when you decompress attacker data; an HTTP/2 flaw that lets a client crash the server; and a TLS bug that could leak memory belonging to other connections. Your own code doesn't need to be buggy to be exposed.
  Sources: [Node Weekly #645](../nodejs/2026-10-29-node-weekly-645-brotli-security-node-26-lts.md), [Node Weekly #647](../nodejs/2026-11-12-node-weekly-647-green-threads-security-releases.md), [JavaScript Weekly #811](../nodejs/2026-11-17-javascript-weekly-811-what-ai-gets-wrong.md)
- Shared native libraries spread one bug across ecosystems. The Brotli flaw hit Node, Bun and Envoy, so patching Node alone doesn't cover bundled copies elsewhere in the image.
  Sources: [JavaScript Weekly #808](../nodejs/2026-10-27-javascript-weekly-808-gta-engine-typescript-7-1.md), [Pulse: rethink security](../security/2026-10-30-pragmaticengineer-pulse-rethink-software-security-ai.md)
- Framework and middleware bugs come in bursts: body-parser and multer DoS issues, a gzip trailing-bytes crash, a ReDoS in express-fileupload that stalls the event loop, middleware bypasses in @fastify/express and @fastify/middie, and request smuggling in @fastify/reply-from. Express 5.3 alone closed five CVEs through patched dependencies.
  Sources: [Node Weekly #646](../nodejs/2026-11-05-node-weekly-646-node-27-first-alpha.md), [Node Weekly #649](../nodejs/2026-11-26-node-weekly-649-node-sqlite-stable.md), [JavaScript Weekly #806](../nodejs/2026-10-13-javascript-weekly-806-deno-joins-cloudflare.md)
- AI-assisted auditing is a big reason the volume went up. Several of the November fixes were found with AI help, and the security notes expect the pace to stay high.
  Sources: [Node Weekly #647](../nodejs/2026-11-12-node-weekly-647-green-threads-security-releases.md), [PHP iceberg](../security/2026-10-23-hardcoded-the-php-iceberg.md)

### npm supply chain
- Provenance and trusted publishing prove where a package was built, not that it is safe. The bee-js compromise shipped a backdoored version with valid provenance through a hijacked publishing pipeline.
  Sources: [Node Weekly #647](../nodejs/2026-11-12-node-weekly-647-green-threads-security-releases.md)
- Release cooldowns are a cheap control with a good hit rate. A one-week minimum age for new versions blocks most hijacked releases, because those are usually caught within hours. Cooldown proxies and Vercel's blocklist of known-bad versions apply the same idea at the registry.
  Sources: [JavaScript Weekly #809](../nodejs/2026-11-04-javascript-weekly-809-ai-cost-of-js-frameworks.md), [Node Weekly #646](../nodejs/2026-11-05-node-weekly-646-node-27-first-alpha.md)
- Scanners have blind spots. `npm audit` reads nothing inside packages that vendor their dependencies, and GitHub's dependency graph doesn't parse `bun.lock`, so Dependabot only sees a Bun project's direct dependencies.
  Sources: [Node Weekly #649](../nodejs/2026-11-26-node-weekly-649-node-sqlite-stable.md), [JavaScript Weekly #813](../nodejs/2026-12-02-javascript-weekly-813-table-libraries-vite-8-4.md), [JavaScript Weekly #809](../nodejs/2026-11-04-javascript-weekly-809-ai-cost-of-js-frameworks.md)
- Publishing-side controls are improving. Verdaccio 7 and npm both support staged publishing, where a version needs approval before it goes live, and npm can now approve a batch of related packages with one 2FA prompt. GitHub Actions workflow lockfiles pin actions and their dependencies, and `pull_request_target` is blocked by default in public repos.
  Sources: [JavaScript Weekly #808](../nodejs/2026-10-27-javascript-weekly-808-gta-engine-typescript-7-1.md), [Node Weekly #650](../nodejs/2026-12-03-node-weekly-event-loop-monitor-misses-stall.md), [Node Weekly #645](../nodejs/2026-10-29-node-weekly-645-brotli-security-node-26-lts.md)
- Some old dependencies won't be fixed. tar 8 has dozens of security fixes that won't be backported to tar 7, which npm still bundles. Any code that extracts third-party tarballs should move to tar 8.
  Sources: [Node Weekly #650](../nodejs/2026-12-03-node-weekly-event-loop-monitor-misses-stall.md)

### Event loop, memory and throughput
- Don't trust `monitorEventLoopDelay()` alone to catch stalls. After a 3-second block it reported a p99 of about 11 ms, because the histogram doesn't correct for samples it skipped. Pair it with a timer-drift watchdog.
  Sources: [Node Weekly #650](../nodejs/2026-12-03-node-weekly-event-loop-monitor-misses-stall.md)
- Memory defaults are moving under you. Node 27 sets the default heap limit to half of physical memory, clamped between 256 MB and 4 GB, and counts Buffer memory toward it. Node 24.18's larger `Buffer.poolSize` made long-lived HTTP servers grow steadily until people set it back to 8192.
  Sources: [Node Weekly #646](../nodejs/2026-11-05-node-weekly-646-node-27-first-alpha.md), [Node Weekly #648](../nodejs/2026-11-19-node-weekly-648-time-travel-debugging.md)
- A tracing GC's cost scales with the number of live objects, not with bytes. A large cache of small objects causes pauses; the same data in typed arrays or Buffers mostly doesn't. The Discord/JVM measurements carry over to V8.
  Sources: [GC pressure and Discord's Rust move](../backend-apis/2026-11-30-javatsc-gc-pressure-discord-rust-move.md)
- The HTTP layer still has headroom. A proposed batched mode for `http.createServer()` does socket handling and parsing in native code and hands requests to JS in batches, going from 36k to 83k req/s in a basic test with Express and Fastify tests passing. NestJS on raw `node:http` gives about 50% more req/s than on Express, and the Ada 4.1 URL parser is about 2x faster.
  Sources: [Node Weekly #651](../nodejs/2026-12-10-node-weekly-651-batched-http-server-mode.md), [Node Weekly #650](../nodejs/2026-12-03-node-weekly-event-loop-monitor-misses-stall.md), [Bytes #540](../nodejs/2026-11-21-bytes-540-solid-2-thriving.md)
- Validation and serialisation can be the hot path. Moving from Zod 3 to 4 cut CPU by a third for a service doing 100M parses a day, and JSON parsing costs CPU and GC more than it costs bandwidth.
  Sources: [JavaScript Weekly #807](../nodejs/2026-10-20-javascript-weekly-807-rust-port-of-typescript.md), [Node Weekly #644](../nodejs/2026-10-15-node-weekly-644-nodeconf-eu-talks.md), [Hidden cost of JSON](../backend-apis/2026-12-10-thebackenddevelopers-hidden-cost-of-json-binary-schemas.md)

### Concurrency beyond the single thread
- The event loop gives concurrency but no parallelism. It suits I/O-bound work and makes CPU-bound work, such as image decoding or heavy parsing, worse. Move that work to worker threads or separate processes behind a bounded queue that rejects quickly when full.
  Sources: [Concurrency vs parallelism](../backend-apis/2026-11-18-designgurus-concurrency-vs-parallelism.md), [Image proxy load shedding](../backend-apis/2026-11-04-javatsc-day-83-image-proxy-resize.md)
- Lighter options for parallel JS are on the way. An experimental green-threads/lightweight-workers PR runs one V8 isolate per worker on a small OS thread pool, with no Node APIs: about 1 GB for a thousand workers against about 6.7 GB for regular worker threads. Browser-style Web Workers are on by default on main, and a shared-structs implementation lets threads share objects instead of copying them.
  Sources: [Node Weekly #647](../nodejs/2026-11-12-node-weekly-647-green-threads-security-releases.md), [Node Weekly #648](../nodejs/2026-11-19-node-weekly-648-time-travel-debugging.md), [JavaScript Weekly #808](../nodejs/2026-10-27-javascript-weekly-808-gta-engine-typescript-7-1.md)
- At scale, worker threads are already a consolidation tool. X merged three servers into one Fastify + Platformatic Watt service using worker threads on Node 26, and still had to chase event-loop stalls in its streaming path.
  Sources: [Node Weekly #647](../nodejs/2026-11-12-node-weekly-647-green-threads-security-releases.md)
- Request context has to survive concurrency limiters. p-queue 10 runs tasks in the caller's AsyncLocalStorage context, but ALS also keeps whatever it references alive: react-query timers holding requests through ALS pushed one SSR pod from about 1.2 to 4.8 GiB.
  Sources: [Node Weekly #644](../nodejs/2026-10-15-node-weekly-644-nodeconf-eu-talks.md), [AWS emulator digest](../devops-observability/2026-11-16-hungrymindsdev-aws-emulator-fake-cloud.md)

### Built-ins that replace dependencies
- The runtime now covers ground that used to need packages. `node:sqlite` is stable in the Node 27 alpha and has virtual tables. The test runner has mocks and promise helpers. Node 26.14 adds `fs.mkstemp()` for atomic temp files, Node 24.22 adds `util.throttle`/`debounce`, and Node 27 brings native `fs.glob`, `node:net/promises` and iterator helpers. An experimental YAML parser has landed on main, and built-in JSON (simdjson) and pprof profiler modules are proposed.
  Sources: [Node Weekly #649](../nodejs/2026-11-26-node-weekly-649-node-sqlite-stable.md), [JavaScript Weekly #813](../nodejs/2026-12-02-javascript-weekly-813-table-libraries-vite-8-4.md), [Node Weekly #646](../nodejs/2026-11-05-node-weekly-646-node-27-first-alpha.md), [Node Weekly #651](../nodejs/2026-12-10-node-weekly-651-batched-http-server-mode.md)
- The permission model, partly inherited from Deno's deny-by-default design, is stable and gains `--allow-env` in 27. Config files, stable in 26.12, can hold runtime, test, watch and permission settings in one place instead of long CLI flags.
  Sources: [Bytes: eulogy for Deno](../nodejs/2026-10-14-bytes-eulogy-for-deno.md), [Node Weekly #644](../nodejs/2026-10-15-node-weekly-644-nodeconf-eu-talks.md), [Node Weekly #646](../nodejs/2026-11-05-node-weekly-646-node-27-first-alpha.md)
- Observability hooks are becoming built in. Express 5's router publishes `diagnostics_channel` TracingChannel events, so APMs no longer need monkey patching. OpenTelemetry JS 3.0 merges the Node and web SDKs, ships dual ESM/CJS builds with strict exports (deep imports break), needs Node 22.15+, and makes logs stable.
  Sources: [Node Weekly #648](../nodejs/2026-11-19-node-weekly-648-time-travel-debugging.md), [Node Weekly #645](../nodejs/2026-10-29-node-weekly-645-brotli-security-node-26-lts.md)
- The module story is settling on ESM. 47.6% of popular packages ship ESM and 22% are ESM-only. Node 26.12 can load most ES modules synchronously, Import Text (`with { type: 'text' }`) reached Stage 4, and an experimental flag strips TypeScript types inside private workspace packages.
  Sources: [JavaScript Weekly #814](../nodejs/2026-12-09-javascript-weekly-814-eslint-not-rust.md), [JavaScript Weekly #807](../nodejs/2026-10-20-javascript-weekly-807-rust-port-of-typescript.md), [Node Weekly #645](../nodejs/2026-10-29-node-weekly-645-brotli-security-node-26-lts.md)

### Frameworks, runtimes and deploy targets
- Deno is winding down as an independent runtime: its team joined Cloudflare, Deno Deploy shuts within six months and JSR moves to Cloudflare. Its ideas live on in Node and Bun (permissions, web-standard APIs, running TypeScript directly). Node is the safe default; Bun is the main alternative and ships its own type checker, formatter and security fixes.
  Sources: [JavaScript Weekly #806](../nodejs/2026-10-13-javascript-weekly-806-deno-joins-cloudflare.md), [Bytes: eulogy for Deno](../nodejs/2026-10-14-bytes-eulogy-for-deno.md), [JavaScript Weekly #812](../nodejs/2026-11-25-javascript-weekly-812-bundler-free-npm-imports.md)
- Server frameworks are converging on web-standard Request/Response and ESM-only (Hono 5, H3 v2), so one handler can run on Node, Bun and Workers. The handler is portable but the config isn't: Bun reads `process.env`, while Workers inject secrets through a typed binding.
  Sources: [JavaScript Weekly #806](../nodejs/2026-10-13-javascript-weekly-806-deno-joins-cloudflare.md), [Node Weekly #651](../nodejs/2026-12-10-node-weekly-651-batched-http-server-mode.md), ["Built for AI" label](../backend-apis/2026-12-01-ipenewsletter-built-for-ai-label-agent-ready-apis.md)
- Lambda Web Functions run an ordinary port-listening Express, Fastify or Hono server on Lambda. Up to 128 concurrent requests share one warm environment, and billing is on active CPU plus memory, so I/O-heavy APIs stop paying for idle wait. Classic event handlers still fit SQS, S3 and scheduled work.
  Sources: [Lambda Web Functions](../cloud-aws/2026-10-21-thecloudengineers-lambda-web-functions.md), [Node Weekly #644](../nodejs/2026-10-15-node-weekly-644-nodeconf-eu-talks.md)
- Full-stack frameworks are pushing type safety across the client/server boundary. In TanStack Start 1.0, types flow from route params through loaders to server functions, so a renamed param fails at compile time. Teams that moved off Next.js reported large build and load-time gains (Railway builds went from over 10 min to under 2). Solid 2.0 likewise puts server functions in its core.
  Sources: [Bytes: TanStack strikes back](../nodejs/2026-10-17-bytes-tanstack-strikes-back.md), [Bytes #540](../nodejs/2026-11-21-bytes-540-solid-2-thriving.md)
- In a 22-stack benchmark of the same Postgres-backed API, the runtime mattered more than the framework. A separate WebSocket relay test put Node 26 with uWebSockets.js near a C baseline and ahead of Bun and Deno, reversing an older result that came from a bug.
  Sources: [Node Weekly #647](../nodejs/2026-11-12-node-weekly-647-green-threads-security-releases.md), [Node Weekly #644](../nodejs/2026-10-15-node-weekly-644-nodeconf-eu-talks.md)

### Tooling goes native, and agents become users
- Core JS tooling is moving to native code while Node stays the place for configuration. TypeScript 7 is a Go binary; several ports followed, claiming 2-8x faster checks (one adopter went from 80 s to 7 s), and TS 7.1 RC claims up to 2.2x over 7.0. Parcel 3 is a single Rust binary that dropped its disk cache because cache invalidation became the bottleneck.
  Sources: [JavaScript Weekly #807](../nodejs/2026-10-20-javascript-weekly-807-rust-port-of-typescript.md), [Bytes: TS compiler journey](../nodejs/2026-10-21-bytes-typescript-compiler-journey-from-hell.md), [Bytes: Parcel's Rust wave](../nodejs/2026-11-06-bytes-parcels-big-rust-wave.md), [JavaScript Weekly #814](../nodejs/2026-12-09-javascript-weekly-814-eslint-not-rust.md)
- A rewrite isn't automatically worth it. ESLint is staying in JS because its plugin ecosystem is the product. GitHub's TypeScript-to-Rust port of Copilot paid off mainly because an embedded Node sidecar cost memory and startup time once many clients shared a host, and protected end-to-end tests were the real specification.
  Sources: [JavaScript Weekly #814](../nodejs/2026-12-09-javascript-weekly-814-eslint-not-rust.md), [Copilot TS to Rust](../ai-engineering/2026-11-10-bytebytego-github-copilot-typescript-to-rust.md), [Porting to Rust](../architecture/2026-11-02-ryanlpeterman-port-codebase-to-rust-stephen-toub.md)
- TypeScript 7 broke the in-process compiler API, so tools now talk to it over a client/server protocol. TS 7.1 "content mappers" let the compiler type-check `.sql`, `.graphql`, `.vue` and similar files through virtual TS files with span mappings; Reylo uses this to infer types for SQL imports.
  Sources: [Bytes: TS compiler journey](../nodejs/2026-10-21-bytes-typescript-compiler-journey-from-hell.md), [Bytes #533](../nodejs/2026-10-28-bytes-533-typescript-content-mappers.md), [Node Weekly #645](../nodejs/2026-10-29-node-weekly-645-brotli-security-node-26-lts.md)
- Coding agents tend to miss newer Node APIs (`node:sqlite`, the permission model, the test runner) and fall back on dated patterns. "Agent skills" and agent-oriented error output (location, cause, suggested fix) are the emerging fix.
  Sources: [Node Weekly #648](../nodejs/2026-11-19-node-weekly-648-time-travel-debugging.md), [JavaScript Weekly #811](../nodejs/2026-11-17-javascript-weekly-811-what-ai-gets-wrong.md), [Bytes #540](../nodejs/2026-11-21-bytes-540-solid-2-thriving.md)
- As agents write more of the code, verification is getting more attention. TanStack Oracles checks plain-English "laws" across thousands of generated scenarios and has already found bugs in lru-cache. Lean-style formal proofs are reaching JS developers as independent evidence that code is correct. Agent-generated PR volume is also stressing source control: Anthropic rebuilt its system for about 30,000 merges a day.
  Sources: [JavaScript Weekly #814](../nodejs/2026-12-09-javascript-weekly-814-eslint-not-rust.md), [Bytes #544](../nodejs/2026-12-10-bytes-544-leanning-in-formal-verification.md), [Bytes: TanStack strikes back](../nodejs/2026-10-17-bytes-tanstack-strikes-back.md)
- Reliable pipelines in TypeScript come down to the same plumbing whatever platform you use: dedupe on (source, external id), derive idempotency keys from the source, retry 5xx/429 with backoff, put a shared concurrency-limited queue in front of each external API, and give LLM steps a structured output schema.
  Sources: [Coding Challenge #148](../nodejs/2026-11-28-codingchallenges-148-developer-signal.md)

## Common pitfalls
- **Logging errors with `JSON.stringify(err)`.** It returns `{}` because Error properties aren't enumerable, so stacks and `cause` chains vanish from logs. Use your logger's error serialiser (Pino/Winston) and test that causes survive worker boundaries.
  Sources: [JavaScript Weekly #811](../nodejs/2026-11-17-javascript-weekly-811-what-ai-gets-wrong.md)
- **Trusting the default heap in containers.** Node 27 sizes the heap from physical memory and counts Buffers, which may not match a cgroup limit. Set `--max-old-space-size` explicitly from the pod's memory limit.
  Sources: [Node Weekly #646](../nodejs/2026-11-05-node-weekly-646-node-27-first-alpha.md)
- **Mixed-version clusters sharing serialised data.** In Node 27, `v8.serialize()`, `structuredClone()` and `postMessage()` use a format older versions can't read. Roll caches and queues that store V8-serialised blobs carefully, or use JSON/protobuf.
  Sources: [Node Weekly #646](../nodejs/2026-11-05-node-weekly-646-node-27-first-alpha.md)
- **`response.clone()` to peek at a fetch body.** If the clone is never read, the whole body stays buffered in memory. Peek through a TransformStream instead.
  Sources: [Node Weekly #651](../nodejs/2026-12-10-node-weekly-651-batched-http-server-mode.md)
- **Decompressing untrusted input with no limits.** Brotli/gzip paths were where the worst CVEs and the body-parser crash lived. Cap decompressed size and patch zlib-related releases first.
  Sources: [JavaScript Weekly #808](../nodejs/2026-10-27-javascript-weekly-808-gta-engine-typescript-7-1.md), [Node Weekly #645](../nodejs/2026-10-29-node-weekly-645-brotli-security-node-26-lts.md)
- **Treating a clean `npm audit` or valid provenance as "safe".** Vendored code isn't scanned and provenance can be hijacked. Add a release cooldown, lockfile review and a scanner that reads bundled code.
  Sources: [Node Weekly #649](../nodejs/2026-11-26-node-weekly-649-node-sqlite-stable.md), [Node Weekly #647](../nodejs/2026-11-12-node-weekly-647-green-threads-security-releases.md)
- **Fire-and-forget work after the response on serverless.** On Vercel-style hosts the process freezes once the response is sent, so a "background" email silently never sends. Queue it, or await it before responding.
  Sources: [AI breaks prod](../llm-usage/2026-11-26-ipenewsletter-ai-break-prod-working-build.md)
- **Polling a jobs table by `created_at`.** A transaction that started first can commit last, so a timestamp cursor skips rows. Use commit-ordered sequences, overlap windows, `SKIP LOCKED` or an outbox/CDC feed.
  Sources: [Bytes #534](../nodejs/2026-10-31-bytes-534-agent-terminal-multiplexing.md)
- **Keep-alive timeouts that don't match the load balancer.** If Node's `server.keepAliveTimeout` is shorter than the LB's idle timeout, the LB reuses sockets Node has already closed and you get sporadic 502s. Set Node's slightly longer.
  Sources: [HTTP/1 vs 2 vs 3, part 1](../backend-apis/2026-10-15-systemdesignone-http1-vs-http2-vs-http3-part-1.md)
- **Classic JS API traps that show up in reviews.** `push` returns the new length, `concat` returns a new array, `URLSearchParams.set` overwrites (use `append` for repeated keys), and `??` can't mix with `&&`/`||` without parentheses.
  Sources: [Bytes: eulogy for Deno](../nodejs/2026-10-14-bytes-eulogy-for-deno.md), [Bytes: TS compiler journey](../nodejs/2026-10-21-bytes-typescript-compiler-journey-from-hell.md), [Bytes #533](../nodejs/2026-10-28-bytes-533-typescript-content-mappers.md), [Bytes #541](../databases/2026-11-25-bytes-feeding-your-agents-raw-sql.md)

## Open questions
- **Does TypeScript help coding agents?** An Evil Martians benchmark found agents solved JS issues as often as TS ones, with type errors costing under 1% of agent time. The agent-tooling notes still list strict TS types as a signal agents prefer when choosing SDKs. Both can be true (types matter more for discovery than for fixing), but it's worth testing on your own repo. Sources: [JavaScript Weekly #813](../nodejs/2026-12-02-javascript-weekly-813-table-libraries-vite-8-4.md), [Node Weekly #649](../nodejs/2026-11-26-node-weekly-649-node-sqlite-stable.md), [Next user is a coding agent](../backend-apis/2026-10-20-ipenewsletter-next-user-is-a-coding-agent.md)
- **How much will batched HTTP mode give you?** The 36k to 83k req/s figure comes from a basic benchmark. Real handlers with database calls will see much less. Track the PR and measure on a real service before planning around it. Sources: [Node Weekly #651](../nodejs/2026-12-10-node-weekly-651-batched-http-server-mode.md)
- **Benchmarks flip.** The WebSocket benchmark reversed an earlier result once a bug was fixed, and "runtime matters more than framework" comes from a single study. Treat runtime comparisons as hypotheses. Sources: [Node Weekly #644](../nodejs/2026-10-15-node-weekly-644-nodeconf-eu-talks.md), [Node Weekly #647](../nodejs/2026-11-12-node-weekly-647-green-threads-security-releases.md)
- **Regressions from security upgrades.** After the December releases, some users reported socket hang-ups on outbound HTTPS through proxies. Run outbound-HTTPS smoke tests in staging before rolling patches out. Sources: [Node Weekly #651](../nodejs/2026-12-10-node-weekly-651-batched-http-server-mode.md)
- **Lambda Web Functions vs containers on cost and cold starts.** The notes only give the vendor's framing; nobody has published a measured comparison yet. Sources: [Lambda Web Functions](../cloud-aws/2026-10-21-thecloudengineers-lambda-web-functions.md), [JavaScript Weekly #806](../nodejs/2026-10-13-javascript-weekly-806-deno-joins-cloudflare.md)
- **Lightweight workers have no Node APIs.** It isn't yet clear which real workloads (parsing, crypto, templating) fit inside that limit. Sources: [Node Weekly #647](../nodejs/2026-11-12-node-weekly-647-green-threads-security-releases.md)

## What to learn next
1. Move one service to Node 26 LTS in its Docker image and CI. Set `--max-old-space-size` from the pod limit and confirm `keepAliveTimeout` against the ALB. Start with [Node Weekly #645](../nodejs/2026-10-29-node-weekly-645-brotli-security-node-26-lts.md) and [Node Weekly #646](../nodejs/2026-11-05-node-weekly-646-node-27-first-alpha.md).
2. Add an event-loop stall watchdog (timer drift) next to `monitorEventLoopDelay()` and export both as metrics. See [Node Weekly #650](../nodejs/2026-12-03-node-weekly-event-loop-monitor-misses-stall.md).
3. Harden npm intake for the webhook and finance services: a minimum release age, `--ignore-scripts` where possible, lockfile diffs in PR review, and a scanner that covers vendored code. Read [JavaScript Weekly #809](../nodejs/2026-11-04-javascript-weekly-809-ai-cost-of-js-frameworks.md) and [Supply chains as attack surface](../security/2026-10-28-thebackenddevelopers-software-supply-chains-attack-surface.md).
4. Instrument an Express 5 or Fastify service with OpenTelemetry JS 3.0 using `diagnostics_channel` instead of monkey patching. See [Node Weekly #648](../nodejs/2026-11-19-node-weekly-648-time-travel-debugging.md).
5. Move one CPU-heavy step (PDF/image work, large JSON transforms) into `worker_threads` behind a bounded queue that returns 503 when full. See [Image proxy load shedding](../backend-apis/2026-11-04-javatsc-day-83-image-proxy-resize.md).
6. Replace a small dependency with a built-in: `node:sqlite` for test fixtures or local caches, the built-in test runner's mocks instead of Jest. See [Node Weekly #649](../nodejs/2026-11-26-node-weekly-649-node-sqlite-stable.md).
7. Deploy one Express API as a Lambda Web Function and compare cost and cold starts with the same app on ECS. See [Lambda Web Functions](../cloud-aws/2026-10-21-thecloudengineers-lambda-web-functions.md).
