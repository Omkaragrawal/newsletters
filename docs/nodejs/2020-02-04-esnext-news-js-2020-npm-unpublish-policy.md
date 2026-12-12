---
title: "ES.next News: JS in 2020; npm unpublish policy; guide to ES spec; WebAssembly SIMD; JS dates"
source: "ES.next News"
date: 2020-02-04
topic: nodejs
tags: [esnext-news, javascript, ecmascript, npm, webassembly, dates-and-time]
link: ""
gmail_thread: "170109679f1f6a0e"
---

## Summary

This issue looks at what ECMAScript and JavaScript bring in 2020 and at npm's revised unpublish policy. It also links V8's first part of a guide to reading the ECMAScript specification, V8's write-up of WebAssembly SIMD, and a talk on why Date is hard and how the Temporal proposal helps.

## Key takeaways

- npm changed its unpublish policy in January 2020, affecting when package authors can pull a published version.
- V8 started a series that teaches how to read the ECMAScript spec, a useful skill for checking how a language feature really behaves.
- WebAssembly SIMD lets Wasm code run one instruction on several values at once, speeding up parallel numeric work in V8.
- The Temporal proposal aims to replace the error-prone Date with types that model dates, times and time zones correctly.
- The New Stack's report rounds up the ECMAScript features arriving in 2020.

## Links

- [What’s new in ECMAScript and JavaScript for 2020](https://thenewstack.io/report-whats-new-in-ecmascript-and-javascript-for-2020/) — A New Stack report on the language features expected in 2020, with input from TC39's Brian Terlson. (summary from the issue)
- [Changes to npm unpublish policy – January 2020](https://blog.npmjs.org/post/190553543620/changes-to-npm-unpublish-policy-january-2020) — npm's blog post describing the updated rules for unpublishing packages. (summary from the issue)
- [Understanding the ECMAScript specification, part 1](https://v8.dev/blog/understanding-ecmascript-part-1) — The first part of V8's guide to reading the ECMAScript spec. (summary from the issue)
- [Fast, parallel applications with WebAssembly SIMD](https://v8.dev/features/simd) — V8's explainer on SIMD instructions in WebAssembly and how they speed up parallel workloads. (summary from the issue)
- [Programming in the 4th dimension – making time make sense](https://www.dotconferences.com/2019/12/maggie-johnson-pint-making-time-make-sense) — A 19-minute talk by Maggie Johnson-Pint on where Date fails, better ways to model time, and the Temporal proposal. (summary from the issue)

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — Package registry and CLI; changed its unpublish policy in January 2020. · area: build-tooling
- [V8](https://v8.dev/) — JavaScript and WebAssembly engine; documents WebAssembly SIMD support. · area: runtime

## Worth learning next

- Reading the ECMAScript spec's abstract operations to settle language questions.
- The Temporal API as the replacement for Date in time-zone-heavy backend code.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/170109679f1f6a0e)
