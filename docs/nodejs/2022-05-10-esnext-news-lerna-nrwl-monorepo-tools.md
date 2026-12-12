---
title: "ES.next News: Nrwl will maintain Lerna; Node.js monorepo tools; 4 tools for monorepos; Node.js 18.1.0; ESLint 8.15.0; triple dot syntax"
source: "ES.next News"
date: 2022-05-10
topic: nodejs
tags: [esnext-news, monorepo, lerna, node-test-runner, eslint]
link: ""
gmail_thread: "180ae1c1712fb127"
---

## Summary

A monorepo-focused issue: Nrwl, the company behind Nx, is taking over stewardship of the unmaintained Lerna, and two articles compare monorepo tools for Node.js. Node.js 18.1.0 adds a `--test` flag to run many test files, ESLint 8.15.0 extends `no-underscore-dangle` to class fields, and 2ality explains rest versus spread syntax.

## Key takeaways

- Lerna had not been actively maintained, which a commit on 2022-04-20 made official; Nrwl (maker of Nx) is now taking it over.
- One comparison rates Nx, Turborepo, Lerna and npm/yarn/pnpm workspaces on four layers: folders, task pipelines, dependency hoisting and package linking.
- Another surveys four options: Yarn/npm/pnpm workspaces, Rush, Turborepo and Nx.
- Node.js 18.1.0 adds `node --test`, which runs several test modules or whole directories (e.g. `node --test test/`) instead of one file at a time.
- ESLint 8.15.0 adds `enforceInClassFields` to `no-underscore-dangle`, flagging public and private class fields that start or end with underscores.
- The same `...` syntax is rest when receiving data and spread when sending it, and neither is an operator.

## Links

- [Passing Lerna's torch to Nrwl](https://github.com/lerna/lerna/issues/3121) — The GitHub issue announcing that Nrwl takes over stewardship of Lerna. (summary from the issue)
- [Lerna commit marking it unmaintained](https://github.com/lerna/lerna/commit/8b99493ac90484e05f7ebee533c0763534d60218) — The 2022-04-20 commit that made Lerna's unmaintained status official. (summary from the issue)
- [Nrwl](https://nrwl.io/) — The company behind Nx, now stewarding Lerna. (summary from the issue)
- [Nx](https://nx.dev/) — Nrwl's monorepo build system. (summary from the issue)
- [Lerna has gone: which monorepo is right for a Node.js backend?](https://medium.com/autodesk-tlv/lerna-has-gone-which-monorepo-is-right-for-a-node-js-backend-fc075cad51b0) — Compares Nx, Turborepo, Lerna and package-manager workspaces across four layers of monorepo needs for backend code. (summary from the issue)
- [Lerna is officially dead, long live monorepos](https://betterprogramming.pub/lerna-is-officially-dead-long-live-monorepos-9853c80a7b0e) — Reviews four ways to manage a JavaScript monorepo: workspaces, Rush, Turborepo and Nx. (summary from the issue)
- [Node.js 18.1.0](https://nodejs.org/en/blog/release/v18.1.0/) — Release notes for Node 18.1.0 with the initial `--test` CLI flag for the built-in test runner. (summary from the issue)
- [Running tests from the command line (Node.js docs)](https://nodejs.org/api/test.html#running-tests-from-the-command-line) — Node docs on how `node --test` finds and runs test files. (summary from the issue)
- [ESLint v8.15.0 released](https://eslint.org/blog/2022/05/eslint-v8.15.0-released) — ESLint release post with the new `enforceInClassFields` option for `no-underscore-dangle`. (summary from the issue)
- [The triple dot syntax (...) in JavaScript: rest vs. spread](https://2ality.com/2022/05/rest-vs-spread.html) — A 2ality post explaining the two mechanisms behind `...` and why they are not operators. (summary from the issue)

## Packages and tools

- [lerna](https://www.npmjs.com/package/lerna) — Monorepo management tool, now maintained by Nrwl. · area: build-tooling
- [Nx](https://nx.dev/) — Monorepo build system with task pipelines and caching. · area: build-tooling
- [turbo](https://www.npmjs.com/package/turbo) — Turborepo, a high-performance build system for JS monorepos. · area: build-tooling
- [@microsoft/rush](https://www.npmjs.com/package/@microsoft/rush) — Rush, Microsoft's scalable monorepo manager. · area: build-tooling
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager with workspace support. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; 18.1.0 adds `node --test` for running multiple test files. · area: runtime
- [eslint](https://www.npmjs.com/package/eslint) — Linter; 8.15.0 adds enforceInClassFields to no-underscore-dangle. · area: build-tooling

## Worth learning next

- Compare Nx and Turborepo caching for a Node.js backend monorepo.
- Set up `node --test` in CI for a small package and see what Jest features you actually miss.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/180ae1c1712fb127)
