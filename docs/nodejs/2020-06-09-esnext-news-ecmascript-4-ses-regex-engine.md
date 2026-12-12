---
title: "ES.next News: ECMAScript 4; securely executing ES modules; SpiderMonkey uses V8’s regex engine; listing months; interview with Shu-yu"
source: "ES.next News"
date: 2020-06-09
topic: nodejs
tags: [esnext-news, javascript-history, ses, javascript-engines, regex, intl]
link: ""
gmail_thread: "172993926dc0ce94"
---

## Summary

This issue looks back at ECMAScript 4, the abandoned version of the language, and at Agoric's SES runtime gaining support for securely running ES modules. It also covers SpiderMonkey adopting V8's regular expression engine through a compatibility layer, getting a localised list of month names, and a podcast interview with TC39 delegate Shu-yu Guo. The editors also note that they donated the previous year's ad income to an anti-racism organisation.

## Key takeaways

- ECMAScript 4 was a large planned revision that was dropped; the history explains why the language went from ES3 to ES5.
- SES (Secure ECMAScript) from Agoric now supports ES modules, letting untrusted module code run with restricted access to globals.
- Firefox's SpiderMonkey reuses V8's regex engine (Irregexp) via an intermediate layer, so both engines share regex behaviour and new features sooner.
- The Intl API can produce month names in any locale, so you don't need hard-coded month lists.
- TC39er.us interviews Shu-yu Guo about work on the JavaScript standard.

## Links

- [ECMAScript 4: the missing version](https://evertpot.com/ecmascript-4-the-missing-version/) — Evert Pot's history of ECMAScript 4 and why it was never released. (summary from the issue)
- [Securely executing ECMAScript modules via the SES runtime](https://medium.com/agoric/ses-support-for-ecmascript-modules-28fc1beb709c) — Agoric explains how its SES runtime now runs ES modules securely. (summary from the issue)
- [SpiderMonkey (Firefox) uses V8’s regular expression engine via intermediate layer](https://hacks.mozilla.org/2020/06/a-new-regexp-engine-in-spidermonkey/) — Mozilla Hacks on SpiderMonkey adopting V8's regular expression engine through an intermediate layer. (summary from the issue)
- [How to get month list for your locale](https://dev.to/pretaporter/how-to-get-month-list-in-your-language-4lfb) — A short guide to generating localised month names with JavaScript. (summary from the issue)
- [TC39er.us interview: Shu-yu](https://tc39er.us/episode-4-shu-yu/) — A 39-minute podcast episode with TC39 delegate Shu-yu Guo. (summary from the issue)

## Packages and tools

- [SES](https://medium.com/agoric/ses-support-for-ecmascript-modules-28fc1beb709c) — Agoric's Secure ECMAScript runtime for running untrusted code, now with ES module support. · area: security
- [SpiderMonkey](https://hacks.mozilla.org/2020/06/a-new-regexp-engine-in-spidermonkey/) — Firefox's JavaScript engine, now using V8's regex engine. · area: runtime

## Worth learning next

- Compartments and SES-style sandboxing for running third-party plugins in Node.js.
- How backtracking regex engines like Irregexp work.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/172993926dc0ce94)
