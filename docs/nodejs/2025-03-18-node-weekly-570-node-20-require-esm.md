---
title: "Node Weekly #570: Node 20 gains require(esm) support by default"
source: "Node Weekly"
date: 2025-03-18
topic: nodejs
tags: [node-weekly, require-esm, nodejs-releases, typescript, opentelemetry, security]
link: "https://nodeweekly.com/issues/570"
gmail_thread: "195aa19bb76e2969"
---

## Summary

Node v20.19.0 LTS turns on `require(esm)` by default, so every supported Node line from 20 up can now `require()` ES modules. Node 23.10 adds an experimental JSON config file, Node's Discord becomes an official community space, and TypeScript announces a Go port of its compiler for roughly 10x faster builds. The issue also flags a critical SAML bypass in xml-crypto and introduces Protect.js for encryption in use.

## Key takeaways

- Node 20.19.0 enables `require(esm)` without a flag, so ESM-only packages now work from CommonJS on Node 20, 22 and 23.
- Node 23.10 adds `--experimental-config-file` for putting options (such as test runner settings) in a JSON file.
- TypeScript is being ported to Go, with the team targeting about 10x faster compiles.
- A critical authentication bypass in xml-crypto affects SAML libraries built on it; update immediately.
- Protect.js from CipherStash offers AES-256 "encryption in use" that works with any Node framework or ORM.
- Piscina 4.9 is a solid choice for pooling and limiting worker threads.

## Links

### Featured

