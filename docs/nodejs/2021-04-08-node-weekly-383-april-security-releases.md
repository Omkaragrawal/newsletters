---
title: "Node Weekly #383: Security releases all round"
source: "Node Weekly"
date: 2021-04-08
topic: nodejs
tags: [node-weekly, security-releases, openssl, code-injection, kafka]
link: "https://nodeweekly.com/issues/383"
gmail_thread: "178b225db79dfdb3"
---

## Summary

The April 2021 security releases land for Node 15, 14, 12 and 10, fixing two OpenSSL bugs and updating a prototype-pollution-prone y18n dependency in bundled npm. The issue also covers Snyk's five ways to prevent code injection, V8 9.1's class static initializer blocks, top-level `await` in Node ES modules, getting started with Kafka from Node, and tools for tracking the active window, global input and promise concurrency.

## Key takeaways

- Node 15.14.0, 14.16.1, 12.22.1 and 10.24.1 fix an OpenSSL CA certificate check bypass under `X509_V_FLAG_X509_STRICT` and a NULL pointer crash triggered by a malicious TLS renegotiation.
- Bundled npm in 14.x, 12.x and 10.x was updated to pull a fixed y18n, closing a prototype pollution issue.
- Snyk lists five practices against code injection in Node, including avoiding dynamic code execution such as `eval` on untrusted input.
- Top-level `await` works in Node ES modules from v14.8 without any flag.
- V8 9.1 adds `static { }` initializer blocks that run once when a class is defined.
- p-queue limits promise concurrency, handy for rate-limiting calls to third-party APIs.

## Links

