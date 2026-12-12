---
title: "Node Weekly #618: Node.js 25.9 brings --max-heap-size and better, iterable streams"
source: "Node Weekly"
date: 2026-04-02
topic: nodejs
tags: [node-weekly, nodejs-releases, streams, supply-chain-security, npm, ai-llm]
link: "https://nodeweekly.com/issues/618"
gmail_thread: "19d4e51fe2bb508a"
---

## Summary

Node.js 25.9 adds a `--max-heap-size` flag, brings James Snell's iterable streams API in as experimental `stream/iter`, and improves module mocking in the test runner. Much of the rest is about the Axios compromise and its wider blast radius, with practical advice on release-age cooldowns and secure npm publishing, plus the Claude Code source leak via shipped source maps. Code and tools include Transformers.js v4, node-re2, Defuddle, numpy-ts and a long list of Sindre Sorhus releases.

## Key takeaways

- Node 25.9 adds `--max-heap-size` to cap a process's heap and an experimental `stream/iter` iterable streams API.
- Supply-chain attacks like the Axios compromise reach far beyond direct users; a "minimum release age" cooldown in npm, pnpm, Bun or Yarn is a cheap defense.
- Shipping source maps in an npm package can expose your full source, as the Claude Code leak showed; check `files` and `.npmignore` before publishing.
- node-re2 gives linear-time regex matching that avoids ReDoS, as a near drop-in for `RegExp` on untrusted input.
- Trigger.dev reports about 5x throughput after moving a service from Node to Bun.
- A Brotli use-after-free could be used to escape Node's permission model, so the permission model is not a security boundary on its own.

## Links

### Top stories

