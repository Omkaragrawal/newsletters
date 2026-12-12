---
title: "Node Weekly #524: Node 21.7 and TypeScript 5.4"
source: "Node Weekly"
date: 2024-03-12
topic: nodejs
tags: [node-weekly, nodejs-releases, typescript, cli-tools, supply-chain-security, benchmarking]
link: "https://nodeweekly.com/issues/524"
gmail_thread: "18e331517dd0116c"
---

## Summary

Shiki 1.0 merges Shiki and its Shikiji fork into one TextMate-grammar syntax highlighter, Node 21.7.0 adds `util.styleText()`, more `.env` helpers and `crypto.hash()`, and TypeScript 5.4 ships with auto-import for subpath imports. Smaller items cover GitHub Actions moving to Node 20, runtime HTTP benchmarks, visual testing with Playwright, Node versus LLRT on Lambda, and how npm install scripts can be abused.

## Key takeaways

- Node 21.7.0 adds `util.styleText()` for coloured terminal output, new `.env` functions with multi-line values, and `crypto.hash()` for one-shot digests.
- TypeScript 5.4 auto-imports can now use subpath imports from `package.json#imports`.
- From 13 May 2024, GitHub Actions run on Node 20 instead of Node 16 by default.
- npm pre-install and post-install scripts remain a real attack vector; a worked example shows how a package can inject malicious code.
- Shiki 1.0 uses the same TextMate grammars as VS Code and now covers what Shikiji offered.
- node-oracledb 6.4 improves LOB and OSON support; MongoDB driver 6.5 and Slonik 37.3 also shipped.

## Links

