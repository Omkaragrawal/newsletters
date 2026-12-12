---
title: "ES.next News: Yarn 2; Node.js 13.7.0; AVA 3; class-based enum pattern; future of Babel’s preset-env"
source: "ES.next News"
date: 2020-01-28
topic: nodejs
tags: [esnext-news, javascript, package-managers, nodejs-releases, es-modules, testing]
link: ""
gmail_thread: "16fec89decc0ad6b"
---

## Summary

Yarn 2 launched with zero-installs, dependency patching and better workspaces, and Node.js 13.7.0 added a source maps API, new ESM loader hooks and unflagged conditional exports. The issue also covers AVA 3 dropping Babel from its core, a class-based enum pattern for JavaScript, and a Babel podcast episode on the future of preset-env.

## Key takeaways

- Yarn 2 brings zero-installs (commit the dependency cache so a clone runs without installing), built-in patching of dependencies, improved workspaces and more readable output.
- Node.js 13.7.0 exposes an API for source maps, adds new ESM loader hooks and turns on conditional exports in package.json without a flag.
- AVA 3 removes Babel from its core and takes first steps toward native ES module support, so projects that relied on built-in transpiling need their own setup.
- A class with static instances can stand in for enums in plain JavaScript, giving each value its own object and methods.
- The Babel podcast discussed with Jason Miller how preset-env could target modern JavaScript output instead of a browser list.

## Links

- [Introducing Yarn 2](https://dev.to/arcanis/introducing-yarn-2-4eh1) — The Yarn 2 announcement covering zero-installs, dependency patching, improved workspaces and clearer output. (summary from the issue)
- [Node.js 13.7.0](https://nodejs.org/en/blog/release/v13.7.0/) — Release notes for Node 13.7.0 with a source maps API, new ESM loader hooks and unflagged conditional ESM exports. (summary from the issue)
- [AVA 3.0.0 release](https://github.com/avajs/ava/releases/tag/v3.0.0) — AVA's v3 release notes: Babel is removed from the core and work toward ESM support begins. (summary from the issue)
- [A class-based enum pattern for JavaScript](https://2ality.com/2020/01/enum-pattern.html) — Axel Rauschmayer shows how to model enums in JavaScript with a class and its static instances. (summary from the issue)
- [Babel Podcast: Jason Miller on modern JavaScript and the future of preset-env](https://podcast.babeljs.io/preset-env/) — A 66-minute episode on shipping modern JavaScript and where Babel's preset-env is heading. (summary from the issue)

## Packages and tools

- [yarn](https://dev.to/arcanis/introducing-yarn-2-4eh1) — Package manager; Yarn 2 adds zero-installs, dependency patching and better workspaces. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; 13.7.0 adds a source maps API, ESM loader hooks and unflagged conditional exports. · area: runtime
- [ava](https://github.com/avajs/ava) — Test runner; v3 removes Babel from core and begins ESM support. · area: testing
- [@babel/preset-env](https://www.npmjs.com/package/@babel/preset-env) — Babel preset that compiles based on target environments; its future is discussed on the podcast. · area: build-tooling

## Worth learning next

- Package.json conditional exports and how to ship a dual CommonJS/ESM package.
- Yarn Plug'n'Play and how zero-installs work in CI.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/16fec89decc0ad6b)