- [Node.js 25.9.0 (Current) Released](https://nodejs.org/en/blog/release/v25.9.0) — Adds `--max-heap-size`, the experimental `stream/iter` API and better module mocking in the test runner. (summary from the issue)
- [Iterable streams (stream/iter) docs](https://nodejs.org/docs/latest/api/stream_iter.html#iterable-streams) — Documentation for the new experimental streams API. (summary from the issue)
- [The Hidden Blast Radius of the Axios Compromise](https://socket.dev/blog/hidden-blast-radius-of-the-axios-compromise) — Socket's Ahmad Nassri explains how supply-chain attacks spread and why their reach is wider than it looks. (summary from the issue)
- [Axios npm package compromised](https://socket.dev/blog/axios-npm-package-compromised) — Socket's original report on the Axios attack. (summary from the issue)
- [Axios compromised on npm: am I affected?](https://www.stepsecurity.io/blog/axios-compromised-on-npm-malicious-versions-drop-remote-access-trojan#am-i-affected) — StepSecurity's write-up of the malicious versions, with a section on checking whether you are affected. (summary from the issue)
- [The simplest supply chain defense](https://daniakash.com/posts/simplest-supply-chain-defense/) — Dani Akash's guide to setting minimum release age cooldowns in npm, pnpm, Bun and Yarn. (summary from the issue)

### In brief

- [Publishing to npm securely in 2026](https://gist.github.com/kettanaito/debde3cabfae4f68d37cf0f8f3a6a666) — Artem Zakharchenko's step-by-step guide to secure npm publishing. (summary from the issue)
- [The Claude Code source leak](https://alex000kim.com/posts/2026-03-31-claude-code-source-leak/) — How Claude Code's source leaked through source maps accidentally included in its npm package. (summary from the issue)
- [Bun issue #28001](https://github.com/oven-sh/bun/issues/28001) — A Bun issue discussed as a possible factor in the source map leak. (summary from the issue)
- [Standardizing source maps](https://bloomberg.github.io/js-blog/post/standardizing-source-maps/) — Bloomberg's post on the effort to standardize source maps. (summary from the issue)
- [EmDash](https://blog.cloudflare.com/emdash-wordpress/) — Cloudflare's "spiritual successor to WordPress", which runs on Cloudflare or any Node server. (summary from the issue)

### Articles and videos

- [A Gentle Intro to npm Workspaces](https://wasp.sh/blog/2026/03/25/gentle-intro-npm-workspaces) — Carlos Precioso explains multi-package repos with npm workspaces, linking local packages by name, and how hoisting and dedupe work. (summary from the issue)
- [Most Developers Misunderstand Node.js in Production](https://www.youtube.com/watch?v=rqmTDVdnMT8) — A six-minute interview with core contributor Ulises Gascón from NodeSource's Beyond.js. (summary from the issue)
- [Getting Started Building Agents with the Vercel AI SDK in Node](https://thecodebarbarian.com/getting-started-with-the-vercel-ai-sdk-agents-in-nodejs.html) — Valeri Karpov introduces agent building with the Vercel AI SDK. (summary from the issue)
- [Escaping Node.js's Permission Model via Brotli](https://blig.one/2026/03/29/nodejs-brotli-uaf.html) — A write-up of a Brotli use-after-free that bypasses Node's permission model. (summary from the issue)
- [Why We Replaced Node.js with Bun for 5x Throughput](https://trigger.dev/blog/firebun) — Trigger.dev explains its switch to Bun and the throughput it gained. (summary from the issue)

### Code and tools

- [Transformers.js v4](https://github.com/huggingface/transformers.js/releases/tag/4.0.0) — Hugging Face's library for running LLM, vision and audio models from Node or the browser, now on WebGPU. (summary from the issue)
- [Transformers.js v4 demos](https://huggingface.co/collections/webml-community/transformersjs-v4-demos) — Browser demos, which download large models, so server-side Node may suit better. (summary from the issue)
- [node-re2](https://github.com/uhop/node-re2) — Bindings for Google's RE2 with linear-time matching that avoids ReDoS, close to a drop-in for `RegExp`. (summary from the issue)
- [Defuddle](https://github.com/kepano/defuddle) — Steph Ango's library that strips page clutter and keeps the main content. (summary from the issue)
- [Defuddle demo](https://defuddle.md/) — Online demo of Defuddle. (summary from the issue)
- [dotenv 17.4](https://github.com/motdotla/dotenv) — Loads `.env` files into `process.env`; Node has this built in, but dotenv still offers finer control. (summary from the issue)
- [numpy-ts 1.2](https://github.com/dupontcyborg/numpy-ts/releases/tag/v1.2.0) — NumPy for TypeScript/JavaScript, now around half of native speed with Float16 support. (summary from the issue)
- [Path-to-RegExp 8.4](https://github.com/pillarjs/path-to-regexp) — Turns parameterised path strings into regular expressions. (summary from the issue)
- [globby 16.2](https://github.com/sindresorhus/globby) — Promise-based glob matching, now honouring a global gitignore file. (summary from the issue)
- [ts-blank-space 0.8](https://github.com/bloomberg/ts-blank-space) — Pure JavaScript type stripper built on the TypeScript 6 parser. (summary from the issue)
- [Aedes 1.0.2](https://github.com/moscajs/aedes) — MQTT broker for Node that runs on any stream server. (summary from the issue)
- [Ky 2.0 prerelease](https://github.com/sindresorhus/ky/releases/tag/v2.0.0-0) — Prerelease of the Fetch-based HTTP client. (summary from the issue)
- [Got 15.0](https://github.com/sindresorhus/got/releases/tag/v15.0.0) — Major release of the HTTP request library. (summary from the issue)
- [ESLint Markdown plugin 8.0](https://github.com/eslint/markdown) — Lints Markdown files with ESLint. (summary from the issue)
- [file-type 22.0](https://github.com/sindresorhus/file-type/releases/tag/v22.0.0) — Detects the type of binary files from their contents. (summary from the issue)

### Elsewhere in the ecosystem

- [WWWBasic](https://github.com/google/wwwbasic) — Google's BASIC for `script` tags or Node apps; 1.0.2 adds ESM. (summary from the issue)
- [QuickBEAM](https://github.com/elixir-volt/quickbeam) — A JavaScript runtime on Erlang's BEAM VM with core Node API compatibility. (summary from the issue)
- [Deno v2.7.11](https://github.com/denoland/deno/releases/tag/v2.7.11) — Many Node compatibility fixes across crypto, child_process, workers and Windows TTY. (summary from the issue)
- [wasm-git](https://github.com/petersalomonsen/wasm-git) — Git compiled to WebAssembly, usable directly from Node. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v25.9.0) — Runtime; 25.9 adds `--max-heap-size`, `stream/iter` and better test-runner mocking. · area: runtime
- [axios](https://socket.dev/blog/axios-npm-package-compromised) — HTTP client whose npm package was compromised. · area: http-networking
- [EmDash](https://blog.cloudflare.com/emdash-wordpress/) — Cloudflare's WordPress-like CMS that runs on Node. · area: web-frameworks
- [Vercel AI SDK](https://www.npmjs.com/package/ai) — TypeScript toolkit for LLM apps and agents. · area: ai-llm
- [Bun](https://trigger.dev/blog/firebun) — JavaScript runtime that gave Trigger.dev about 5x throughput. · area: runtime
- [@huggingface/transformers](https://github.com/huggingface/transformers.js/releases/tag/4.0.0) — Transformers.js; v4 runs models on WebGPU from Node or browser. · area: ai-llm
- [re2](https://github.com/uhop/node-re2) — RE2 regex bindings that avoid ReDoS. · area: security
- [defuddle](https://github.com/kepano/defuddle) — Main-content extraction from HTML. · area: utilities
- [dotenv](https://github.com/motdotla/dotenv) — `.env` loader; 17.4 released. · area: utilities
- [numpy-ts](https://github.com/dupontcyborg/numpy-ts/releases/tag/v1.2.0) — NumPy port for TS/JS; 1.2 adds Float16. · area: utilities
- [path-to-regexp](https://github.com/pillarjs/path-to-regexp) — Path pattern to regex; 8.4 released. · area: web-frameworks
- [globby](https://github.com/sindresorhus/globby) — Glob matching; 16.2 adds global gitignore support. · area: utilities
- [ts-blank-space](https://github.com/bloomberg/ts-blank-space) — Type stripper on the TypeScript 6 parser; 0.8 released. · area: build-tooling
- [aedes](https://github.com/moscajs/aedes) — MQTT broker; 1.0.2 released. · area: messaging-queues
- [ky](https://github.com/sindresorhus/ky/releases/tag/v2.0.0-0) — Fetch HTTP client; 2.0 prerelease. · area: http-networking
- [got](https://github.com/sindresorhus/got/releases/tag/v15.0.0) — HTTP request library; 15.0 released. · area: http-networking
- [@eslint/markdown](https://github.com/eslint/markdown) — ESLint Markdown plugin; 8.0 released. · area: build-tooling
- [file-type](https://github.com/sindresorhus/file-type/releases/tag/v22.0.0) — Binary file type detection; 22.0 released. · area: utilities
- [WWWBasic](https://github.com/google/wwwbasic) — BASIC interpreter for browsers and Node; 1.0.2 adds ESM. · area: utilities
- [QuickBEAM](https://github.com/elixir-volt/quickbeam) — JavaScript runtime on the BEAM VM. · area: runtime
- [Deno](https://github.com/denoland/deno/releases/tag/v2.7.11) — Runtime; 2.7.11 improves Node compatibility. · area: runtime
- [wasm-git](https://github.com/petersalomonsen/wasm-git) — Git in WebAssembly. · area: devops-infra

## Worth learning next

- Iterable streams (`stream/iter`) versus classic Node streams for data-processing pipelines.
- Release-age cooldowns and secure publishing for your own npm packages.
- Running small models with Transformers.js inside a Node service.

## Source

- Issue on the web: https://nodeweekly.com/issues/618
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d4e51fe2bb508a)
