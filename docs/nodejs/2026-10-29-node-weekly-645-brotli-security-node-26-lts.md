---
title: "Node Weekly #645: Node security releases to fix a Brotli flaw"
source: "Node Weekly"
date: 2026-10-29
topic: nodejs
tags: [node-weekly, nodejs-releases, security-releases, opentelemetry, typescript]
link: "https://nodeweekly.com/issues/645"
gmail_thread: "1a1884e41f90181e"
---

## Summary

This issue leads with Node.js 26 "Lithium" becoming the Active LTS line (supported until April 2029), with Node 24 moving to maintenance and Node 27's first alpha arriving under the new annual release schedule. It urges upgrading for the October security releases, which fix ten CVEs including "Node2Shell", a Brotli decoder flaw that can allow remote code execution when decompressing malicious data. It also covers an Express body-parser crash bug, OpenTelemetry JS 3.0, a debate about a JavaScript runtime monoculture after Deno's wind-down, and new tooling such as Reylo and dependency-cruiser.

## Key takeaways

- Node 26 is now the LTS line to target for production; Node 24 is in maintenance, and 22 stays in maintenance until April 2027.
- Upgrade to 26.12.1 / 24.22.1 / 22.23.4: CVE-level fixes include an out-of-bounds write in the bundled Brotli decoder reachable via node:zlib.
- Express's body-parser had a bug where trailing bytes after a gzipped body could crash a process (fixed in 2.4.0 and 1.20.9).
- Node merged an experimental flag to strip TypeScript types inside node_modules, only for packages marked private (e.g. monorepo workspaces).
- OpenTelemetry JS 3.0 ships dual ESM/CJS builds with strict exports maps (deep imports break) and merges the Node, web and base trace SDKs; a Node-org "microtel" repo prototypes built-in telemetry.
- GitHub Actions workflow lockfiles are GA, letting you pin actions and their dependencies.
- Tools: Reylo imports .sql files into TypeScript with inferred types (via TS 7.1 content mappers); dependency-cruiser enforces import rules in CI; Verdaccio 7 adds staged publishing and 2FA.

## Links

### Featured

