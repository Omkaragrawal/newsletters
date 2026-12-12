---
title: "ES.next News: Underscore.js 1.11.0; decorators; shell via JS"
source: "ES.next News"
date: 2020-09-08
topic: nodejs
tags: [esnext-news, javascript, es-modules, tc39-proposals, shell-scripting]
link: ""
gmail_thread: "1746ddb580c9daa0"
---

## Summary

Underscore.js 1.11.0 moves its source to ES modules, making the library modular and tree-shakeable. The issue also links the new, simplified version of the TC39 decorators proposal and Basho, a tool for mixing shell commands with JavaScript.

## Key takeaways

- Underscore.js 1.11.0 is now written as ES modules, so bundlers can tree-shake unused functions and you can import single functions.
- The decorators proposal was rewritten into a simpler version, separate from the earlier design that TypeScript and Babel implemented.
- Basho lets you write shell pipelines that mix shell commands with JavaScript expressions.

## Links

- [Underscore.js 1.11.0: more modular and tree-shakeable (after moving to ES modules)](https://underscorejs.org/#1.11.0) — Changelog entry for Underscore 1.11.0, which reorganises the library into ES modules. (summary from the issue)
- [ECMAScript proposal: decorators (new version)](https://github.com/tc39/proposal-decorators/blob/simplified/README.md) — The README of the simplified decorators proposal in the TC39 repo. (summary from the issue)
- [Basho: mixing shell commands and JavaScript](https://bashojs.org/) — Homepage of a command-line tool that combines shell commands with JavaScript in pipelines. (summary from the issue)

## Packages and tools

- [underscore](https://www.npmjs.com/package/underscore) — Functional utility library; 1.11.0 moves to ES modules and becomes tree-shakeable. · area: utilities
- [Basho](https://bashojs.org/) — CLI for writing shell pipelines with JavaScript expressions. · area: cli-terminal

## Worth learning next

- Check which of your utility dependencies are tree-shakeable and import single functions where possible.
- Track how the decorators proposal differs from TypeScript's `experimentalDecorators`.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1746ddb580c9daa0)
