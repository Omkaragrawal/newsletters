---
title: "ES.next News: Manipulation abstract syntax; made with WebAssembly; flow2typescript"
source: "ES.next News"
date: 2019-12-03
topic: nodejs
tags: [esnext-news, javascript, typescript, webassembly, codemods]
link: ""
gmail_thread: "16eccaf39384cee2"
---

## Summary

A very short issue with three items: a guide to manipulating abstract syntax trees of languages such as CSS, Markdown and JavaScript, a showcase site of projects built with WebAssembly, and flow2typescript, a tool for converting Flow code to TypeScript.

## Key takeaways

- Most source-transform tools (linters, formatters, codemods, compilers) work the same way: parse code into an AST, walk and change the tree, then print it back out.
- The same parse-transform-print pattern applies across languages, so one mental model covers Babel plugins, PostCSS plugins and remark plugins for Markdown.
- Made with WebAssembly collects real applications and libraries that use Wasm, a quick way to see where it is used in production.
- flow2typescript automates much of a Flow-to-TypeScript migration; expect to fix the remaining types by hand.

## Links

- [Manipulating AST with JavaScript](https://lihautan.com/manipulating-ast-with-javascript/) — Tan Li Hau explains how to parse, traverse and transform abstract syntax trees for formal languages like CSS, Markdown and JavaScript. (summary from the issue)
- [Made with WebAssembly](https://madewithwebassembly.com/) — A showcase site listing applications, libraries and other projects built with WebAssembly. (summary from the issue)
- [flow2typescript](https://github.com/benjie/flow2typescript) — Repository for a tool that converts Flow-typed source code to TypeScript. (summary from the issue)

## Packages and tools

- [flow2typescript](https://github.com/benjie/flow2typescript) — Converts Flow source code to TypeScript. · area: build-tooling

## Worth learning next

- Write a small Babel or jscodeshift codemod to automate a repetitive refactor in a Node.js codebase.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/16eccaf39384cee2)
