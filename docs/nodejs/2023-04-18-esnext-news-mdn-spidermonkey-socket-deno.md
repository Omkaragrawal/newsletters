---
title: "ES.next News: MDN page titles; SpiderMonkey; Socket `npm` wrapper; Deno third party module registry"
source: "ES.next News"
date: 2023-04-18
topic: nodejs
tags: [esnext-news, javascript, deno, npm-security, documentation]
link: ""
gmail_thread: "1879481521674e9d"
---

## Summary

A light issue: MDN renamed its Web API page titles to a clearer format, the SpiderMonkey team shared its Firefox 112-113 progress, Socket reported early feedback on its npm wrapper, and a guide explains how Deno's third-party module registry works.

## Key takeaways

- MDN titles now read like "Document: querySelector() method", and static methods are labelled, for example "Response: error() static method".
- SpiderMonkey is improving profiler support for JIT code, framework performance (such as React) and its module implementation, including modules in workers, import maps and moving Firefox internals to standard ES modules.
- Socket shared the ups and downs of its npm wrapper so far and the technical fixes it plans.
- deno.land/x is Deno's third-party registry for ESM modules, roughly Deno's equivalent of npm; each module page shows docs, versions and source.

## Links

- [The great renaming of MDN's Web APIs documentation](https://openwebdocs.org/content/posts/web-api-page-titles/) — Open Web Docs explains MDN's new page-title format for Web API reference pages. (summary from the issue)
- [SpiderMonkey Newsletter (Firefox 112–113)](https://spidermonkey.dev/blog/2023/04/14/newsletter-firefox-112-113.html) — SpiderMonkey's progress report on JIT profiling, framework performance and module support. (summary from the issue)
- [Socket npm wrapper feedback update](https://socket.dev/blog/socket-npm-wrapper-feedback-update) — Socket reviews early feedback on its npm wrapper and how it plans to address the problems. (summary from the issue)
- [What every developer should know about the Deno third party module registry](https://deno-blog.com/What_every_developer_should_know_about_the_Deno_third_party_module_registry.2023-04-09) — Craig Doremus explains how deno.land/x works for library authors and users. (summary from the issue)
- [Deno Third Party Modules](https://deno.land/x) — The registry listing page whose data comes from the third-party registry. (summary from the issue)

## Packages and tools

- [SpiderMonkey](https://spidermonkey.dev/) — Firefox's JavaScript engine; working on JIT profiling, module and import-map support. · area: runtime
- [Socket npm wrapper](https://socket.dev/) — npm wrapper that screens installs for supply-chain risks. · area: security
- [deno.land/x](https://deno.land/x) — Deno's third-party ESM module registry. · area: build-tooling

## Worth learning next

- How package registries (npm, deno.land/x, JSR) handle versioning and immutability.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1879481521674e9d)
