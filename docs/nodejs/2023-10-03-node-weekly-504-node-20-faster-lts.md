---
title: "Node Weekly #504: Node 20 gets faster, approaches LTS status"
source: "Node Weekly"
date: 2023-10-03
topic: nodejs
tags: [node-weekly, npm-provenance, npm-security, nodejs-releases, compression, orm]
link: "https://nodeweekly.com/issues/504"
gmail_thread: "18af66a6643c251b"
---

## Summary

Node v20.8.0 brings stream performance gains about three weeks before Node 20 becomes Active LTS, and Jamie Magee tests better compression for npm packages than gzip. The issue also reports npm provenance reaching general availability, the registry blocking manifest and tarball mismatches, typosquatting packages stealing SSH keys, a cross-runtime TCP socket API spec, Node production security practices and tools like Instant.dev, dotenv-flow, Tesseract.js 5 and glob.

## Key takeaways

- Node v20.8.0 improves stream performance; Node 20 becomes Active LTS in late October 2023.
- npm provenance is now generally available, letting packages prove where and how they were built.
- The npm registry now rejects publishes whose manifest name or version differs from the tarball's package.json, closing a manifest-confusion gap.
- Typosquatted npm and PyPI packages were caught stealing SSH keys, so check package names before installing.
- Cloudflare and Vercel engineers drafted a cross-runtime TCP socket API with a Node-compatible implementation.
- Tesseract.js 5.0 is about 50% smaller at runtime and uses about half the memory.

## Links

