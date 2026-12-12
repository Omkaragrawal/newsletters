---
title: "ES.next News: Babel 7.7.0; TypeScript 3.7; String.prototype.replaceAll(); ES2020 parser; licenses of npm sub-dependencies"
source: "ES.next News"
date: 2019-11-12
topic: nodejs
tags: [esnext-news, javascript, typescript, babel, npm]
link: ""
gmail_thread: "16e60251a263c052"
---

## Summary

This issue covers two big tooling releases, Babel 7.7.0 and TypeScript 3.7, plus npm's new package funding support. It also explains the proposed `String.prototype.replaceAll()`, points to Tenko, a spec-focused ES2020 parser, and a guide to checking licenses across Node.js sub-dependencies.

## Key takeaways

- Babel 7.7.0 can parse top-level await in modules (whether it runs depends on your bundler), supports TypeScript 3.7 syntax and adds error recovery.
- TypeScript 3.7 brings optional chaining (`?.`), nullish coalescing (`??`), assertion functions, checks for uncalled functions in conditions and flatter error messages.
- package.json now has a `funding` field holding a URL; `npm install` reports how many packages seek funding and `npm fund` lists the details.
- `.replace()` with a string pattern only replaces the first match; the proposed `.replaceAll()` replaces every occurrence without needing a global regex.
- Licenses of transitive dependencies matter for redistribution, so check the whole tree, not only direct dependencies.

## Links

- [Babel 7.7.0: error recovery and TypeScript 3.7](https://babeljs.io/blog/2019/11/05/7.7.0) — Babel release post covering parser error recovery, top-level await parsing and TypeScript 3.7 support. (summary from the issue)
- [Beyond post-install messages: npm adds support for package funding](https://blog.opencollective.com/beyond-post-install/) — Open Collective explains the new `funding` field in package.json and the `npm fund` command that replaces noisy post-install donation messages. (summary from the issue)
- [Announcing TypeScript 3.7](https://devblogs.microsoft.com/typescript/announcing-typescript-3-7/) — Microsoft's release post for TypeScript 3.7 with optional chaining, nullish coalescing, assertion functions and better error output. (summary from the issue)
- [Feature proposal: String.prototype.replaceAll](https://v8.dev/features/string-replaceall) — V8's explainer of the proposed string method that replaces all occurrences of a substring, contrasted with `.replace()`. (summary from the issue)
- [Tenko](https://github.com/pvdz/tenko) — Repository for an ES2020 parser written with a focus on matching the specification exactly. (summary from the issue)
- [Checking Node.js sub-dependencies licenses for usage and redistribution](https://medium.com/codewind/checking-node-js-sub-dependencies-licenses-for-usage-and-redistribution-58fe70a77847) — A Codewind post on auditing the licenses of a Node.js project's transitive dependencies before shipping or redistributing it. (summary from the issue)

## Packages and tools

- [babel](https://babeljs.io/) — JavaScript compiler; 7.7.0 adds error recovery, top-level await parsing and TypeScript 3.7 support. · area: build-tooling
- [typescript](https://www.npmjs.com/package/typescript) — Typed superset of JavaScript; 3.7 adds optional chaining, nullish coalescing and assertion functions. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Package manager; adds the `funding` field and the `npm fund` command. · area: build-tooling
- [tenko](https://github.com/pvdz/tenko) — ES2020 JavaScript parser focused on spec compliance. · area: build-tooling
- [V8](https://v8.dev/) — JavaScript engine; ships support for the proposed `String.prototype.replaceAll`. · area: runtime

## Worth learning next

- Adopt optional chaining and nullish coalescing in Node.js TypeScript services and check the compiled output for your target.
- Add a license check of the full dependency tree to the CI pipeline for backend projects.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/16e60251a263c052)
