---
title: "Node Weekly #569: Another way to look inside your npm packages"
source: "Node Weekly"
date: 2025-03-11
topic: nodejs
tags: [node-weekly, npm, dependencies, supply-chain-security, eol-cve, postgres]
link: "https://nodeweekly.com/issues/569"
gmail_thread: "19585ed460dd4a19"
---

## Summary

Anthony Fu's Node Modules Inspector runs pnpm in the browser to install a package and visualise its dependency tree. Deno compares its TypeScript story with Node's new type stripping, and the Node project revises its plan for CVEs covering end-of-life versions. The issue also covers Bun's better Node-API support, another wave of North Korean npm malware, PGlite, Electron 35 and zx 8.4.

## Key takeaways

- Node Modules Inspector (node-modules.dev) lets you inspect any package's full dependency graph in the browser with no local install.
- The Node project updated its approach to CVEs for EOL versions after pushback on the original plan.
- Bun 1.2.5 greatly improves Node-API compatibility for native addons.
- The Lazarus group published a new wave of malicious npm packages; keep vetting new dependencies.
- PGlite runs a real Postgres build in WebAssembly inside Node, Bun, Deno or the browser, useful for tests.
- Electron 35 moves to Chromium 134 and Node 22.14 and adds preload scripts for Service Workers.

## Links

### Featured

- [Node Modules Inspector](https://node-modules.dev/) — Anthony Fu's browser tool that installs a package with pnpm and analyses its dependencies (summary from the issue)
- [Zach Leatherman using the inspector](https://bsky.app/profile/zachleat.com/post/3ljleqm7tsk2p) — A post showing the tool in use on a real project (summary from the issue)
- [Node Added TypeScript Support, But What Does That Mean for Deno?](https://deno.com/blog/typescript-in-node-vs-deno) — Deno compares its built-in TypeScript experience with Node's (summary from the issue)
- [Updates on CVE for End-of-Life Versions](https://nodejs.org/en/blog/vulnerability/updates-cve-for-end-of-life) — Rafael Gonzaga describes the revised plan for EOL CVEs (summary from the issue)
- [Upcoming CVE for EOL versions](https://nodejs.org/en/blog/vulnerability/upcoming-cve-for-eol-versions) — The original announcement the update revises (summary from the issue)
- [EOL CVE dubbed the worst CVE of the year](https://socket.dev/blog/node-js-eol-versions-cve-dubbed-the-worst-cve-of-the-year) — Criticism of the original EOL CVE plan (summary from the issue)

### In brief

- [Bun v1.2.5](https://bun.sh/blog/bun-v1.2.5) — Bun release with much better Node-API compatibility (summary from the issue)
- [Lazarus strikes npm again](https://socket.dev/blog/lazarus-strikes-npm-again-with-a-new-wave-of-malicious-packages) — A North Korean group pushes a new wave of malicious npm packages (summary from the issue)
- [Heroku VS Code extension now GA](https://blog.heroku.com/heroku-extension-visual-studio-code-now-generally-available) — Heroku's official extension for managing apps from the editor (summary from the issue)

### Articles

- [Everything I Was Lied to About Node.js Came True with Elixir](https://d-gate.io/blog/everything-i-was-lied-to-about-node-came-true-with-elixir) — Dylan Moore's critique of Node after moving to Elixir (summary from the issue)
- [How to Troubleshoot Node.js Images in OpenShift](https://developers.redhat.com/articles/2025/03/05/how-troubleshoot-nodejs-images-openshift) — Red Hat's guide to debugging Node container images on OpenShift (summary from the issue)
- [Seven Best Practices of File Uploads with JavaScript](https://storagebowl.net/blogs/best-practices-of-file-upload) — Practical advice for handling file uploads (summary from the issue)

### Code and tools

- [PGlite](https://github.com/electric-sql/pglite) — Postgres compiled to WASM as a small TypeScript library for Node, Bun, Deno or browsers (summary from the issue)
- [Electron 35.0](https://www.electronjs.org/blog/electron-35-0) — Preload scripts for Service Workers, Chromium 134 and Node 22.14 (summary from the issue)
- [zx 8.4.0 release](https://github.com/google/zx/releases/tag/8.4.0) — Minor release of Google's scripting tool (summary from the issue)
- [zx getting started](https://google.github.io/zx/getting-started) — zx documentation (summary from the issue)
- [systeminformation](https://github.com/sebhildebrandt/systeminformation) — Queries hardware and OS details such as CPU, USB, Bluetooth and Wi-Fi (summary from the issue)
- [node-mysql2](https://github.com/sidorares/node-mysql2) — Fast MySQL driver; 3.13 adds Cloudflare Workers support (summary from the issue)
- [Nightwatch.js](https://github.com/nightwatchjs/nightwatch) — End-to-end testing framework; 3.12 (summary from the issue)
- [pg-promise](https://github.com/vitaly-t/pg-promise) — Postgres interface for Node; 11.11 (summary from the issue)
- [tiff](https://github.com/image-js/tiff) — Pure JavaScript TIFF decoder; 6.2 (summary from the issue)

### Elsewhere in JavaScript

- [Web Almanac 2024: JavaScript](https://almanac.httparchive.org/en/2024/javascript) — HTTP Archive's data-driven look at JavaScript use on the web (summary from the issue)
- [A TypeScript sales pitch](https://2ality.com/2025/03/typescript-sales-pitch.html) — Axel Rauschmayer makes the case for TypeScript (summary from the issue)
- [endoflife.date](https://endoflife.date/) — Tracks end-of-life dates for many open source projects (summary from the issue)
- [endoflife.date: Node.js](https://endoflife.date/nodejs) — EOL dates for each Node release line (summary from the issue)
- [Dive into WebGPU, part 1](https://okaydev.co/articles/dive-into-webgpu-part-1) — Start of a four-part series on WebGPU graphics effects (summary from the issue)

## Packages and tools

- [Node Modules Inspector](https://node-modules.dev/) — Browser-based dependency graph inspector. · area: build-tooling
- [Deno](https://deno.com/) — Runtime with built-in TypeScript. · area: runtime
- [Bun](https://bun.sh/) — Runtime; 1.2.5 improves Node-API compatibility. · area: runtime
- [Heroku VS Code extension](https://blog.heroku.com/heroku-extension-visual-studio-code-now-generally-available) — Manage Heroku apps from VS Code. · area: devops-infra
- [@electric-sql/pglite](https://github.com/electric-sql/pglite) — Postgres in WebAssembly. · area: databases-orms
- [Electron](https://www.electronjs.org/) — Desktop toolkit; 35.0. · area: frontend-ui
- [zx](https://github.com/google/zx) — Shell scripting; 8.4. · area: cli-terminal
- [systeminformation](https://github.com/sebhildebrandt/systeminformation) — System and hardware info. · area: utilities
- [mysql2](https://github.com/sidorares/node-mysql2) — MySQL driver; 3.13 supports Cloudflare Workers. · area: databases-orms
- [nightwatch](https://github.com/nightwatchjs/nightwatch) — E2E testing; 3.12. · area: testing
- [pg-promise](https://github.com/vitaly-t/pg-promise) — Postgres client; 11.11. · area: databases-orms
- [tiff](https://github.com/image-js/tiff) — TIFF decoder; 6.2. · area: utilities

## Worth learning next

- Audit a service's dependency tree with Node Modules Inspector and prune heavy transitive deps.
- PGlite as an in-process Postgres for fast integration tests.
- Track runtime and framework EOL dates (endoflife.date) in your upgrade planning.

## Source

- Issue on the web: https://nodeweekly.com/issues/569
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19585ed460dd4a19)
