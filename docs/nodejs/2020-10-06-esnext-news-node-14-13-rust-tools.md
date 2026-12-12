---
title: "ES.next News: Node v14.13.0; JS parser/compiler in Rust; limiting Promise parallelism; managing Node.js; JS linter in Rust; JS/TS runtime in Go"
source: "ES.next News"
date: 2020-10-06
topic: nodejs
tags: [esnext-news, nodejs-releases, es-modules, rust, concurrency, version-managers]
link: ""
gmail_thread: "174fe0d77a6dc491"
---

## Summary

Node.js 14.13.0 lets ES modules import named exports from CommonJS modules. The rest of the issue is about tooling: Boa and RSLint (a JS engine and a linter written in Rust), Elsa (a JS/TS runtime in Go on QuickJS), plus articles on an async map with limited parallelism and managing Node.js versions with Volta.

## Key takeaways

- Node.js 14.13.0 supports named imports from CommonJS modules in ESM (`import { x } from './file.cjs'`), detected by static analysis of the CJS code.
- Boa is an experimental JavaScript lexer, parser and compiler written in Rust.
- RSLint is a fast JavaScript linter written in Rust.
- Elsa is a JavaScript and TypeScript runtime written in Go and built on the QuickJS engine.
- Volta pins Node.js and package-manager versions per project so everyone on a team uses the same ones.
- An async map with a parallelism limit is a simple way to process large lists without overloading resources.

## Links

- [Node v14.13.0 supports named exports from CJS to ESM](https://nodejs.org/en/blog/release/v14.13.0/) — Release notes for Node.js 14.13.0, whose headline is importing named exports from CommonJS in ES modules. (summary from the issue)
- [Boa: experimental JS lexer, parser, and compiler written in Rust](https://github.com/boa-dev/boa) — The repo for an experimental JavaScript engine implemented in Rust. (summary from the issue)
- [Async map with limited parallelism in Node.js](https://codeburst.io/async-map-with-limited-parallelism-in-node-js-2b91bd47af70) — Shows how to map over items with an async function while capping how many run at once. (summary from the issue)
- [Managing Node.js with Volta](https://blog.coreyodonnell.tech/managing-nodejs-with-volta) — A walkthrough of using Volta to install and pin Node.js versions. (summary from the issue)
- [RSLint: fast linter written in Rust](https://github.com/RDambrosio016/RSLint) — The repo for a JavaScript linter implemented in Rust for speed. (summary from the issue)
- [Elsa: runtime for JS and TS written in Go, based on QuickJS engine](https://github.com/elsaland/elsa) — The repo for a small JavaScript and TypeScript runtime built in Go on QuickJS. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 14.13.0 allows named imports from CommonJS modules in ESM. · area: runtime
- [Boa](https://github.com/boa-dev/boa) — Experimental JavaScript lexer, parser and compiler in Rust. · area: runtime
- [Volta](https://blog.coreyodonnell.tech/managing-nodejs-with-volta) — Tool manager that pins Node.js and package-manager versions per project. · area: devops-infra
- [RSLint](https://github.com/RDambrosio016/RSLint) — Fast JavaScript linter written in Rust. · area: build-tooling
- [Elsa](https://github.com/elsaland/elsa) — JavaScript and TypeScript runtime written in Go on QuickJS. · area: runtime

## Worth learning next

- Learn how Node's cjs-module-lexer decides which CommonJS exports can be imported by name.
- Compare Volta, nvm and fnm for pinning Node.js versions in team projects.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/174fe0d77a6dc491)
