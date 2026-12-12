---
title: "ES.next News: Webpack v5; status of Immutable.js; JS tools in Rust etc.; full-screen npm CLI; faster ESM-based building; documentation"
source: "ES.next News"
date: 2020-10-13
topic: nodejs
tags: [esnext-news, javascript, webpack, build-tooling, es-modules, npm]
link: ""
gmail_thread: "1752219e2d6aec06"
---

## Summary

Webpack 5 is released, with faster builds, smaller bundles and better support for web-platform features. The issue also looks at what happened to Immutable.js, the trend of writing JavaScript tools in other languages, a full-screen terminal UI for npm, a Snowpack talk on ESM-based tooling and a podcast episode on documentation.

## Key takeaways

- Webpack 5 brings better build performance, smaller bundles and support for JSON modules, `import.meta` and top-level await.
- Immutable.js had slowed down; the article reviews its state and alternatives for immutable data.
- More JavaScript tooling is being written in languages such as Rust and Go for speed, a trend Axel Rauschmayer examines.
- npmx is a full-screen command-line interface for working with npm.
- Snowpack uses native ES modules in development to skip bundling and speed up builds.

## Links

- [Webpack 5 release](https://webpack.js.org/blog/2020-10-10-webpack-5-release/) — The official release post for webpack 5, covering build performance, bundle size and new web-platform features. (summary from the issue)
- [Immutable.js: current state and alternatives](https://dev.to/alekseiberezkin/what-happened-to-immutable-js-and-how-can-we-react-5c34) — Looks at what happened to Immutable.js and what developers can use instead. (summary from the issue)
- [Writing JavaScript tools in other languages – a new trend?](https://2ality.com/2020/10/js-plus-other-languages.html) — Axel Rauschmayer discusses JavaScript tools built in Rust, Go and other languages. (summary from the issue)
- [npmx: advanced full-screen command line user interface for npm](https://github.com/terminal-junkies/npmx) — The repo for a full-screen terminal UI that wraps npm tasks. (summary from the issue)
- [Snowpack: faster web tooling, powered by ESM (70-min. video)](https://www.youtube.com/watch?v=PJcfKX_PKaM) — A 70-minute talk by Snowpack's creator on building faster web tooling on native ES modules. (summary from the issue)
- [Real Talk JavaScript podcast: Laurie Barth on documentation (49-min. audio)](https://realtalkjavascript.simplecast.com/episodes/episode-104-just-what-the-doc-ter-ordered-with-laurie-barth-uESm7D94) — A 49-minute podcast episode about writing good documentation. (summary from the issue)

## Packages and tools

- [webpack](https://www.npmjs.com/package/webpack) — Module bundler; v5 brings faster builds, smaller bundles, JSON modules, import.meta and top-level await. · area: build-tooling
- [immutable](https://www.npmjs.com/package/immutable) — Immutable.js persistent data structures; its maintenance state is reviewed. · area: utilities
- [npmx](https://github.com/terminal-junkies/npmx) — Full-screen terminal UI for npm. · area: cli-terminal
- [snowpack](https://www.npmjs.com/package/snowpack) — ESM-based frontend build tool that avoids bundling during development. · area: build-tooling

## Worth learning next

- Review the webpack 4 to 5 migration guide before upgrading a frontend build.
- Compare bundle-free dev servers (Snowpack, later Vite) with traditional bundling.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1752219e2d6aec06)
