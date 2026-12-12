---
title: "Node Weekly #555: Node v23.2 released"
source: "Node Weekly"
date: 2024-11-12
topic: nodejs
tags: [node-weekly, nodejs-releases, typescript, package-managers, lts, import-attributes]
link: "https://nodeweekly.com/issues/555"
gmail_thread: "1932184b490dd1fa"
---

## Summary

Node v23.2.0 is a small release that adds five root certificates, moves TypeScript support into active development and adds a `module.stripTypeScriptTypes` API, with Erick Wendel's video explaining the feature. A team including npm's creator Isaac Schlueter launched the vlt package manager, NodeSource recaps Node 22 entering LTS, and HeroDevs offers "Never Ending Support" for Node versions back to 12. Brief items cover TypeScript 5.7 RC, Gemini via the OpenAI library, import attributes and stricter semver-major PR rules in Node; tools include music-metadata, Immutable.js 5, cron 3.2 and WebAssembly audio decoders.

## Key takeaways

- Node 23.2.0 adds `module.stripTypeScriptTypes()` and promotes TypeScript support from early to active development.
- vlt is a new package manager from a team including Isaac Schlueter, designed as a drop-in replacement for npm, alongside a registry (vsr).
- HeroDevs' Never Ending Support, announced with the OpenJS Foundation, provides security patches for Node versions back to 12.
- Semver-major PRs landing on Node's default branch within a month of a major release are now much less likely to ship in it.
- Google's Gemini models can be called through the `openai` npm package.
- Import attributes (ES2025, `with { type: 'json' }`) are already supported in Node.

## Links

