---
title: "ES.next News: ECMAScript 2021; esbuild 0.9.0; TC39 meeting; this; side-channel attacks; data programming"
source: "ES.next News"
date: 2021-03-16
topic: nodejs
tags: [esnext-news, javascript, ecmascript-2021, esbuild, tc39, browser-security]
link: ""
gmail_thread: "1783b641b805e49a"
---

## Summary

The issue opens with the final feature set of ECMAScript 2021 and esbuild 0.9.0, which adds package.json `exports` support and a simpler JavaScript API. It also links a recap of the 81st TC39 meeting, Jake Archibald on what `this` means, Chrome's work against side-channel attacks and an essay on JavaScript's role in data programming.

## Key takeaways

- ES2021's feature set is final: `String.prototype.replaceAll`, `Promise.any` with `AggregateError`, logical assignment operators (`&&=`, `||=`, `??=`), `WeakRef`/`FinalizationRegistry` and numeric separators (`1_000_000`).
- esbuild 0.9.0 respects the `exports` field in package.json and simplifies its JavaScript API; check builds when upgrading because it is a breaking release.
- The value of `this` depends on how a function is called (method call, plain call, arrow function, `new`, `bind`), not where it is defined.
- Browsers mitigate Spectre-style side-channel attacks with site isolation and opt-in headers such as COOP and COEP.
- Hemanth's TC39 recap lists the proposals that changed stage at the 81st meeting.

## Links

- [ECMAScript 2021: the final feature set](https://2ality.com/2020/09/ecmascript-2021.html) — Axel Rauschmayer lists the features that made it into ES2021. (summary from the issue)
- [esbuild 0.9.0: package.json exports, simplified JavaScript API, and more](https://github.com/evanw/esbuild/releases/tag/v0.9.0) — Release notes for esbuild 0.9.0. (summary from the issue)
- [Updates from the 81st meeting of TC39](https://dev.to/hemanth/updates-from-the-81st-meeting-of-tc39-2b3p) — Hemanth's summary of proposal progress at the 81st TC39 meeting. (summary from the issue)
- [JavaScript: What is the meaning of this?](https://web.dev/javascript-this/) — Jake Archibald's web.dev explainer on how `this` is determined. (summary from the issue)
- [Mitigating side-channel attacks in browsers](https://blog.chromium.org/2021/03/mitigating-side-channel-attacks.html) — Chromium blog post on defences against side-channel attacks such as Spectre. (summary from the issue)
- [JavaScript and the next decade of data programming](http://benschmidt.org/post/2020-01-15/2020-01-15-webgpu/) — Ben Schmidt's essay on JavaScript, WebGPU and the future of data work in the browser. (summary from the issue)

## Packages and tools

- [esbuild](https://github.com/evanw/esbuild) — Fast JavaScript bundler; 0.9.0 supports package.json `exports` and simplifies the JS API. · area: build-tooling

## Worth learning next

- Package `exports` and conditional exports, and how bundlers and Node interpret them.
- Cross-origin isolation headers (COOP/COEP) and what they unlock, such as SharedArrayBuffer.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1783b641b805e49a)
