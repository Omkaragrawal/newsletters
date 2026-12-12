---
title: "Node Weekly #438: Node 16 LTS now on AWS Lambda"
source: "Node Weekly"
date: 2022-05-19
topic: nodejs
tags: [node-weekly, aws-lambda, nodejs-releases, web-scraping, google-sheets]
link: "https://nodeweekly.com/issues/438"
gmail_thread: "180dd05a92c804aa"
---

## Summary

AWS Lambda gained an official Node.js 16 runtime, and Node 18.2.0 added a way to close all connections on an http.Server along with npm, Undici and OpenSSL updates. The lead article shows scraping data straight from a page's JavaScript heap snapshot, and the tools section covers google-spreadsheet, pkg 5.7 with Node 18 support, and a minimal statsd client.

## Key takeaways

- AWS Lambda now supports the Node.js 16 LTS runtime.
- Node 18.2.0 adds a way to close every connection on an http.Server, useful for clean shutdowns, plus npm, Undici and OpenSSL updates.
- Heap snapshots let scrapers read a page's in-memory data objects instead of parsing the DOM.
- Node's docs on filesystems explain differences such as case sensitivity that bite cross-platform code.
- pkg 5.7.0 supports Node 18; crypto-random-string 5.0 works in both Node and the browser.

## Links

- [Web Scraping via JS Runtime Heap Snapshots](https://www.adriancooney.ie/blog/web-scraping-via-javascript-heap-snapshots) — Extracting data objects from a page's JavaScript heap with puppeteer-heap-snapshot. (summary from the issue)
- [Node v18.2.0 (Current) Released](https://nodejs.org/en/blog/release/v18.2.0/) — Modest release updating npm, Undici and OpenSSL handling and adding a way to close all http.Server connections. (summary from the issue)
- [Node.js 16.x Runtime Now Available in AWS Lambda](https://aws.amazon.com/blogs/compute/node-js-16-x-runtime-now-available-in-aws-lambda/) — AWS announces Lambda support for Node 16 LTS. (summary from the issue)

### Quick bytes

- [Star History](https://star-history.com/) — Charts a GitHub repo's star count over time. (summary from the issue)
- [Node v14.19.3 (LTS)](https://nodejs.org/en/blog/release/v14.19.3/) — A new Node 14 LTS release. (summary from the issue)
- [Why /bin, /sbin, /usr/bin and /usr/local/bin are separate](http://lists.busybox.net/pipermail/busybox/2010-December/074114.html) — Mailing list email explaining the history of the Unix directory split. (summary from the issue)

### Articles

- [Deploying Node-RED to Google App Engine](https://coderevue.net/posts/deploy-node-red-gcp/) — Hosting the Node-RED automation environment on Google App Engine. (summary from the issue)
- [Best Practices for Working with Different Filesystems](https://nodejs.org/en/docs/guides/working-with-different-filesystems/) — Node docs on filesystem differences such as case sensitivity. (summary from the issue)
- [Hosting a Ghost Blog for Free on Fly.io, Quickly](https://www.autodidacts.io/host-a-ghost-blog-free-on-fly-io/) — Running a Ghost blog on Fly.io's free tier. (summary from the issue)

### Code & Tools

- [google-spreadsheet](https://theoephraim.github.io/node-google-spreadsheet/) — Library for reading and writing Google Sheets documents from Node. (summary from the issue)
- [crypto-random-string 5.0](https://github.com/sindresorhus/crypto-random-string) — Generates cryptographically strong random strings, now in Node and the browser. (summary from the issue)
- [pkg 5.7.0](https://github.com/vercel/pkg) — Packages Node projects into executables; adds Node 18 support. (summary from the issue)
- [Dats 3.0](https://github.com/immobiliare/dats) — Minimal zero-dependency statsd client. (summary from the issue)
- [capture-website 2.4](https://github.com/sindresorhus/capture-website) — Puppeteer wrapper for taking website screenshots from Node or the CLI. (summary from the issue)
- [Fast-Fuzz](https://www.npmjs.com/package/fast-fuzz) — Automated fuzzer and test generator for TypeScript. (summary from the issue)
- [Fast-Fuzz on GitHub](https://github.com/WeWatchWall/fast-fuzz) — Source repository for Fast-Fuzz. (summary from the issue)
- [url-unshort](https://github.com/nodeca/url-unshort) — Expands shortened URLs to their final destinations. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 18.2.0 and 14.19.3 released, Node 16 on Lambda. · area: runtime
- [puppeteer-heap-snapshot](https://www.npmjs.com/package/puppeteer-heap-snapshot) — Extracts data from page heap snapshots for scraping. · area: utilities
- [Star History](https://star-history.com/) — GitHub star charts. · area: utilities
- [node-red](https://www.npmjs.com/package/node-red) — Low-code automation tool, deployed to App Engine. · area: devops-infra
- [google-spreadsheet](https://theoephraim.github.io/node-google-spreadsheet/) — Google Sheets API wrapper. · area: utilities
- [crypto-random-string](https://github.com/sindresorhus/crypto-random-string) — Secure random strings; 5.0 works in browsers. · area: security
- [pkg](https://github.com/vercel/pkg) — Executable packager; 5.7.0 supports Node 18. · area: build-tooling
- [@immobiliarelabs/dats](https://github.com/immobiliare/dats) — Minimal statsd client; 3.0 released. · area: observability
- [capture-website](https://github.com/sindresorhus/capture-website) — Website screenshots; 2.4 released. · area: utilities
- [fast-fuzz](https://www.npmjs.com/package/fast-fuzz) — Fuzzer and test generator for TypeScript. · area: testing
- [url-unshort](https://github.com/nodeca/url-unshort) — Short URL expander. · area: http-networking

## Worth learning next

- Graceful shutdown of Node HTTP servers with closeAllConnections and keep-alive.
- Pushing app metrics to statsd and on into a metrics backend.

## Source

- Issue on the web: https://nodeweekly.com/issues/438
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/180dd05a92c804aa)
