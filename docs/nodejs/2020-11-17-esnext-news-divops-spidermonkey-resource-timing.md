---
title: "ES.next News: DivOps; faster SpiderMonkey engine; Resource Timing API"
source: "ES.next News"
date: 2020-11-17
topic: nodejs
tags: [esnext-news, javascript, frontend-tooling, spidermonkey, web-performance]
link: ""
gmail_thread: "175d68f57b215aec"
---

## Summary

A JS Party episode discusses "DivOps", the work of building and running frontend tooling and its infrastructure. The issue also covers Warp, the change that makes JavaScript faster in Firefox 83's SpiderMonkey engine, and an introduction to the browser's Resource Timing API.

## Key takeaways

- "DivOps" names the job of automating frontend tooling and the infrastructure around it, much like DevOps for the backend.
- Firefox 83 ships Warp, an update to SpiderMonkey's JIT that improves JavaScript performance.
- The Resource Timing API gives detailed network timings for each resource a page loads, useful for finding slow assets.

## Links

- [Automate the pain away with DivOps (frontend tooling and its infrastructure) (73-min. audio)](https://changelog.com/jsparty/152) — A 73-minute JS Party podcast episode about frontend tooling work and automating its infrastructure. (summary from the issue)
- [Warp: improved JS performance in Firefox 83](https://hacks.mozilla.org/2020/11/warp-improved-js-performance-in-firefox-83/) — Mozilla Hacks explains Warp and the JavaScript speedups it brings to SpiderMonkey in Firefox 83. (summary from the issue)
- [Intro to the Resource Timing API](https://www.userbugreport.com/blog/2020/11/01/) — An introduction to the browser API that reports timing details for every loaded resource. (summary from the issue)

## Packages and tools

- [SpiderMonkey](https://hacks.mozilla.org/2020/11/warp-improved-js-performance-in-firefox-83/) — Firefox's JavaScript engine; Warp in Firefox 83 improves its JIT performance. · area: runtime

## Worth learning next

- Collect Resource Timing entries with `PerformanceObserver` to spot slow third-party assets.
- Learn how JIT tiers work across V8 and SpiderMonkey to understand warm-up costs.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/175d68f57b215aec)
