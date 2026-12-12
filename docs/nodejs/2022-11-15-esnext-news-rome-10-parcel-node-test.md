---
title: "ES.next News: Rome v10; Parcel v2.8.0; TAP formatter for node:test; pnpm v7.15.0; npm v9.0.0; Safari Technology Preview 157"
source: "ES.next News"
date: 2022-11-15
topic: nodejs
tags: [esnext-news, rome, parcel, node-test, pnpm, npm]
link: ""
gmail_thread: "1847ba511742e97a"
---

## Summary

Rome v10, the first stable release since the project's Rust rewrite, leads the issue with a fast linter and formatter for JavaScript and TypeScript. Other items are Parcel 2.8.0's new bundling algorithm, μtap (a small TAP formatter for Node's built-in test runner), pnpm 7.15.0, npm 9.0.0 and Safari Technology Preview 157 with class static blocks.

## Key takeaways

- Rome v10 ships a linter and formatter that need little configuration, give descriptive diagnostics and support JS and TS out of the box.
- Parcel 2.8.0's new bundler is 2.7x faster with 2.5x smaller output, rebuilds incrementally up to 10x faster, makes HMR 6x faster and cuts entry bundles by up to 50% via better tree shaking.
- μtap formats `node:test` TAP output in an AVA-like style for Node 18+, in under 100 lines with only chalk as a dependency.
- pnpm 7.15.0 adds `pnpm outdated --format=json` and lets you ignore audit findings by CVE in `pnpm.auditConfig.ignoreCves` in package.json.
- npm 9.0.0 standardises defaults and simplifies file permissions, which helps Docker users.
- Safari Technology Preview 157 supports class static initialisation blocks.

## Links

- [Announcing Rome v10](https://rome.tools/blog/2022/11/08/rome-10/) — Announcement of Rome's first stable release after the Rust rewrite, with its linter and formatter for JavaScript and TypeScript. (summary from the issue)
- [Parcel v2.8.0](https://parceljs.org/blog/v2-8-0/) — Release post on Parcel's new bundling algorithm, incremental bundling, faster HMR and better tree shaking. (summary from the issue)
- [μtap](https://github.com/dmaevsky/utap) — Repo for a tiny TAP formatter that pairs with Node 18's built-in `node:test` runner. (summary from the issue)
- [pnpm v7.15.0 release](https://github.com/pnpm/pnpm/releases/tag/v7.15.0) — Release notes adding JSON output for `outdated` and a setting to ignore vulnerabilities by CVE. (summary from the issue)
- [npm v9.0.0 released](https://github.blog/changelog/2022-10-24-npm-v9-0-0-released/) — GitHub changelog post on npm 9, which standardises defaults, removes legacy config and simplifies file permissions. (summary from the issue)
- [Release notes for Safari Technology Preview 157](https://webkit.org/blog/13575/release-notes-for-safari-technology-preview-157/) — WebKit release notes whose highlight for JavaScript is class static initialisation blocks. (summary from the issue)
- [ES2022: class static initialization blocks](https://2ality.com/2021/09/class-static-block.html) — 2ality explainer on `static {}` blocks in classes. (summary from the issue)

## Packages and tools

- [Rome](https://rome.tools/) — Unified frontend toolchain; v10 is the first stable Rust release with a linter and formatter. · area: build-tooling
- [parcel](https://www.npmjs.com/package/parcel) — Zero-config bundler; 2.8.0 brings a faster bundling algorithm, incremental bundling and faster HMR. · area: build-tooling
- [utap](https://github.com/dmaevsky/utap) — Micro TAP formatter for Node's built-in test runner. · area: testing
- [chalk](https://www.npmjs.com/package/chalk) — Terminal colour library, μtap's only dependency. · area: cli-terminal
- [ava](https://www.npmjs.com/package/ava) — Test runner whose output style μtap imitates. · area: testing
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 7.15.0 adds JSON output for outdated and CVE ignore lists. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Package manager; v9.0.0 standardises defaults and simplifies file permissions. · area: build-tooling
- [Safari Technology Preview](https://webkit.org/) — WebKit preview browser; 157 adds class static blocks. · area: frontend-ui

## Worth learning next

- Try `node:test` with a TAP formatter like μtap for small Node libraries instead of a full test framework.
- Use `pnpm.auditConfig.ignoreCves` to manage accepted risks in CI audits.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1847ba511742e97a)