- [Node v23.2.0 (Current) Released](https://nodejs.org/en/blog/release/v23.2.0) — A minor release adding five root certificates, moving TypeScript support to active development and adding `module.stripTypeScriptTypes`. (summary from the issue)
- [PR: TypeScript support status](https://github.com/nodejs/node/pull/55536) — The change marking TypeScript support as in active development. (summary from the issue)
- [PR: module.stripTypeScriptTypes](https://github.com/nodejs/node/pull/55282) — The pull request adding the type-stripping API. (summary from the issue)
- [Erick Wendel on Node's TypeScript support](https://www.youtube.com/watch?v=Py-sKPMRPGg) — An 18-minute video on Node's TypeScript features, with type-stripping lead Marco Ippolito. (summary from the issue)
- [Introducing the vlt Package Manager](https://blog.vlt.sh/blog/introducing-vlt-and-vsr) — The first release of vlt, a drop-in package manager from a team including npm's creator. (summary from the issue)
- [Node.js v22 Enters Long Term Support (LTS)](https://nodesource.com/blog/Node.js-v22-Long-Term-Support-LTS) — NodeSource on Node 22's move to LTS and its key features. (summary from the issue)

### In brief

- [Announcing TypeScript 5.7 RC](https://devblogs.microsoft.com/typescript/announcing-typescript-5-7-rc/) — The release candidate, with the final release due within a couple of weeks. (summary from the issue)
- [TypeScript 5.7 iteration plan](https://github.com/microsoft/TypeScript/issues/59905) — The schedule showing when 5.7 is expected. (summary from the issue)
- [Gemini is now accessible from the OpenAI Library](https://developers.googleblog.com/en/gemini-is-now-accessible-from-the-openai-library/) — Google lets developers call Gemini models using the OpenAI client libraries. (summary from the issue)
- [Never Ending Support for older Node.js versions](https://openjsf.org/blog/the-openjs-foundation-is-excited-to-share-that-nod) — The OpenJS Foundation and HeroDevs announce extended support back to Node 12. (summary from the issue)
- [JavaScript Import Attributes (ES2025) Explained](https://www.trevorlasn.com/blog/import-attributes-in-javascript) — Trevor Lasn on attaching metadata to imports, already supported in Node. (summary from the issue)
- [Import Attributes proposal](https://github.com/tc39/proposal-import-attributes) — The TC39 proposal. (summary from the issue)
- [Node ESM docs: import attributes](https://nodejs.org/api/esm.html#import-attributes) — Node's documentation for import attributes. (summary from the issue)
- [Node Implementing Stricter Policies for Pull Requests](https://socket.dev/blog/node-js-implements-stricter-policies-for-semver-major-pull-requests) — Semver-major PRs landing close to a major release are less likely to be included. (summary from the issue)

### Articles

- [Essential `tsconfig.json` Options You Should Use](https://tduyng.com/blog/tsconfig-options-you-should-use/) — A list of recommended TypeScript compiler options. (summary from the issue)
- [How Bun Supports V8 APIs Without Using V8 (Part 2)](https://bun.sh/blog/how-bun-supports-v8-apis-without-using-v8-part-2) — The second part of Bun's explanation of emulating V8's addon API. (summary from the issue)
- [How I Improved Video Streaming with FFmpeg and Node.js](https://mayallo.com/video-processing-using-ffmpeg-nodejs/) — Processing video with FFmpeg from Node to improve streaming. (summary from the issue)
- [Introducing Azure DevOps `npm auth`](https://johnnyreilly.com/introducing-azdo-npm-auth) — John Reilly's tool for authenticating npm against Azure DevOps feeds. (summary from the issue)

### Code and tools

- [music-metadata](https://github.com/borewit/music-metadata) — Stream and file-based metadata parser for MP3, FLAC, Ogg, WAV, AAC, AIFF and more. (summary from the issue)
- [Immutable.js 5.0](https://immutable-js.com/) — Persistent immutable lists, maps, sets, records and more. (summary from the issue)
- [Cron 3.2](https://github.com/kelektiv/node-cron) — Runs functions on standard cron schedules. (summary from the issue)
- [WebAssembly Audio Decoders](https://github.com/eshaz/wasm-audio-decoders) — WASM decoders for MPEG, FLAC, Opus and Vorbis in browsers and Node. (summary from the issue)
- [xlsx-parse-table](https://github.com/jeet-dhandha/xlsx-parse-table) — A minimal way to parse tables out of Excel worksheets. (summary from the issue)
- [SheetJS](https://sheetjs.com/) — The fuller spreadsheet library it is compared with. (summary from the issue)
- [graphql-subscriptions](https://github.com/apollographql/graphql-subscriptions) — Connects GraphQL to a pub/sub system such as Redis for subscriptions. (summary from the issue)

### Releases

- [MikroORM 6.4](https://mikro-orm.io/blog/mikro-orm-6-4-released) — Minor improvements to the TypeScript ORM. (summary from the issue)
- [Micromark 4.0.1](https://github.com/micromark/micromark) — Small CommonMark and GFM compliant Markdown parser. (summary from the issue)
- [Nightwatch.js 3.9](https://github.com/nightwatchjs/nightwatch) — Integrated end-to-end testing framework. (summary from the issue)
- [Ableton.js 3.5](https://github.com/leolabs/ableton-js) — Control the Ableton DAW from Node. (summary from the issue)
- [Prisma 5.22](https://github.com/prisma/prisma/releases/tag/5.22.0) — ORM release. (summary from the issue)
- [Chartbrew 3.9](https://github.com/chartbrew/chartbrew) — Live reporting dashboards. (summary from the issue)
- [DOCX 9.0.3](https://github.com/dolanmiu/docx) — Word document generation. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v23.2.0) — Runtime; 23.2.0 adds module.stripTypeScriptTypes and new root certificates. · area: runtime
- [vlt](https://www.vlt.sh/) — New package manager and registry from npm's creator. · area: build-tooling
- [typescript](https://devblogs.microsoft.com/typescript/announcing-typescript-5-7-rc/) — TypeScript 5.7 RC. · area: build-tooling
- [openai](https://developers.googleblog.com/en/gemini-is-now-accessible-from-the-openai-library/) — OpenAI client, now usable with Gemini. · area: ai-llm
- [HeroDevs NES for Node.js](https://openjsf.org/blog/the-openjs-foundation-is-excited-to-share-that-nod) — Extended security support for old Node versions. · area: security
- [music-metadata](https://github.com/borewit/music-metadata) — Audio metadata parser. · area: utilities
- [immutable](https://immutable-js.com/) — Immutable collections; 5.0 released. · area: utilities
- [cron](https://github.com/kelektiv/node-cron) — Cron job runner; 3.2 released. · area: utilities
- [wasm-audio-decoders](https://github.com/eshaz/wasm-audio-decoders) — WASM audio decoders. · area: utilities
- [xlsx-parse-table](https://github.com/jeet-dhandha/xlsx-parse-table) — Excel table parser. · area: utilities
- [graphql-subscriptions](https://github.com/apollographql/graphql-subscriptions) — GraphQL subscriptions over pub/sub. · area: messaging-queues
- [@mikro-orm/core](https://mikro-orm.io/blog/mikro-orm-6-4-released) — TypeScript ORM; 6.4 released. · area: databases-orms
- [micromark](https://github.com/micromark/micromark) — Markdown parser; 4.0.1 released. · area: utilities
- [nightwatch](https://github.com/nightwatchjs/nightwatch) — E2E testing; 3.9 released. · area: testing
- [ableton-js](https://github.com/leolabs/ableton-js) — Ableton control from Node; 3.5 released. · area: utilities
- [prisma](https://github.com/prisma/prisma/releases/tag/5.22.0) — ORM; 5.22 released. · area: databases-orms
- [chartbrew](https://github.com/chartbrew/chartbrew) — Dashboards; 3.9 released. · area: observability
- [docx](https://github.com/dolanmiu/docx) — Word generation; 9.0.3 released. · area: utilities

## Worth learning next

- Planning upgrades off unsupported Node versions versus paying for extended support.
- Using provider-agnostic LLM clients (OpenAI-compatible APIs) to switch between models.
- GraphQL subscriptions backed by Redis pub/sub in a Node API.

## Source

- Issue on the web: https://nodeweekly.com/issues/555
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1932184b490dd1fa)