- [Node.js Gets an Official Community Space on Discord](https://nodejs.org/en/blog/announcements/official-discord-launch-announcement) — Node's ~15k-member Discord server becomes officially recognized (summary from the issue)
- [Node v23.10.0 (Current) Released](https://nodejs.org/en/blog/release/v23.10.0) — Adds `--experimental-config-file` for JSON-based configuration (summary from the issue)
- [Node v20.19.0 (LTS) Released with require(esm)](https://nodejs.org/en/blog/release/v20.19.0) — Enables `require(esm)` by default on Node 20 (summary from the issue)
- [require(esm) in Node.js](https://joyeecheung.github.io/blog/2024/03/18/require-esm-in-node-js/) — Joyee Cheung's post on the technical work behind require(esm) (summary from the issue)

### In brief

- [A 10x Faster TypeScript](https://devblogs.microsoft.com/typescript/typescript-native-port/) — TypeScript is porting its compiler to Go for roughly 10x faster builds (summary from the issue)
- [SAMLStorm: xml-crypto authentication bypass](https://workos.com/blog/samlstorm) — A critical flaw in xml-crypto and SAML libraries that use it; update now (summary from the issue)
- [How to Get Deep Traces in Your Node Backend with OTel and Deno](https://deno.com/blog/otel-tracing-in-node-and-deno) — Andy Jiang adds OpenTelemetry to a Node app and shows how Deno simplifies it (summary from the issue)

### Articles

- [Web Scraping with Cheerio in 2025](https://blog.apify.com/web-scraping-with-cheerio/) — Apify's guide to parsing HTML and XML with Cheerio (summary from the issue)
- [RAG with Node, Podman AI Lab and React](https://developers.redhat.com/articles/2025/03/10/retrieval-augmented-generation-nodejs-podman-ai-lab-react) — Michael Dawson builds a retrieval-augmented generation app (summary from the issue)
- [Learn Zod So You Can Trust Your Data and Your Types](https://didoesdigital.com/blog/zod-overview/) — Diana MacDonald introduces Zod for validation with matching types (summary from the issue)
- [Building Robust Data Synchronization Code in Node.js](https://blog.appsignal.com/2025/03/12/building-robust-data-synchronization-code-in-nodejs.html) — Ashley Davis's tips for reliable data sync code (summary from the issue)
- [How GitHub Engineers Learn New Codebases](https://github.blog/developer-skills/application-development/how-github-engineers-learn-new-codebases/) — Approaches GitHub engineers use to ramp up on unfamiliar code (summary from the issue)

### Code and tools

- [Introducing Protect.js](https://cipherstash.com/blog/introducing-protectjs) — CipherStash's AES-256 encryption-in-use library for Node apps (summary from the issue)
- [Protect.js GitHub repo](https://github.com/cipherstash/protectjs) — Source for Protect.js (summary from the issue)
- [Piscina](https://github.com/piscinajs/piscina) — Fast worker thread pool; 4.9 (summary from the issue)
- [Node worker_threads docs](https://nodejs.org/api/worker_threads.html) — The Node API Piscina pools (summary from the issue)
- [refractor](https://github.com/wooorm/refractor) — Prism-based highlighting that returns syntax trees instead of HTML; 5.0 (summary from the issue)
- [lowlight](https://github.com/wooorm/lowlight) — The same idea backed by highlight.js (summary from the issue)
- [OTPAuth](https://github.com/hectorm/otpauth) — HOTP and TOTP generation and validation across runtimes (summary from the issue)
- [svg2pdf.js](https://github.com/yWorks/svg2pdf.js) — Pure JS SVG-to-PDF converter; 2.5 (summary from the issue)
- [MTKruto](https://github.com/MTKruto/MTKruto) — Cross-runtime library for building Telegram clients; 0.60 (summary from the issue)
- [strong-soap](https://github.com/loopbackio/strong-soap) — SOAP client with mock server features; 4.1.10 (summary from the issue)
- [Highlights from Git 2.49](https://github.blog/open-source/git/highlights-from-git-2-49/) — Git release roundup (summary from the issue)

### Elsewhere in JavaScript

- [Oxlint now in beta](https://socket.dev/blog/oxlint-now-in-beta-with-500-built-in-rules-2X-faster-javascript-linting) — Rust-based linter with 500+ rules lints the VS Code repo in under a second (summary from the issue)
- [A 14-character JavaScript puzzle](https://www.hillelwayne.com/post/javascript-puzzle/) — Hillel Wayne's parsing puzzle with some JavaScript history (summary from the issue)
- [Building APIs with Next.js](https://nextjs.org/blog/building-apis-with-nextjs) — Lee Robinson on route handlers and the App Router for APIs (summary from the issue)
- [Astro 5.5](https://astro.build/blog/astro-550/) — New release of the Astro framework (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 20.19 enables require(esm), 23.10 adds JSON config files. · area: runtime
- [TypeScript](https://www.npmjs.com/package/typescript) — Compiler being ported to Go for ~10x speed. · area: build-tooling
- [xml-crypto](https://www.npmjs.com/package/xml-crypto) — XML signature library with a critical auth bypass fix. · area: security
- [OpenTelemetry](https://opentelemetry.io/) — Tracing standard used for deep Node traces. · area: observability
- [Deno](https://deno.com/) — Runtime with built-in OTel support. · area: runtime
- [cheerio](https://cheerio.js.org/) — HTML/XML parsing and querying. · area: utilities
- [zod](https://www.npmjs.com/package/zod) — Schema validation with inferred types. · area: data-validation
- [@cipherstash/protect](https://github.com/cipherstash/protectjs) — Encryption-in-use library. · area: security
- [piscina](https://github.com/piscinajs/piscina) — Worker thread pool; 4.9. · area: runtime
- [refractor](https://github.com/wooorm/refractor) — Prism syntax trees; 5.0. · area: utilities
- [lowlight](https://github.com/wooorm/lowlight) — highlight.js syntax trees. · area: utilities
- [prismjs](https://prismjs.com/) — Syntax highlighter behind refractor. · area: frontend-ui
- [highlight.js](https://highlightjs.org/) — Syntax highlighter behind lowlight. · area: frontend-ui
- [otpauth](https://github.com/hectorm/otpauth) — HOTP/TOTP library. · area: security
- [svg2pdf.js](https://github.com/yWorks/svg2pdf.js) — SVG to PDF; 2.5. · area: utilities
- [MTKruto](https://github.com/MTKruto/MTKruto) — Telegram client library; 0.60. · area: utilities
- [strong-soap](https://github.com/loopbackio/strong-soap) — SOAP client; 4.1.10. · area: http-networking
- [Git](https://github.blog/open-source/git/highlights-from-git-2-49/) — Version control; 2.49. · area: devops-infra
- [oxlint](https://www.npmjs.com/package/oxlint) — Rust-based linter now in beta. · area: build-tooling
- [Astro](https://astro.build/) — Content site framework; 5.5. · area: frontend-ui

## Worth learning next

- Test your CommonJS services against ESM-only dependencies now that require(esm) is on by default.
- SAML and XML signature pitfalls (signature wrapping, canonicalization) when using xml-crypto.
- Worker thread pooling for CPU-bound work with Piscina.

## Source

- Issue on the web: https://nodeweekly.com/issues/570
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/195aa19bb76e2969)
