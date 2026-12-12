---
title: "ES.next News: ES2020 parser; maintaining large open source projects"
source: "ES.next News"
date: 2020-02-18
topic: nodejs
tags: [esnext-news, javascript, parsers, ast, open-source]
link: ""
gmail_thread: "170592677eda4114"
---

## Summary

A short issue with two items: Seafox, a fast ECMAScript 2020 parser written in TypeScript, and a discussion between maintainers about keeping large open-source projects going.

## Key takeaways

- Seafox parses ECMAScript 2020 code and outputs an ESTree-compatible abstract syntax tree, so it can slot into tools that already consume ESTree.
- Seafox is written in TypeScript with speed as its main goal.
- The open-source discussion brings together several well-known maintainers to talk about the workload of large projects.

## Links

- [Seafox: ECMAScript 2020 parser](https://github.com/KFlash/seafox) — Repo for a speed-focused ES2020 parser written in TypeScript that emits an ESTree-compatible AST. (summary from the issue)
- [Discussion: maintenance of large open-source projects](https://www.welcometothejungle.com/en/articles/btc-discussion-open-source-maintenance) — A conversation between open-source maintainers about what it takes to run large projects. (summary from the issue)

## Packages and tools

- [seafox](https://github.com/KFlash/seafox) — ECMAScript 2020 parser in TypeScript that outputs an ESTree-compatible AST. · area: build-tooling

## Worth learning next

- The ESTree AST format and how linters and codemods walk it.
- Writing a small codemod with a parser and an AST visitor.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/170592677eda4114)
