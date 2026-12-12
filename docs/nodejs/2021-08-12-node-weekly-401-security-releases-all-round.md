---
title: "Node Weekly #401: Security releases all round"
source: "Node Weekly"
date: 2021-08-12
topic: nodejs
tags: [node-weekly, security-releases, v8, deno, postgres]
link: "https://nodeweekly.com/issues/401"
gmail_thread: "17b3b8aec32dad0f"
---

## Summary

Node 16.6.2, 14.17.5 and 12.22.5 fix the same three security issues, two of them high severity, and V8 9.3 adds Object.hasOwn and error causes. The issue also notes npm pausing its abandoned-package adoption process, Deno 1.13's stable HTTP server, and SQL-first libraries such as PureORM and Slonik, before a summer break.

## Key takeaways

- The August 2021 security releases fix high-severity bugs in the DNS library and http2 on all three supported lines; upgrade.
- Tim Perry shows the lowest-rated fix can silently turn off TLS certificate verification, so treat it as serious.
- V8 9.3 brings faster compilation, `Object.hasOwn` and the `cause` option for errors, heading to Node soon.
- npm suspended its process for adopting abandoned packages after one wasn't actually abandoned.
- Deno 1.13 stabilises its native HTTP server API and adds more TLS options.
- PureORM and Slonik favour writing native SQL; Keyv offers a key-value or TTL cache over many backends; Awilix provides dependency injection.

## Links

### Top stories

- [August 2021 Security Releases](https://nodejs.org/en/blog/vulnerability/aug-2021-security-releases/) — Node 16.6.2, 14.17.5 and 12.22.5 fix three issues, including high-severity ones in the DNS library and http2. (summary from the issue)
- [Node v16.6.2](https://nodejs.org/en/blog/release/v16.6.2/) — Release notes for the 16.x security update. (summary from the issue)
- [Node v14.17.5](https://nodejs.org/en/blog/release/v14.17.5/) — Release notes for the 14.x security update. (summary from the issue)
- [Node v12.22.5](https://nodejs.org/en/blog/release/v12.22.5/) — Release notes for the 12.x security update. (summary from the issue)
- [V8 Release v9.3](https://v8.dev/blog/v8-release-93) — Faster compilation, Object.hasOwn and error causes, arriving in Node soon. (summary from the issue)

### Quick bits

- [npm pauses abandoned-package adoption](https://twitter.com/andrewmd5/status/1423915732979437571) — A developer reports npm suspended its adoption process after he was given a package that wasn't actually abandoned. (summary from the issue)
- [Node HTTPS vulnerability](https://httptoolkit.tech/blog/node-https-vulnerability/) — Tim Perry argues the lowest-severity fix this week matters because it can disable TLS certificate checks by accident. (summary from the issue)
- [How to License and Distribute Commercial Node Modules](https://keygen.sh/blog/how-to-license-and-distribute-commercial-node-modules/) — A look at licensing and distributing paid Node modules, written around a commercial service. (summary from the issue)

### Articles and releases

- [Deno 1.13 Released](https://deno.com/blog/v1.13) — Adds a stable native HTTP server API, language server improvements, more TLS options and V8 9.3. (summary from the issue)
- [How to Publish Node.js Docker Images to Docker Hub with GitHub Actions](https://snyk.io/blog/how-to-publish-node-js-docker-images-to-docker-hub-registry-using-github-actions/) — Liran Tal's workflow for pushing Node images to Docker Hub from CI. (summary from the issue)
- [Learning MongoDB by Building a Project](https://www.youtube.com/watch?v=VEe4Axl0MSE) — An unedited livestream building a Node, Next.js and MongoDB Atlas app. (summary from the issue)
- [How Writing Can Advance Your Career as a Developer](https://stackoverflow.blog/2021/08/09/how-writing-can-advance-your-career-as-a-developer/) — Karl Hughes on writing as a career lever for developers. (summary from the issue)
- [Using Express.js Routes for Promise-Based Error Handling](https://www.toptal.com/express-js/routes-js-promises-error-handling) — How to handle promise rejections consistently in Express routes. (summary from the issue)
- [Testing Authenticated Routes in AdonisJS](https://warrenwong.org/posts/testing-authenticated-routes-in-adonisjs/) — Warren Wong explains testing routes behind authentication in AdonisJS. (summary from the issue)

### Code and tools

- [PureORM](https://github.com/craigmichaelmartin/pure-orm) — Write native SQL and get back nested business objects instead of using a query-building ORM. (summary from the issue)
- [Keyv](https://keyv.js.org/#/) — Simple key-value storage or TTL cache with many backends. (summary from the issue)
- [Caterpillar 6.8](https://github.com/bevry/caterpillar) — Logger with RFC 3164 levels, filtering, piping to streams and Deno support. (summary from the issue)
- [Slonik v24](https://github.com/gajus/slonik) — Postgres client that abstracts repetitive patterns and guards against unsafe behaviour. (summary from the issue)
- [Awilix](https://github.com/jeffijoe/awilix) — An inversion of control container for Node. (summary from the issue)
- [Dependency Injection in Node.js, 2016 edition](https://medium.com/@Jeffijoe/dependency-injection-in-node-js-2016-edition-part-3-c01471c09c6d) — The author's older tutorial on dependency injection with Awilix. (summary from the issue)
- [Octokit.js 1.4.0](https://github.com/octokit/octokit.js) — Batteries-included GitHub SDK for browsers, Deno and Node. (summary from the issue)
- [negative-array 3.0](https://github.com/sindresorhus/negative-array) — Negative array indexes via Proxies, a good way to see how proxies work. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 16.6.2, 14.17.5 and 12.22.5 fix DNS and http2 security bugs. · area: runtime
- [V8](https://v8.dev/) — JavaScript engine; 9.3 adds Object.hasOwn and error causes. · area: runtime
- [Deno](https://deno.com/) — JavaScript runtime; 1.13 stabilises its native HTTP server. · area: runtime
- [express](https://www.npmjs.com/package/express) — Web framework, promise error handling in routes. · area: web-frameworks
- [@adonisjs/core](https://www.npmjs.com/package/@adonisjs/core) — AdonisJS framework, testing authenticated routes. · area: web-frameworks
- [pure-orm](https://github.com/craigmichaelmartin/pure-orm) — SQL toolkit returning business objects. · area: databases-orms
- [keyv](https://keyv.js.org/#/) — Multi-backend key-value store. · area: databases-orms
- [caterpillar](https://github.com/bevry/caterpillar) — Logging system; 6.8. · area: observability
- [slonik](https://github.com/gajus/slonik) — Postgres client; v24. · area: databases-orms
- [awilix](https://github.com/jeffijoe/awilix) — IoC container. · area: utilities
- [octokit](https://github.com/octokit/octokit.js) — GitHub SDK; 1.4.0. · area: devops-infra
- [negative-array](https://github.com/sindresorhus/negative-array) — Negative indexes via Proxies; 3.0. · area: utilities

## Worth learning next

- How TLS certificate verification works in Node's https and tls modules.
- Error causes and Object.hasOwn for cleaner error handling.
- Dependency injection containers in Node services.

## Source

- Issue on the web: https://nodeweekly.com/issues/401
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17b3b8aec32dad0f)