- [Shiki 1.0](https://shiki.style/) — Syntax highlighter using VS Code's TextMate grammars, now merged with the Shikiji fork. (summary from the issue)
- [Shikiji](https://shikiji.netlify.app/) — The fork that merged back into Shiki. (summary from the issue)
- [Shiki merger PR](https://github.com/shikijs/shiki/pull/557) — Pull request that merged Shikiji into Shiki. (summary from the issue)
- [Shiki guide](https://shiki.style/guide/) — Shiki's documentation. (summary from the issue)

### Releases

- [Node v21.7.0 (Current) Released](https://nodejs.org/en/blog/release/v21.7.0) — Adds `util.styleText()`, new `.env` helpers with multi-line values and `crypto.hash()`. (summary from the issue)
- [crypto.hash() example](https://nodejs.org/en/blog/release/v21.7.0#crypto-implement-cryptohash) — The release-notes section showing the one-shot hashing API. (summary from the issue)
- [TypeScript 5.4 Released](https://devblogs.microsoft.com/typescript/announcing-typescript-5-4/) — Release post for TypeScript 5.4. (summary from the issue)
- [Auto-import support for subpath imports](https://devblogs.microsoft.com/typescript/announcing-typescript-5-4/#auto-import-support-for-subpath-imports) — The section on using `package.json#imports` in auto-imports. (summary from the issue)
- [TypeScript PR #55015](https://github.com/microsoft/TypeScript/pull/55015) — The pull request adding subpath import support to auto-imports. (summary from the issue)
- [Using subpath imports and path aliases](https://www.webpro.nl/articles/using-subpath-imports-and-path-aliases) — Lars Kappert explains subpath imports and path aliases, including without TypeScript 5.4. (summary from the issue)

### In brief

- [GitHub Actions: all actions will run on Node 20](https://github.blog/changelog/2024-03-07-github-actions-all-actions-will-run-on-node20-instead-of-node16-by-default/) — GitHub's changelog on switching the default Actions runtime from Node 16 to Node 20. (summary from the issue)
- [VPS showdown March 2024](https://joshtronic.com/2024/03/03/vps-showdown-march-2024-digitalocean-vs-linode-vs-vultr/) — Josh Sherman compares DigitalOcean, Linode and Vultr. (summary from the issue)
- [HTTP speed](https://kitsonkelly.com/posts/http-speed) — Kitson Kelly benchmarks Deno, Bun, Node 20 and 21, Deno Deploy and Cloudflare Workers serving a simple HTTP API. (summary from the issue)

### Articles

- [Ultimate Guide to Visual Testing with Playwright](https://www.browsercat.com/post/ultimate-guide-visual-testing-playwright) — Tutorial on capturing pages and comparing them visually with Playwright. (summary from the issue)
- [The Faster Lambda Runtime: Node or LLRT? We Benchmarked](https://learnaws.io/blog/node-vs-llrt) — Benchmark of Node against Amazon's LLRT on Lambda. (summary from the issue)
- [LLRT](https://github.com/awslabs/llrt) — Amazon's low-latency JavaScript runtime for serverless. (summary from the issue)
- [How npm install scripts can be weaponized](https://stacklok.com/blog/how-npm-install-scripts-can-be-weaponized-a-real-life-example-of-a-harmful-npm-package) — A real example of a harmful package abusing install scripts. (summary from the issue)
- [A Few Modern git Commands and Features You Should Be Using](https://martinheinz.dev/blog/109) — Martin Heinz on newer git commands worth adopting. (summary from the issue)

### Code and tools

- [Voici.js](https://voici.larswaechter.dev/) — Prints objects as terminal tables with dynamic column sizing, sorting and colours. (summary from the issue)
- [Voici.js sorting](https://voici.larswaechter.dev/examples/sorting) — Example of sorting table output. (summary from the issue)
- [Voici.js colours](https://voici.larswaechter.dev/examples/styling/colors) — Example of colour styling. (summary from the issue)
- [webtoon/PSD](https://webtoon.github.io/psd/) — Zero-dependency Photoshop PSD parser for browsers and Node, reading layer metadata and pixels. (summary from the issue)
- [webtoon/PSD on GitHub](https://github.com/webtoon/psd) — Source repository. (summary from the issue)
- [node-usb 2.12.0](https://github.com/node-usb/node-usb) — Low-level USB access from Node. (summary from the issue)
- [node-usb livestream](https://www.youtube.com/watch?v=is9wVOKeIjQ) — A livestream related to node-usb. (summary from the issue)
- [node-crc32-stream 6.0](https://github.com/archiverjs/node-crc32-stream) — Streaming CRC32 checksums with deflate support. (summary from the issue)
- [Unfurl 6.4](https://github.com/jacktuck/unfurl) — Scrapes oEmbed and Open Graph metadata from URLs. (summary from the issue)

### Releases list

- [node-oracledb 6.4](https://medium.com/@sharad-chandran/node-oracledb-6-4-offers-improved-lob-and-oson-support-9aab2ec2d899) — Oracle's Node driver with better LOB and OSON support. (summary from the issue)
- [sqs-consumer 9.0](https://github.com/bbc/sqs-consumer) — Build Amazon SQS consumers without boilerplate. (summary from the issue)
- [MongoDB Node.js Driver 6.5](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.5.0) — Official MongoDB driver release. (summary from the issue)
- [Slonik 37.3](https://github.com/gajus/slonik) — Type-safe Postgres client. (summary from the issue)
- [qs 6.12](https://github.com/ljharb/qs) — Query string parser with nesting. (summary from the issue)
- [Necord 6.7](https://necord.org/) — Discord bots with NestJS. (summary from the issue)
- [NodeBB 3.7](https://github.com/NodeBB/NodeBB) — Node-based forum software. (summary from the issue)

## Packages and tools

- [shiki](https://shiki.style/) — TextMate-grammar syntax highlighter; 1.0 merges in Shikiji. · area: utilities
- [Node.js](https://nodejs.org/en/blog/release/v21.7.0) — Runtime; 21.7.0 adds util.styleText, .env helpers and crypto.hash. · area: runtime
- [TypeScript](https://devblogs.microsoft.com/typescript/announcing-typescript-5-4/) — Typed JavaScript; 5.4 adds subpath import auto-imports. · area: build-tooling
- [GitHub Actions](https://github.blog/changelog/2024-03-07-github-actions-all-actions-will-run-on-node20-instead-of-node16-by-default/) — CI service; actions now default to Node 20. · area: devops-infra
- [playwright](https://www.npmjs.com/package/playwright) — Browser automation, used for visual testing. · area: testing
- [LLRT](https://github.com/awslabs/llrt) — Low-latency serverless JavaScript runtime from AWS. · area: runtime
- [voici.js](https://voici.larswaechter.dev/) — Terminal table printing. · area: cli-terminal
- [@webtoon/psd](https://github.com/webtoon/psd) — Zero-dependency PSD parser. · area: utilities
- [usb](https://github.com/node-usb/node-usb) — USB library for Node; 2.12.0 released. · area: utilities
- [crc32-stream](https://github.com/archiverjs/node-crc32-stream) — Streaming CRC32; 6.0 released. · area: utilities
- [unfurl.js](https://github.com/jacktuck/unfurl) — oEmbed and Open Graph scraper; 6.4 released. · area: http-networking
- [oracledb](https://medium.com/@sharad-chandran/node-oracledb-6-4-offers-improved-lob-and-oson-support-9aab2ec2d899) — Oracle database driver; 6.4 improves LOB and OSON. · area: databases-orms
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — Amazon SQS consumer library; 9.0 released. · area: messaging-queues
- [mongodb](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.5.0) — Official MongoDB driver; 6.5 released. · area: databases-orms
- [slonik](https://github.com/gajus/slonik) — Type-safe Postgres client; 37.3 released. · area: databases-orms
- [qs](https://github.com/ljharb/qs) — Query string parser; 6.12 released. · area: utilities
- [necord](https://necord.org/) — Discord bots on NestJS; 6.7 released. · area: web-frameworks
- [NodeBB](https://github.com/NodeBB/NodeBB) — Forum software; 3.7 released. · area: web-frameworks

## Worth learning next

- Subpath imports (`#internal/...`) as a replacement for TypeScript path aliases.
- Auditing and disabling npm install scripts in CI.
- Visual regression testing with Playwright screenshots.

## Source

- Issue on the web: https://nodeweekly.com/issues/524
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18e331517dd0116c)
