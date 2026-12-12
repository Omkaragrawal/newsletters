---
title: "ES.next News: JavaScript trademark; Babel 7.19.0; Rome Tools 0.9.0; npm supply chain security; package scripts"
source: "ES.next News"
date: 2022-09-13
topic: nodejs
tags: [esnext-news, javascript, babel, npm, supply-chain-security, package-scripts]
link: ""
gmail_thread: "18337069866f61bc"
---

## Summary

The issue opens with Ryan Dahl's open letter asking Oracle to give up the "JavaScript" trademark it inherited from Sun. It also covers Babel 7.19.0 with Stage 3 decorators, the Rome Tools 0.9.0 release, OpenSSF's guide to npm supply-chain best practices, and a 2ality post on writing package scripts that work on both Windows and Unix.

## Key takeaways

- Sun filed the "JavaScript" trademark on 1 December 1995, days before the language was announced; Oracle now owns it, and Ryan Dahl argues it has no commercial value and should be released.
- Babel 7.19.0 updates `@babel/plugin-proposal-decorators` to the Stage 3 version of the decorators proposal and changes defaults to reflect the stabilised decorators and Records/Tuples proposals.
- Babel 7.19.0 also supports RegExp duplicate named capturing groups, so the same group name can be used in alternative branches.
- Rome Tools 0.9.0 improves JSX/TypeScript/JavaScript formatting, can format from standard input on the CLI, adds lint rules and has a new core architecture and better VS Code support.
- OpenSSF's npm guide covers secure CI configuration, avoiding dependency confusion and limiting the damage of a hijacked dependency.
- To make `package.json` scripts cross-platform, use Node-based helpers such as `shx` instead of raw shell commands like `rm -rf`.

## Links

- [Dear Oracle, please release the JavaScript trademark](https://tinyclouds.org/trademark) — Ryan Dahl's open letter arguing the JavaScript trademark is worthless commercially but forces awkward names like ECMAScript, and asking Oracle to release it. (summary from the issue)
- [Netscape's 1995 JavaScript announcement (archived)](https://web.archive.org/web/20070916144913/https://wp.netscape.com/newsref/pr/newsrelease67.html) — Archived press release from 4 December 1995 announcing JavaScript, cited for the timeline. (summary from the issue)
- [JavaScript trademark record](https://trademarks.justia.com/750/26/javascript-75026640.html) — Trademark record showing Sun's filing for "JavaScript" on 1 December 1995. (summary from the issue)
- [Babel 7.19.0: Stage 3 decorators and more RegExp features](https://babeljs.io/blog/2022/09/05/7.19.0.html) — Release post covering the Stage 3 decorators plugin, new defaults for decorators and Records/Tuples, and duplicate named capture groups. (summary from the issue)
- [Rome Tools 0.9.0 changelog](https://github.com/rome/tools/blob/main/CHANGELOG.md#090) — Changelog entry for Rome 0.9.0 with formatting improvements, stdin formatting, new lint rules and a new core architecture. (summary from the issue)
- [npm best practices for the supply chain](https://openssf.org/blog/2022/09/01/npm-best-practices-for-the-supply-chain/) — OpenSSF guide to npm's security features, the risks of dependencies and best practices per project stage, from CI setup to dependency confusion. (summary from the issue)
- [Running cross-platform tasks via npm package scripts](https://2ality.com/2022/08/npm-package-scripts.html) — Axel Rauschmayer explains how package scripts work with `npm run` and how to write them so they run on Windows, macOS and Linux. (summary from the issue)

## Packages and tools

- [Deno](https://deno.land/) — JavaScript/TypeScript runtime created by Ryan Dahl, the author of the trademark letter. · area: runtime
- [@babel/core](https://www.npmjs.com/package/@babel/core) — JavaScript compiler; 7.19.0 adds Stage 3 decorators support and duplicate named capture groups. · area: build-tooling
- [@babel/plugin-proposal-decorators](https://www.npmjs.com/package/@babel/plugin-proposal-decorators) — Babel plugin for decorators; new version follows the Stage 3 proposal. · area: build-tooling
- [Rome](https://github.com/rome/tools) — All-in-one formatter and linter toolchain; 0.9.0 improves formatting, adds lint rules and a new architecture. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Package manager whose supply-chain features the OpenSSF guide covers. · area: build-tooling
- [shx](https://www.npmjs.com/package/shx) — Portable Unix shell commands for npm scripts, used for cross-platform cleanup. · area: cli-terminal
- [typescript](https://www.npmjs.com/package/typescript) — TypeScript compiler (`tsc`), used in the package-scripts examples. · area: build-tooling

## Worth learning next

- Work through the OpenSSF npm checklist for a service's CI pipeline (lockfiles, `npm ci`, scoped packages).
- Learn how Stage 3 decorators differ from TypeScript's legacy experimental decorators.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18337069866f61bc)
