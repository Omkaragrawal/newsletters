---
title: "ES.next News: GitHub acquires npm; history of JS; canceling async tasks; sizes – module code vs. nomodule…"
source: "ES.next News"
date: 2020-03-17
topic: nodejs
tags: [esnext-news, npm, javascript-history, abortcontroller, intl, es2020]
link: ""
gmail_thread: "170e8eaade2259ef"
---

## Summary

The big news is that npm is joining GitHub. The issue also links "JavaScript: The First 20 Years", the history of the language by Allen Wirfs-Brock and Brendan Eich, plus articles on cancelling async work with AbortController, a calculator comparing module and nomodule bundle sizes, formatting dates with Intl.DateTimeFormat, and optional chaining with nullish coalescing.

## Key takeaways

- GitHub announced in March 2020 that it is acquiring npm; npm's Isaac Z. Schlueter added his own post on the next phase.
- "JavaScript: The First 20 Years" is the in-depth history of JavaScript, written by two people who shaped it.
- An `AbortController` and its `AbortSignal` give a standard way to cancel async tasks such as fetch calls in JavaScript.
- Worth It compares how much smaller a site's modern `type=module` code is than its legacy nomodule build.
- `Intl.DateTimeFormat` formats dates per locale without a date library.
- Optional chaining (`?.`) and nullish coalescing (`??`) arrive with ES2020 and simplify reading possibly missing values.

## Links

- [npm is joining GitHub](https://github.blog/2020-03-16-npm-is-joining-github/) — GitHub's announcement that it is acquiring npm. (summary from the issue)
- [The next phase](https://blog.npmjs.org/post/612764866888007680/next-phase-montage) — Isaac Z. Schlueter's post with more background on npm joining GitHub. (summary from the issue)
- [JavaScript: The First 20 Years](http://www.wirfs-brock.com/allen/posts/866) — The history of JavaScript written by Allen Wirfs-Brock and Brendan Eich. (summary from the issue)
- [Aborting a signal: How to cancel an asynchronous task in JavaScript](https://ckeditor.com/blog/Aborting-a-signal-how-to-cancel-an-asynchronous-task-in-JavaScript/) — A CKEditor blog post on cancelling async work with AbortController and AbortSignal. (summary from the issue)
- [Worth It: module vs. nomodule sizes](https://module-nomodule-calculator.glitch.me/) — A calculator that compares the size of a site's module and nomodule code. (summary from the issue)
- [Formatting dates in JavaScript with Intl.DateTimeFormat](https://www.valentinog.com/blog/datetime/) — A guide to locale-aware date formatting with the Intl API. (summary from the issue)
- [Optional chaining and nullish coalescing operators in JavaScript](https://www.ksharifbd.com/blog/optional-chaining-and-nullish-coalescing-operators-what-why-and-how/) — An explainer on what the two ES2020 operators do and when to use them. (summary from the issue)

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — Package registry and CLI, now joining GitHub. · area: build-tooling
- [Worth It](https://module-nomodule-calculator.glitch.me/) — Online calculator comparing module and nomodule bundle sizes. · area: build-tooling

## Worth learning next

- AbortController for timeouts and cancellation in Node.js HTTP clients.
- Replacing defensive `&&` chains with `?.` and `??` in backend code.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/170e8eaade2259ef)