- [Node.js 26 'Lithium' Is Now the Active LTS Line](https://nodejs.org/en/blog/release/v26.13.0) — Release notes for 26.13.0, which moves Node 26 to LTS with support until April 2029; it is mostly a metadata change from 26.12.1 and notes that Linux binaries link against libatomic.
- [Node.js releases page](https://nodejs.org/en/about/previous-releases) — Explains the Current, Active LTS and Maintenance phases, the 30-month support window, the switch to annual majors from v27, and shows the release schedule graph.
- [Node 27 first alpha release PR](https://github.com/nodejs/node/pull/67062) — The release-proposal PR for 27.0.0's first alpha, listing changes such as removing the legacy AsyncLocalStorage implementation, requiring OpenSSL 3+, npm 12.1, `--allow-env` and an experimental `net/promises` API.
- [Evolving the Node.js release schedule](https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule) — Announcement of one major per year from 2027, every major becoming LTS, and a new six-month Alpha channel that may contain breaking changes before Current and 30 months of LTS.
- [Upgrade Now: Node's October Security Releases Fix a Brotli Flaw](https://nodejs.org/en/blog/vulnerability/october-2026-security-releases) — The October advisory for 26.x, 24.x and 22.x, covering DNS and TLS validation bugs, HTTP Agent and entropy issues, and the high-severity Brotli decoder out-of-bounds write.
- [Brotli decoder out-of-bounds write (CVE-2026-111497)](https://nodejs.org/en/blog/vulnerability/october-2026-security-releases#nodejs-brotli-decoder-out-of-bounds-write-permits-remote-code-execution-cve-2026-111497---high) — The advisory's entry for the bundled Brotli decoder bug, which can allow remote code execution when untrusted compressed data is decoded.
- [Node2Shell: From Brotli Data to Remote Code Execution](https://www.imperva.com/blog/node2shell-from-brotli-data-to-remote-code-execution/) — Imperva's red team shows a working RCE against a vulnerable Node build, confirms the fixed release rejects the input, and advises patching and auditing code that decodes Brotli data.

### In brief

- [Express explains a body-parser bug (CVE-2026-111181)](https://expressjs.com/en/blog/2026-10-28-cve-2026-111181/) — With inflation enabled, a crafted compressed request leaves the decompression stream unterminated and throws an uncaught exception that crashes the server; body-parser 2.0.0-2.3.0 and 1.20.8 and earlier are affected.
- [TSC vote on stripping types in node_modules](https://github.com/nodejs/TSC/issues/1900) — The TSC issue asking whether to land the private-modules type-stripping flag; the vote passed and the PR was merged on 25 October 2026.
- [PR: strip types from TypeScript in node_modules for private packages](https://github.com/nodejs/node/pull/63869) — Adds `--experimental-strip-private-modules`, which strips types under node_modules only when the package is marked private, aimed at copied-in code from pnpm deploy or Docker builds.
- [Electron 45](https://www.electronjs.org/blog/electron-45-0) — Release post for Electron 45 with Chromium 156, V8 15.6 and Node 24.22, faster startup, an experimental Prompt API, and removal of Node shims from sandboxed preloads; 42.x is now unsupported.
- [GitHub Actions workflow lockfiles are generally available](https://github.blog/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available) — Changelog entry: lockfiles pin actions and their dependencies, are generated with the gh actions-lock extension, can be updated by Dependabot and enforced by admins.

### Articles

- [The Web Can't Afford a JavaScript Runtime Monoculture](https://redmonk.com/kholterhoff/2026/10/27/js-runtime-monoculture/) — RedMonk's Kate Holterhoff argues that with Deno winding down, leaving Node, Bun and workerd, the ecosystem risks the stagnation seen with IE6 and early Node, and needs independent implementations.
- [Deno issue on its future and a possible foundation](https://github.com/denoland/deno/issues/37030#issuecomment-6310897867) — Pinned Deno issue laying out bug fixes, security updates and canaries through October 2027 with no new features; the foundation idea, such as the OpenJS Foundation, is raised in the comments.
- [Beginning of the Ende](https://blog.webb.page/WM-105) — A blog post criticising VC-backed tooling being abandoned and announcing Ende, a Deno fork that will drop Node compatibility and focus on per-module permissions.
- [Reylo: Import .sql Files into TypeScript with Full Type Inference](https://reylo.dev/) — Reylo infers row and parameter types from SQL files using your live database (Postgres, MySQL, SQLite, SQL Server) and includes a CLI for writing and running migrations.
- [TypeScript 7.1 beta: content mappers](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1-beta/#content-mappers) — TypeScript 7.1 beta announcement with import attributes in ambient modules, source phase imports, ES2026 target, a reorganised API and performance gains; the linked section covers content mappers.
- [Why Parallel Publishes Can Briefly Break npm Installs](https://www.vlt.io/blog/consistent-ish-graph) — vlt found 22% of packages reach the npm registry before their dependencies, often from bulk monorepo releases like the AWS SDK, and changed its replication to keep the graph more consistent.
- [`node:vfs`: What Shipped, How It Works, and Its Limits](https://blog.platformatic.dev/article-slug-node-vfs-nodejs-virtual-filesystem) — Matteo Collina explains Node's virtual filesystem added across 26.4 to 26.10: memory, real-FS and ZIP providers, mounting, module-loader integration, and limits with native addons.

### Code and tools

- [Dependency Cruiser](https://github.com/sverweij/dependency-cruiser) — Repo for the tool that validates dependency rules (for example no circular imports) in CI and renders dependency graphs; 18.7 per the issue.
- [Dependency Cruiser real-world samples](https://github.com/sverweij/dependency-cruiser/blob/main/doc/real-world-samples.md) — Graphs generated for projects such as Commander, Chalk, Yarn 2 and React, with the commands to reproduce each.
- [OpenTelemetry JS 3.0 migration guide](https://github.com/open-telemetry/opentelemetry-js/blob/main/doc/3.x/migration-guide.md) — 3.x needs Node 22.15+, removes api-logs and the Jaeger packages, merges the base, node and web trace SDKs into `sdk-trace`, and drops deprecated options and re-exports.
- [microtel](https://github.com/nodejs/microtel) — An experimental, not-yet-usable Node.js org project implementing parts of OpenTelemetry (HTTP tracing, OTLP/JSON export, W3C Trace Context) with the aim of landing in Node core.
- [bundle: Ship a Node App as One Signed File](https://bundle.pipobscure.com/) — Experimental tool that observes an app's file use, archives and audits it, and signs the result so it runs on Node's VFS without npm install; needs Node 26.11.1+.
- [gpuix-svelte: Native Desktop Apps from Svelte, No Webview](https://gpuix-svelte.stanislav.garden/) — A Svelte renderer that draws native macOS, Windows and Linux apps with GPUI instead of a DOM, with hot reload, styling and headless testing.
- [GPUI](https://gpui.rs/) — Rust UI framework from the Zed team that renders on the GPU, with React-like declarative views and Tailwind-style styling methods.
- [gpuix-svelte GitHub repo](https://github.com/khromov/gpuix-svelte) — Source code for gpuix-svelte.
- [sqlite-js-stream: Litestream, Rewritten for Node by an AI Agent](https://blog.platformatic.dev/sqlite-js-stream-litestream-nodejs) — Platformatic's TypeScript port of Litestream runs in-process on node:sqlite, streaming WAL changes to S3 with bounded memory as a disaster-recovery tool, built with AI help.
- [Litestream](https://litestream.io/) — The original Go tool that continuously replicates SQLite changes to cloud or local storage as a separate process.
- [Chokidar 6.0 release](https://github.com/paulmillr/chokidar/releases/tag/6.0.0) — Release of the rewritten file-watching library, which now confirms changes on disk before emitting events.
- [Verdaccio](https://github.com/verdaccio/verdaccio) — Repo for the lightweight self-hosted npm registry and proxy.
- [What's new in Verdaccio 7](https://verdaccio.org/blog/2026/10/25/verdaccio-7-release) — Release post covering staged publishing, 2FA, ownership checks on deprecate/unpublish/dist-tag, a refreshed UI, pure ESM plugins, and a Node 24+ requirement.
- [AVA](https://github.com/avajs/ava) — Repo for the long-running Node test runner; 8.2 is a fixes release.
- [AVA v8.1.0 release](https://github.com/avajs/ava/releases/tag/v8.1.0) — The release the issue credits with up to 50% faster runs on common workloads.
- [path-to-regexp](https://github.com/pillarjs/path-to-regexp) — Repo for the library that turns route paths like /user/:name into regular expressions, used by Express.
- [path-to-regexp v9.0.0 release](https://github.com/pillarjs/path-to-regexp/releases/tag/v9.0.0) — v9 is ESM only and subtly changes how ambiguous segments match.
- [Directus](https://github.com/directus/directus) — Repo for the platform that wraps any SQL database with REST and GraphQL APIs, an admin Studio and an MCP server; 12.6 per the issue.
- [Croner](https://github.com/Hexagon/croner) — Repo for the library that schedules functions or evaluates cron expressions; 11.0 per the issue.

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 26.13.0 makes Node 26 the Active LTS (to April 2029) and 26.12.1, 24.22.1 and 22.23.4 fix ten CVEs including the Brotli RCE. · area: runtime
- [body-parser](https://www.npmjs.com/package/body-parser) — Express body parsing middleware; 2.4.0 and 1.20.9 fix a crash from trailing bytes after a gzipped body. · area: web-frameworks
- [electron](https://www.npmjs.com/package/electron) — Desktop app framework; 45 moves to Chromium 156, V8 15.6 and Node 24.22 and removes Buffer and setImmediate from sandboxed preloads. · area: frontend-ui
- [GitHub Actions workflow lockfiles](https://github.blog/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available) — Now GA; pin actions and their dependencies in workflows. · area: devops-infra
- [workerd](https://github.com/cloudflare/workerd) — Cloudflare's Workers runtime, one of the remaining major server runtimes. · area: runtime
- [Bun](https://bun.sh/) — JavaScript runtime mentioned in the monoculture debate. · area: runtime
- [Ende](https://blog.webb.page/WM-105) — Early community fork of Deno without Node compatibility. · area: runtime
- [Reylo](https://reylo.dev/) — Import .sql files into TypeScript with inferred row and param types, plus migrations; relies on TypeScript 7.1 content mappers. · area: databases-orms
- [typescript](https://www.npmjs.com/package/typescript) — 7.1 beta adds content mappers, import attributes in ambient modules and source phase imports. · area: build-tooling
- [vlt](https://www.vlt.io/) — Package manager and registry service whose team studied inconsistent npm publishes. · area: build-tooling
- [dependency-cruiser](https://www.npmjs.com/package/dependency-cruiser) — Validate and visualise module dependencies against rules in CI; 18.7 released. · area: build-tooling
- [@opentelemetry/sdk-node](https://www.npmjs.com/package/@opentelemetry/sdk-node) — OpenTelemetry JS SDK; 3.0 ships dual ESM/CJS builds with strict exports maps and merges the trace SDKs into one package. · area: observability
- [microtel](https://github.com/nodejs/microtel) — Experimental minimal OpenTelemetry implementation meant to land in Node core. · area: observability
- [bundle](https://bundle.pipobscure.com/) — Ships a Node app and its dependency tree as one signed ZIP that runs on Node 26's VFS. · area: build-tooling
- [gpuix-svelte](https://github.com/khromov/gpuix-svelte) — Native desktop apps from Svelte components drawn by GPUI, running in Node or Bun; experimental. · area: frontend-ui
- [GPUI](https://gpui.rs/) — GPU-accelerated Rust UI framework behind the Zed editor. · area: frontend-ui
- [sqlite-js-stream](https://blog.platformatic.dev/sqlite-js-stream-litestream-nodejs) — TypeScript port of Litestream that streams SQLite WAL to S3 from inside a Node process using node:sqlite. · area: databases-orms
- [Litestream](https://litestream.io/) — Streaming replication for SQLite to object storage. · area: databases-orms
- [chokidar](https://www.npmjs.com/package/chokidar) — File watching library; 6.0 is a rewrite that confirms changes against the filesystem before emitting events. · area: utilities
- [verdaccio](https://www.npmjs.com/package/verdaccio) — Self-hosted private npm registry and proxy; 7.0 adds staged publishing and 2FA and needs Node 24+. · area: security
- [ava](https://www.npmjs.com/package/ava) — Node test runner; 8.1 up to 50% faster, 8.2 brings fixes. · area: testing
- [path-to-regexp](https://www.npmjs.com/package/path-to-regexp) — Converts route paths to regular expressions; 9.0 is ESM only with a change to ambiguous segment matching. · area: web-frameworks
- [directus](https://www.npmjs.com/package/directus) — Instant REST and GraphQL APIs plus a management Studio and MCP server over any SQL database; 12.6 released. · area: databases-orms
- [croner](https://www.npmjs.com/package/croner) — Cron scheduling and cron expression evaluation; 11.0 released. · area: utilities

## Worth learning next

- Planning a Node LTS upgrade in Docker images and CI, and tracking security releases for zlib/HTTP parsing paths.
- Instrumenting Node.js services with OpenTelemetry (traces and metrics) and the 3.0 migration.

## Source

- Issue on the web: https://nodeweekly.com/issues/645
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1884e41f90181e)
