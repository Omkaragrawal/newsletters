---
title: "ES.next News: Community Group for non-browser JS platforms; universal JavaScript; JavaScript containers; Jest joins OpenJS Foundation; esbuild"
source: "ES.next News"
date: 2022-05-17
topic: nodejs
tags: [esnext-news, wintercg, web-standards, jest, esbuild]
link: ""
gmail_thread: "180d228c0893b203"
---

## Summary

Cloudflare, with Vercel, Shopify and core contributors to Node.js and Deno, launches WinterCG, a community group for web-interoperable JavaScript runtimes. Two essays argue that server-side JavaScript platforms are converging and that the JavaScript sandbox is becoming a container platform. Meta is moving Jest to the OpenJS Foundation, and a deep dive explains how esbuild works.

## Key takeaways

- WinterCG (Web-interoperable Runtimes Community Group) aims at consistent implementations of standard web APIs in non-browser runtimes such as Node.js, Deno and Cloudflare Workers.
- Node.js, Deno, Cloudflare Workers and others increasingly support the same features; `fetch()` now works in browsers and most server-side platforms.
- Ryan Dahl argues that the JavaScript sandbox is emerging as a container platform for servers, much as Docker containers are on Linux.
- Jest is being transferred to the OpenJS Foundation; development, releases and the core team stay the same, so users are not directly affected.
- esbuild is a bundler written in Go and built for speed; the deep dive explains its architecture.

## Links

- [Introducing the WinterCG](https://blog.cloudflare.com/introducing-the-wintercg/) — Cloudflare announces the community group for interoperable web APIs in non-browser JavaScript environments, formed with Vercel, Shopify and Node.js and Deno contributors. (summary from the issue)
- [The road to universal JavaScript](https://fettblog.eu/the-road-to-universal-javascript/) — Stefan Baumgartner shows how JavaScript runtimes are converging on the same web-standard features. (summary from the issue)
- [JavaScript containers](https://tinyclouds.org/javascript_containers) — Ryan Dahl's essay on the JavaScript sandbox as the next server container platform. (summary from the issue)
- [Meta Open Source is transferring Jest to the OpenJS Foundation](https://engineering.fb.com/2022/05/11/open-source/jest-openjs-foundation/) — Meta announces Jest's move to the OpenJS Foundation and confirms the core team keeps leading it. (summary from the issue)
- [How JavaScript works: a deep dive into esbuild](https://blog.sessionstack.com/how-javascript-works-a-deep-dive-into-esbuild-5d997f93a8b4) — An overview of how the Go-based esbuild bundler works and why it is fast. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime taking part in WinterCG's web-API interoperability work. · area: runtime
- [Deno](https://deno.com/) — JavaScript/TypeScript runtime taking part in WinterCG. · area: runtime
- [jest](https://www.npmjs.com/package/jest) — JavaScript testing framework, moving to the OpenJS Foundation. · area: testing
- [esbuild](https://www.npmjs.com/package/esbuild) — Bundler and transpiler written in Go, focused on speed. · area: build-tooling

## Worth learning next

- Write code against web-standard APIs (fetch, Web Streams, URL, crypto.subtle) so it runs on Node, Deno and edge runtimes.
- Follow WinterCG's minimum common API to see what edge platforms guarantee.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/180d228c0893b203)
