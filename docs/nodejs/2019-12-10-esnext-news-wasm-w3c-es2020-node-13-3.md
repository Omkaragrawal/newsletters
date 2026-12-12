---
title: "ES.next News: Wasm becomes W3C Recommendation; new ES2020 features; Node.js 13.3.0; Node.js in 2020; off the main…"
source: "ES.next News"
date: 2019-12-10
topic: nodejs
tags: [esnext-news, webassembly, tc39, nodejs-releases, javascript]
link: ""
gmail_thread: "16ef032882c700b8"
---

## Summary

WebAssembly became an official W3C Recommendation, and three more proposals, including optional chaining and nullish coalescing, reached stage 4 for ES2020. The issue also covers Node.js 13.3.0 with initial WASI support, a look at Node.js in 2020, running JavaScript off the main thread, JavaScript proxies and an interview with Allen Wirfs-Brock.

## Key takeaways

- WebAssembly is now a W3C Recommendation, the fourth language to run natively in browsers after HTML, CSS and JavaScript.
- Optional chaining, the nullish coalescing operator and standardised for-in enumeration order reached stage 4 at the December TC39 meeting and go into ECMAScript 2020.
- Node.js 13.3.0 adds initial, experimental support for WASI, the WebAssembly System Interface, so Wasm modules can talk to the host system.
- Moving heavy work off the main thread (web workers in browsers, worker threads in Node) keeps the UI or event loop responsive.
- Proxies let you intercept property access, assignment and other operations on objects, which enables validation, logging and default values.

## Links

- [WebAssembly becomes a W3C Recommendation](https://www.w3.org/2019/12/pressrelease-wasm-rec.html.en) — W3C press release announcing WebAssembly Core as an official web standard. (summary from the issue)
- [TC39 finished proposals](https://github.com/tc39/proposals/blob/master/finished-proposals.md) — The TC39 list of stage 4 proposals, now including optional chaining, nullish coalescing and for-in mechanics for ES2020. (summary from the issue)
- [Optional chaining](https://2ality.com/2019/07/optional-chaining.html) — Axel Rauschmayer's explainer of the `?.` operator for safely reading nested properties. (summary from the issue)
- [Nullish coalescing operator](https://2ality.com/2019/08/nullish-coalescing.html) — Explainer of the `??` operator, which falls back to a default only for `null` and `undefined`. (summary from the issue)
- [Node.js 13.3.0](https://nodejs.org/en/blog/release/v13.3.0/) — Release notes for Node.js 13.3.0, headlined by initial WASI support. (summary from the issue)
- [What's new for Node.js in 2020](https://developer.okta.com/blog/2019/12/04/whats-new-nodejs-2020) — An Okta developer blog post on the Node.js features and changes expected in 2020. (summary from the issue)
- [Executing JavaScript off the main thread](https://css-tricks.com/off-the-main-thread/) — CSS-Tricks article on moving work off the main thread to keep pages responsive. (summary from the issue)
- [Having fun with JavaScript proxies](https://blog.logrocket.com/having-fun-with-es6-proxies/) — LogRocket post with practical examples of ES6 Proxy objects. (summary from the issue)
- [The people behind JavaScript: an interview with Allen Wirfs-Brock](https://javascript.christmas/2019/6) — Interview with the TC39 member who edited the ECMAScript 5 and 6 specifications. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 13.3.0 adds initial experimental WASI support. · area: runtime
- [WASI](https://wasi.dev/) — WebAssembly System Interface, a standard API for Wasm modules to access the host system. · area: runtime

## Worth learning next

- Use worker_threads in Node.js for CPU-heavy work and measure the event-loop delay before and after.
- Try running a small Wasm module through Node's WASI support to see how host access is granted.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/16ef032882c700b8)