- [April 2021 Security Releases Out Now](https://nodejs.org/en/blog/vulnerability/april-2021-security-releases/) — Node.js advisory for fixes to several high-severity issues across current and LTS lines (summary from the issue)
- [OpenSSL security advisory, 25 March 2021](https://www.openssl.org/news/secadv/20210325.txt) — OpenSSL's advisory covering the CA certificate check bypass with `X509_V_FLAG_X509_STRICT` (summary from the issue)
- [What is Prototype Pollution and Why Is It Such a Big Deal?](https://medium.com/node-modules/what-is-prototype-pollution-and-why-is-it-such-a-big-deal-2dd8d89a93c) — Background on the prototype pollution class of bug behind the y18n fix (summary from the issue)
- [Node v15.14.0](https://nodejs.org/en/blog/release/v15.14.0/) — Security release for the Current line (summary from the issue)
- [Node v14.16.1 (LTS)](https://nodejs.org/en/blog/release/v14.16.1/) — Security release for the v14 LTS line (summary from the issue)
- [Node v12.22.1 (LTS)](https://nodejs.org/en/blog/release/v12.22.1/) — Security release for the v12 LTS line (summary from the issue)
- [Node v10.24.1 (LTS)](https://nodejs.org/en/blog/release/v10.24.1/) — Security release for the v10 line (summary from the issue)
- [NodeCSV 5.50: A Full Featured CSV Parser with a Simple API](https://github.com/adaltas/node-csv) — A CSV suite for generating, parsing, transforming and serializing data, tested on large datasets (summary from the issue)
- [Five Ways to Prevent Code Injection in JavaScript and Node](https://snyk.io/blog/5-ways-to-prevent-code-injection-in-javascript-and-node-js/) — Liran Tal's best practices for protecting Node projects from code injection (summary from the issue)
- [A Look at Class `static` Initializer Blocks in V8 9.1](https://v8.dev/features/class-static-initializer-blocks) — Explains new class syntax for code that runs once per class definition (summary from the issue)

### Tutorials and stories

- [Sending Tuples from Node to Rust (and Back)](https://nightly.fluvio.io/blog/2021/04/node-bindgen-tuples/) — Nick Mosher describes problems passing tuples between Node and a Rust API and how they were solved (summary from the issue)
- [Using Top-Level `await` in Node Modules](https://www.stefanjudis.com/today-i-learned/top-level-await-is-available-in-node-js-modules/) — Top-level `await` works in ES modules from Node 14.8 without the harmony flag (summary from the issue)
- [Node Development with Docker and Docker Compose](https://www.nodejsdesignpatterns.com/blog/node-js-development-with-docker-and-docker-compose/) — A Docker and Compose setup for Node development, with pros and cons (summary from the issue)
- [Deploying Packages with GitHub Actions](https://channel9.msdn.com/Shows/DevOps-Lab/Deploying-packages-with-GitHub-Actions) — A video episode on publishing packages from GitHub Actions (summary from the issue)
- [Getting Started with Apache Kafka in Node.js](https://thecodebarbarian.com/getting-started-with-apache-kafka-in-node-js.html) — Valeri Karpov introduces producing and consuming Kafka messages from Node (summary from the issue)

### Code and tools

- [active-win: Get Metadata About the Active Window](https://github.com/sindresorhus/active-win) — Reports the active window's title, size and position (summary from the issue)
- [iohook: Global Keyboard and Mouse Listener](https://github.com/wilix-team/iohook) — Tracks keyboard and pointer input system-wide, with sample code (summary from the issue)
- [StrongSoap 3.2: A SOAP Driver for Node](https://github.com/strongloop/strong-soap) — A full rewrite of node-soap and a heavier alternative to easy-soap-request (summary from the issue)
- [PM2 WebUI: An Open-Source Alternative to PM2 Plus](https://github.com/suryamodulus/pm2-webui) — An open-source web interface for the PM2 process manager (summary from the issue)
- [it-to-stream 1.0: Convert Streaming Iterables to Node Streams](https://github.com/alanshaw/it-to-stream) — Converts async iterables into Node streams (summary from the issue)
- [Tail: A Zero Dependency Module for Tailing a File](https://github.com/lucagrulla/node-tail) — A dependency-free module to follow a file as it grows (summary from the issue)
- [p-queue: A Promise Queue with Concurrency Control](https://github.com/sindresorhus/p-queue) — Limits how many promises run at once, useful for rate-limiting API calls (summary from the issue)

### ICYMI

- [Learn to Implement User Authentication in Node Apps Using Passport.js](https://www.freecodecamp.org/news/learn-to-implement-user-authentication-in-node-apps-using-passport-js/) — A free six-hour video course building authentication from scratch in Node and Express (summary from the issue)
- [Online Radio Server in Pure Node.js](https://blog.logrocket.com/online-radio-server-pure-node-js/) — Building an online radio streaming server using only Node (summary from the issue)
- [Automate API Testing with Postman](https://www.smashingmagazine.com/2020/09/automate-api-testing-postman/) — Writing automated tests for web APIs with Postman (summary from the issue)
- [Lighthouse Parade](https://github.com/cloudfour/lighthouse-parade) — A CLI that crawls a domain and gathers Lighthouse reports for every page (summary from the issue)
- [Motionless](https://github.com/chr15m/motionless) — A Node-built static site generator for plain JavaScript and HTML sites (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; April 2021 security releases 15.14.0, 14.16.1, 12.22.1 and 10.24.1. · area: runtime
- [OpenSSL](https://www.openssl.org/news/secadv/20210325.txt) — TLS library with two fixed vulnerabilities. · area: security
- [y18n](https://www.npmjs.com/package/y18n) — i18n library updated in bundled npm to fix prototype pollution. · area: security
- [csv](https://github.com/adaltas/node-csv) — NodeCSV suite for CSV generate, parse, transform and stringify. · area: utilities
- [V8](https://v8.dev/features/class-static-initializer-blocks) — Engine; 9.1 adds class static initializer blocks. · area: runtime
- [active-win](https://github.com/sindresorhus/active-win) — Active window metadata. · area: utilities
- [iohook](https://github.com/wilix-team/iohook) — Global keyboard and mouse listener. · area: utilities
- [strong-soap](https://github.com/strongloop/strong-soap) — SOAP driver for Node; 3.2 released. · area: http-networking
- [pm2-webui](https://github.com/suryamodulus/pm2-webui) — Web UI for PM2. · area: observability
- [it-to-stream](https://github.com/alanshaw/it-to-stream) — Streaming iterables to Node streams; 1.0. · area: utilities
- [tail](https://github.com/lucagrulla/node-tail) — Zero-dependency file tailing. · area: utilities
- [p-queue](https://github.com/sindresorhus/p-queue) — Promise queue with concurrency control. · area: utilities
- [passport](https://www.npmjs.com/package/passport) — Authentication middleware used in the course. · area: security
- [lighthouse-parade](https://github.com/cloudfour/lighthouse-parade) — Crawl a site and collect Lighthouse reports. · area: testing
- [motionless](https://github.com/chr15m/motionless) — Static site generator for plain JS and HTML. · area: build-tooling

## Worth learning next

- Prototype pollution: how it happens in deep-merge code and how to defend against it.
- Producer and consumer patterns for Kafka in Node, compared with the KafkaJS client.
- Rate-limiting outbound API calls with p-queue or a token bucket.

## Source

- Issue on the web: https://nodeweekly.com/issues/383
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/178b225db79dfdb3)
