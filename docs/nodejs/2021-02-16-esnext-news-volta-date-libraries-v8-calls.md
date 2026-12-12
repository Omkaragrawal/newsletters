---
title: "ES.next News: Volta tool manager; JS date libraries; faster calls in V8; todo app in Deno; interview with B. Eich"
source: "ES.next News"
date: 2021-02-16
topic: nodejs
tags: [esnext-news, javascript, tooling, dates, v8, deno]
link: ""
gmail_thread: "177ab320b5307aae"
---

## Summary

The issue covers Volta for pinning Node and package-manager versions per project, a 2021 round-up of JavaScript date libraries from Skypack, and V8's work on faster function calls. It also includes a beginner Deno todo app, "Tackling TypeScript" going free online, and Lex Fridman's long interview with Brendan Eich.

## Key takeaways

- Volta manages Node.js, npm and Yarn versions and pins them per project in package.json, so every developer and CI run uses the same toolchain.
- Skypack compared the main date libraries available in 2021 for parsing, formatting and time-zone work.
- V8 removed the arguments adaptor frame, which makes calls with more or fewer arguments than declared parameters much cheaper.
- Deno can run a small todo app with TypeScript and no package.json, which makes a good first project.
- "Tackling TypeScript" by Axel Rauschmayer can now be read online for free.

## Links

- [Taming environments with Volta, the hassle-free JavaScript tool manager](https://www.telerik.com/blogs/taming-environments-with-volta-hassle-free-javascript-tool-manager) — Telerik article introducing Volta for managing JavaScript tool versions per project. (summary from the issue)
- [The best JavaScript date libraries in 2021](https://www.skypack.dev/blog/2021/02/the-best-javascript-date-libraries/) — Skypack blog post comparing date-handling libraries. (summary from the issue)
- [Faster JavaScript calls in V8](https://v8.dev/blog/adaptor-frame) — V8 blog post on making function calls faster when argument and parameter counts differ. (summary from the issue)
- [Let's build a todo app with Deno](https://abrarhayat.medium.com/an-introduction-to-deno-js-with-a-simple-todo-app-9337417555fd) — An introduction to Deno through a simple todo app. (summary from the issue)
- [“Tackling TypeScript” is now free to read online](https://exploringjs.com/tackling-ts/) — Axel Rauschmayer's TypeScript book, now readable online at no cost. (summary from the issue)
- [Interview with Brendan Eich: JavaScript, Firefox, Mozilla, and Brave](https://www.youtube.com/watch?v=krB0enBeSiE) — Lex Fridman's video interview with JavaScript's creator about the language, Mozilla and Brave. (summary from the issue)

## Packages and tools

- [Volta](https://volta.sh/) — JavaScript tool manager that pins Node.js and package-manager versions per project. · area: devops-infra
- [Deno](https://deno.land/) — Secure JavaScript/TypeScript runtime, used here for a todo app tutorial. · area: runtime
- [V8](https://v8.dev/) — JavaScript engine; faster calls with mismatched argument counts. · area: runtime

## Worth learning next

- Pinning Node versions across a team: Volta vs. nvm vs. the `engines` field.
- The Temporal proposal as the future built-in replacement for date libraries.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/177ab320b5307aae)
