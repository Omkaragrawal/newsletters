---
title: "Node Weekly #403: Running a Node app with Google Cloud Spanner"
source: "Node Weekly"
date: 2021-09-02
topic: nodejs
tags: [node-weekly, security-releases, electron, logging, node-fetch]
link: "https://nodeweekly.com/issues/403"
gmail_thread: "17ba7b8380093c12"
---

## Summary

This issue leads with deploying a Cloud Spanner-backed Node app on Google Cloud, Electron 14's release and logging best practices. Node 12.22.6 and 14.17.6 patch tar, arborist and npm CLI flaws, and tools include node-fetch 3.0 going pure ESM and smartcrop.js for content-aware cropping.

## Key takeaways

- Node 12.22.6 and 14.17.6 fix file-overwrite, symlink and path-sanitisation bugs in node-tar, arborist and the npm CLI; update both LTS lines.
- Electron 14 ships Chromium 93, Node 14.17 and V8 9.3, and removes the `remote` module.
- Logging advice: never log sensitive data, write clear messages and use log levels consistently.
- node-fetch 3.0 is now a pure ES module, so CommonJS projects need a dynamic import or should stay on v2.
- Passport remains a reasonable way to add authentication strategies without writing them from scratch.
- Node pairs well with Kafka for reactive, event-driven systems.

## Links

### Articles

- [Deploying a Cloud Spanner-Based Node App](https://cloud.google.com/blog/topics/developers-practitioners/deploying-cloud-spanner-based-nodejs-application) — Google walks through building a simple app on the managed Cloud Spanner database and deploying it. (summary from the issue)
- [Electron 14.0.0 Released](https://www.electronjs.org/blog/electron-14-0) — New major release with Chromium 93, Node 14.17 and V8 9.3, dropping the remote module. (summary from the issue)
- [Best Practices for Logging in Node](https://blog.appsignal.com/2021/09/01/best-practices-for-logging-in-nodejs.html) — Nine logging tips, including protecting sensitive data and using log levels properly. (summary from the issue)
- [August 31 2021 Security Releases](https://nodejs.org/en/blog/vulnerability/aug-2021-security-releases2/) — Node 12.22.6 and 14.17.6 patch node-tar, arborist and npm CLI vulnerabilities. (summary from the issue)
- [How to Use Puppeteer to Automate Chrome in an API with Netlify Serverless Functions](https://spacejelly.dev/posts/how-to-use-puppeteer-to-automate-chrome-in-an-api-with-netlify-serverless-functions/) — Colby Fayock combines Netlify functions and Chrome automation into an HTTP service. (summary from the issue)
- [Software Development Topics I've Changed My Mind On After Six Years](https://chriskiehl.com/article/thoughts-after-6-years) — An Amazon engineer on changed views, including preferring typed languages and holding best practices more loosely. (summary from the issue)
- [Reverse Proxying Node Apps on Windows with IIS](https://travishorn.com/reverse-proxying-node-js-apps-on-windows-with-iis-acee318b6759) — Hosting Node apps on Windows behind IIS as a reverse proxy. (summary from the issue)
- [Building Reactive Systems with Node.js](https://developers.redhat.com/articles/2021/08/31/building-reactive-systems-nodejs) — Why Node suits reactive systems, with an example built on Node and Apache Kafka. (summary from the issue)
- [Using Passport for Authentication in Node.js](https://blog.logrocket.com/using-passport-authentication-node-js/) — Using the Passport module for authentication instead of building it yourself. (summary from the issue)

### Code and tools

- [smartcrop.js](https://github.com/jwagner/smartcrop.js) — Finds the most important area of an image to crop to, in browser and Node. (summary from the issue)
- [node-fetch 3.0](https://github.com/node-fetch/node-fetch) — window.fetch-compatible API for Node, now a pure ES module. (summary from the issue)
- [JZZ 1.4.0](https://github.com/jazz-soft/JZZ) — Web MIDI API for Node and browsers to send, receive and play MIDI. (summary from the issue)
- [file-icon](https://github.com/sindresorhus/file-icon) — Gets a file's or app's icon as a PNG on macOS. (summary from the issue)
- [on-change 4.0](https://github.com/sindresorhus/on-change) — Watches objects and arrays for changes; 4.0 is pure ESM with typed array and DataView support. (summary from the issue)
- [Fiddly](https://fiddly.netlify.app/) — Turns a readme.md into a simple, attractive HTML page. (summary from the issue)
- [Fiddly GitHub repo](https://github.com/SaraVieira/fiddly) — Source for Fiddly. (summary from the issue)

### Quick bits

- [AdonisJS August 2021 release](https://docs.adonisjs.com/releases/august-2021-release) — The AdonisJS framework's major August release. (summary from the issue)
- [N|Solid v4.5.9](https://nodesource.com/blog/announcing-N|Solid-v4.5.9) — NodeSource announces a new N|Solid runtime release. (summary from the issue)

## Packages and tools

- [@google-cloud/spanner](https://www.npmjs.com/package/@google-cloud/spanner) — Node client for Cloud Spanner. · area: databases-orms
- [electron](https://www.npmjs.com/package/electron) — Desktop app framework; 14.0 drops the remote module. · area: frontend-ui
- [Node.js](https://nodejs.org/) — Runtime; 12.22.6 and 14.17.6 are security releases. · area: runtime
- [tar](https://www.npmjs.com/package/tar) — node-tar, patched for file-overwrite bugs. · area: security
- [@npmcli/arborist](https://www.npmjs.com/package/@npmcli/arborist) — npm's dependency tree manager, patched for symlink issues. · area: build-tooling
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Chrome automation in serverless functions. · area: testing
- [kafkajs](https://www.npmjs.com/package/kafkajs) — Kafka client for Node used in reactive systems. · area: messaging-queues
- [passport](https://www.npmjs.com/package/passport) — Authentication middleware. · area: security
- [smartcrop](https://github.com/jwagner/smartcrop.js) — Content-aware image cropping. · area: utilities
- [node-fetch](https://github.com/node-fetch/node-fetch) — Fetch API for Node; 3.0 is ESM-only. · area: http-networking
- [jzz](https://github.com/jazz-soft/JZZ) — MIDI library; 1.4.0. · area: utilities
- [file-icon](https://github.com/sindresorhus/file-icon) — macOS file icons as PNG. · area: utilities
- [on-change](https://github.com/sindresorhus/on-change) — Object and array change watcher; 4.0. · area: utilities
- [fiddly](https://github.com/SaraVieira/fiddly) — README to HTML page generator. · area: build-tooling
- [@adonisjs/core](https://www.npmjs.com/package/@adonisjs/core) — AdonisJS framework; August 2021 release. · area: web-frameworks
- [N|Solid](https://nodesource.com/blog/announcing-N|Solid-v4.5.9) — NodeSource's enterprise Node runtime; v4.5.9. · area: observability

## Worth learning next

- Structured logging and log levels in production Node services.
- Event-driven architecture with Kafka consumers in Node.

## Source

- Issue on the web: https://nodeweekly.com/issues/403
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17ba7b8380093c12)
