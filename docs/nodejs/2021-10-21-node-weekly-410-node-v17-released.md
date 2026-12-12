---
title: "Node Weekly #410: Node v17 released"
source: "Node Weekly"
date: 2021-10-21
topic: nodejs
tags: [node-weekly, nodejs-releases, openssl, abortcontroller, oauth]
link: "https://nodeweekly.com/issues/410"
gmail_thread: "17ca41501de5ae99"
---

## Summary

Node 17 lands with OpenSSL 3.0, V8 9.5, promise-friendly readline improvements and npm 8.1, while Node 16 moves to Active LTS. The issue also explains cancelling HTTP requests with AbortController, OAuth2 in Node and Dockerizing an existing app, and lists tools such as the Tensei headless CMS, Blitz.js and AutoCannon.

## Key takeaways

- Node 17.0.0 brings OpenSSL 3.0 with FIPS support, V8 9.5, readline over Readable streams and npm 8.1.0; 17.0.1 fixes building native add-ons.
- Node 16 is now Active LTS, the version to target for production.
- Use AbortController and the Abort API to cancel in-flight HTTP requests and add timeouts.
- OAuth2 is the flow behind most "log in with" buttons and API authorization, worth understanding end to end.
- AutoCannon is a fast HTTP/1.1 load-testing tool with pipelining and HTTPS support.
- Gatsby 4.0 shipped its final release.

## Links

### Top stories

- [Node v17 (Current) Released](https://nodejs.org/en/blog/release/v17.0.0/) — OpenSSL 3.0 with FIPS support, V8 9.5, readline over Readable streams and npm 8.1.0; Node 16 becomes Active LTS. (summary from the issue)
- [Node v17.0.1](https://nodejs.org/en/blog/release/v17.0.1/) — Follow-up fixing a bug when building native add-ons. (summary from the issue)
- [What's New in Gatsby 4](https://www.gatsbyjs.com/blog/whats-new-in-gatsby-4/) — Gatsby 4.0 has been released in final form. (summary from the issue)

### Articles

- [How to 'Cancel' an HTTP Request](https://simonplend.com/how-to-cancel-an-http-request-in-node-js/) — Simon Plenderleith uses the Abort API to cancel in-flight HTTP requests in Node. (summary from the issue)
- [Talk: Improving your applications with AbortController](https://simonplend.com/talk-improving-your-applications-with-abortcontroller/) — The author's talk on using AbortController. (summary from the issue)
- [Understanding and Implementing OAuth2 in Node](https://www.honeybadger.io/blog/oauth-nodejs-javascript/) — How OAuth2 works behind login buttons and API authentication. (summary from the issue)
- [How to Build and Sell Your Own Node-Based Web API](https://www.youtube.com/watch?v=GK4Pl-GmPHk) — Ania Kubów builds a Node API and sells access through RapidAPI. (summary from the issue)
- [Finding a Lost Song with Node and Async Iterators](https://www.youtube.com/watch?v=uTzBHPpMEhA) — Luciano Mammino uses the Last.fm API and async iterators to find a forgotten song. (summary from the issue)
- [How to Dockerize an Existing Node App](https://blog.appsignal.com/2021/10/19/how-to-dockerize-an-existing-nodejs-application.html) — A basic walkthrough of containerising a Node app. (summary from the issue)
- [Don't Mix Refactorings with Behavior Changes](https://www.codewithjason.com/dont-mix-refactorings-behavior-changes/) — Jason Swett's case for keeping refactors and behaviour changes in separate commits. (summary from the issue)

### Code and tools

- [Tensei](https://tenseijs.com/) — Node headless CMS with GraphQL and REST APIs, storing data via MikroORM in MySQL, MongoDB, Postgres or SQLite. (summary from the issue)
- [Blitz.js](https://blitzjs.com/) — Rails-like full-stack React framework on Next.js that removes the need for a separate API layer. (summary from the issue)
- [Gramma](https://caderek.github.io/gramma/) — Command-line grammar checker with a JS API, powered by LanguageTool. (summary from the issue)
- [JavaScript Obfuscator](https://github.com/javascript-obfuscator/javascript-obfuscator) — Rewrites code into an equivalent but harder-to-read form. (summary from the issue)
- [obfuscator.io](https://obfuscator.io/) — Web interface for JavaScript Obfuscator. (summary from the issue)
- [vdx](https://github.com/yuanqing/vdx) — FFmpeg-powered CLI for cropping, trimming and converting video, with concurrent operations. (summary from the issue)
- [AutoCannon 7.5](https://github.com/mcollina/autocannon) — Fast HTTP/1.1 benchmarking tool inspired by wrk, with pipelining and HTTPS. (summary from the issue)

### ICYMI

- [Retry, Timeout and Cancel with fetch()](https://www.chrisarmstrong.dev/posts/retry-timeout-and-cancel-with-fetch) — Adding retries, timeouts and cancellation to fetch without another HTTP library. (summary from the issue)
- [Creating Configuration Files with node-config](https://blog.logrocket.com/creating-configuration-files-node-js-using-node-config/) — Managing configuration across environments with node-config. (summary from the issue)
- [Take Advantage of Promise-Based APIs in Node.js](https://simonplend.com/take-advantage-of-promise-based-apis-in-node-js/) — Using Node's promise-based core APIs. (summary from the issue)
- [How to Process Images in Node.js with Sharp](https://www.digitalocean.com/community/tutorials/how-to-process-images-in-node-js-with-sharp) — A tutorial on image processing with Sharp. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 17.0.0 adds OpenSSL 3.0 and V8 9.5, Node 16 goes Active LTS. · area: runtime
- [gatsby](https://www.npmjs.com/package/gatsby) — React static site framework; 4.0 final. · area: frontend-ui
- [tensei](https://tenseijs.com/) — Headless CMS with GraphQL and REST. · area: web-frameworks
- [@mikro-orm/core](https://www.npmjs.com/package/@mikro-orm/core) — MikroORM, the data layer under Tensei. · area: databases-orms
- [blitz](https://blitzjs.com/) — Full-stack React framework. · area: web-frameworks
- [gramma](https://caderek.github.io/gramma/) — Grammar checker CLI. · area: cli-terminal
- [javascript-obfuscator](https://github.com/javascript-obfuscator/javascript-obfuscator) — Code obfuscator. · area: build-tooling
- [vdx](https://github.com/yuanqing/vdx) — Video processing CLI on FFmpeg. · area: cli-terminal
- [autocannon](https://github.com/mcollina/autocannon) — HTTP benchmarking; 7.5. · area: testing
- [config](https://www.npmjs.com/package/config) — node-config for environment configuration. · area: utilities
- [sharp](https://www.npmjs.com/package/sharp) — Image processing. · area: utilities

## Worth learning next

- Wiring AbortSignal through request handlers, database calls and fetch.
- OpenSSL 3.0 changes that can break older crypto code on Node 17+.
- Load testing an API with AutoCannon and reading its latency percentiles.

## Source

- Issue on the web: https://nodeweekly.com/issues/410
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17ca41501de5ae99)