- [Honey, I Shrunk the npm Package!](https://jamiemagee.co.uk/blog/honey-i-shrunk-the-npm-package/) — Jamie Magee compares alternative compression methods against gzip for npm packages and updates efforts to change npm's defaults (summary from the issue)
- [Node v20.8.0 (Current)](https://nodejs.org/en/blog/release/v20.8.0) — Release with stream performance improvements ahead of Node 20 going LTS (summary from the issue)

### Asides

- [SSH keys stolen by stream of malicious PyPI and npm packages](https://www.bleepingcomputer.com/news/security/ssh-keys-stolen-by-stream-of-malicious-pypi-and-npm-packages/) — Report on typosquatting packages that exfiltrate developers' SSH keys (summary from the issue)
- [npm provenance general availability](https://github.blog/changelog/2023-09-26-npm-provenance-general-availability/) — GitHub announces provenance for npm packages is GA (summary from the issue)
- [Block npm publishes when names and versions don't match](https://github.blog/changelog/2023-09-27-block-npm-package-publishes-when-names-and-versions-dont-match-between-manifest-and-tarball-package-json/) — The registry now refuses packages whose manifest and tarball package.json disagree (summary from the issue)
- [Node.js mascot discussion](https://github.com/nodejs/admin/issues/828) — The mascot thread keeps collecting new ideas (summary from the issue)
- [Cloud SQL Node.js Connector is GA](https://cloud.google.com/blog/products/databases/cloud-sql-nodejs-connector-is-ga) — Google's Cloud SQL connector for Node is generally available (summary from the issue)

### Articles

- [Integrating Slonik with Express.js](https://contra.com/p/bgA66gkW-integrating-slonik-with-express-js) — Slonik's author shows how to wire the type-safe Postgres client into an Express app (summary from the issue)
- [Towards a Socket API That Works Across JS Runtimes](https://blog.cloudflare.com/socket-api-works-javascript-runtimes-wintercg-polyfill-connect/) — Cloudflare and Vercel engineers propose a cross-runtime TCP socket API with a Node implementation (summary from the issue)
- [Best Practices for Securing Node Apps in Production](https://semaphoreci.com/blog/securing-nodejs) — Fifteen basic practices for hardening Node apps in production (summary from the issue)
- [Working with a TypeScript Monorepo with npm Workspaces](https://www.yieldcode.blog/post/npm-workspaces/) — Managing several TypeScript packages in one repo with npm workspaces (summary from the issue)

### Code and tools

- [Instant.dev](https://instant.dev/) — New Rails/ActiveRecord-style Postgres ORM spun out of Autocode (summary from the issue)
- [dotenv-flow](https://github.com/kerimdzhanov/dotenv-flow) — Loads different .env files per environment such as production or test; 4.0 released (summary from the issue)
- [Tesseract.js](https://github.com/naptha/tesseract.js) — Pure JavaScript OCR for 100+ languages; 5.0 halves runtime size and memory use (summary from the issue)
- [Gluegun](https://github.com/infinitered/gluegun) — Toolkit for Node CLIs with templating, sub-commands, coloured output and argument parsing (summary from the issue)
- [node-osc](https://github.com/MylesBorins/node-osc) — Open Sound Control protocol library for media devices; 9.0 released (summary from the issue)
- [Vavite](https://github.com/cyco130/vavite) — Builds server-side apps using Vite's server code transpilation; 3.0 released (summary from the issue)
- [Glob](https://github.com/isaacs/node-glob) — Shell-style file pattern matching, described as the most correct JavaScript glob (summary from the issue)
- [Better-SQLite3](https://github.com/WiseLibs/better-sqlite3) — Fast, simple SQLite library; 8.7 bundles SQLite 3.43.1 (summary from the issue)
- [exiftool-vendored](https://github.com/photostructure/exiftool-vendored.js) — Cross-platform access to ExifTool for media metadata; 23.2 released (summary from the issue)
- [AlaSQL.js](https://github.com/AlaSQL/alasql) — Isomorphic JavaScript SQL database; 4.1.10 released (summary from the issue)
- [JSPyBridge](https://github.com/extremeheat/JSPyBridge) — Run Python from Node or Node from Python; 1.0.4 released (summary from the issue)
- [node-usb](https://github.com/node-usb/node-usb) — Talk to USB devices from Node; 2.11 released (summary from the issue)
- [Gitbeaker](https://github.com/jdalrymple/gitbeaker) — Typed GitLab SDK for browsers, Node, Deno and the CLI (summary from the issue)
- [pnpm 8.8.0 release](https://github.com/pnpm/pnpm/releases/tag/v8.8.0) — New pnpm minor release (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v20.8.0) — Runtime; 20.8.0 speeds up streams before Node 20 goes LTS. · area: runtime
- [npm](https://www.npmjs.com/package/npm) — Registry adds GA provenance and blocks manifest mismatches. · area: security
- [Cloud SQL Node.js Connector](https://cloud.google.com/blog/products/databases/cloud-sql-nodejs-connector-is-ga) — Google Cloud SQL connector, now GA. · area: databases-orms
- [slonik](https://www.npmjs.com/package/slonik) — Type-safe Postgres client used with Express. · area: databases-orms
- [express](https://www.npmjs.com/package/express) — Web framework integrated with Slonik. · area: web-frameworks
- [instant.dev](https://instant.dev/) — Postgres ORM in ActiveRecord style. · area: databases-orms
- [dotenv-flow](https://github.com/kerimdzhanov/dotenv-flow) — Multi-file .env loading; 4.0 released. · area: utilities
- [tesseract.js](https://github.com/naptha/tesseract.js) — Pure JS OCR; 5.0 halves size and memory. · area: ai-llm
- [gluegun](https://github.com/infinitered/gluegun) — CLI toolkit. · area: cli-terminal
- [node-osc](https://github.com/MylesBorins/node-osc) — Open Sound Control library; 9.0 released. · area: http-networking
- [vavite](https://github.com/cyco130/vavite) — Server-side development with Vite; 3.0 released. · area: build-tooling
- [glob](https://github.com/isaacs/node-glob) — Glob file matching. · area: utilities
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite library; 8.7 ships SQLite 3.43.1. · area: databases-orms
- [exiftool-vendored](https://github.com/photostructure/exiftool-vendored.js) — ExifTool wrapper; 23.2 released. · area: utilities
- [alasql](https://github.com/AlaSQL/alasql) — In-memory SQL database; 4.1.10 released. · area: databases-orms
- [JSPyBridge](https://github.com/extremeheat/JSPyBridge) — Node and Python interop; 1.0.4 released. · area: utilities
- [usb](https://github.com/node-usb/node-usb) — USB device access; 2.11 released. · area: utilities
- [@gitbeaker/rest](https://github.com/jdalrymple/gitbeaker) — Typed GitLab SDK. · area: http-networking
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 8.8 released. · area: build-tooling

## Worth learning next

- Publish a package with `npm publish --provenance` from GitHub Actions.
- Review the fifteen production security practices against one of your services.
- Learn how manifest confusion works and why the new registry check matters.

## Source

- Issue on the web: https://nodeweekly.com/issues/504
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18af66a6643c251b)
