---
title: "Node Weekly #345: Node 14.5, how to use all the new Node 14 features, and bye bye Hapi?"
source: "Node Weekly"
date: 2020-07-02
topic: nodejs
tags: [node-weekly, nodejs-releases, logging, hapi, databases]
link: "https://nodeweekly.com/issues/345"
gmail_thread: "173108cfd1a62502"
---

## Summary

Node 14.5.0 lands with V8 8.3 and an experimental EventTarget, while 12.18.2 LTS fixes memory leaks. The issue opens with an introduction to the Logality logger and a scare that the Hapi framework was ending, softened by a follow-up promising support through the year and a commercial version after. Tutorials cover Node 14's new language features, WSL 2 dev containers and queues, and tools include node-oracledb 5.0, Caporal.js 2.0 and node-dev.

## Key takeaways

- Node 14.5.0 upgrades V8 to 8.3 (mostly performance and fixes) and adds an experimental DOM-style `EventTarget`.
- Node 12.18.2 LTS is a bug-fix release aimed at memory leaks.
- Hapi's maintainer said the framework stays fully supported until the end of 2020, with a commercial version planned for at least two more years.
- Node 14 brings optional chaining, nullish coalescing, diagnostic reports and top-level await, which together are enough to build a small performance monitor.
- Caporal.js 2.0 is not backward compatible with v1; node-dev reloads only when a required file changes, so it needs no watch rules.
- node-oracledb 5.0 is Oracle's own maintained Node driver for its database.

## Links

- [Why Logs are Important, Introducing Logality](https://thanpol.as/nodejs/why-logs-are-important-introducing-logality) — Thanasis Polychronakis explains why structured logging matters and introduces Logality, a logger with built-in and custom serializers, filtering and sync or async output. (summary from the issue)
- [Node v14.5.0 Released](https://nodejs.org/en/blog/release/v14.5.0/) — Release notes for 14.5.0, which moves to V8 8.3 and adds an experimental EventTarget API. (summary from the issue)
- [Low Code for the Node.js Developer with Node-RED](https://www.youtube.com/watch?v=y-vlPdW5IoM) — Talk by Node-RED lead Nick O'Leary on low-code ideas for Node developers and how Node-RED works. (summary from the issue)
- [Hapi's Hour is Coming to an End?](https://twitter.com/hapijs/status/1275887984114413569) — The Hapi project's post about winding down, later clarified: full support until the end of the year and a commercial edition afterwards. (summary from the issue)
- [Node v12.18.2 (LTS) Released](https://nodejs.org/en/blog/release/v12.18.2/) — LTS release notes focused on fixing memory leaks. (summary from the issue)

### Articles, Opinions & Tutorials

- [Using Node 14's New and Experimental Features](https://medium.com/@erickwendel/node-v14-x-is-up-deep-diving-into-new-features-ace6dd89ac0b) — Erick Wendel builds an app performance monitor with optional chaining, nullish coalescing, diagnostic reports and top-level await. (summary from the issue)
- [Using Remote Containers in WSL 2](https://code.visualstudio.com/blogs/2020/07/01/containers-wsl) — VS Code team post on running Docker containers under WSL 2 as isolated dev environments wired into the editor. (summary from the issue)
- [The Bits And Bytes of Binary](https://www.youtube.com/watch?v=pOM86M1pGb4) — Low Level JavaScript video on binary fundamentals that sit under many algorithms. (summary from the issue)
- [A Deep Dive Into Queues in Node.js](https://blog.logrocket.com/a-deep-dive-into-queues-in-node-js/) — Explains the queues behind the event loop, their types and how they shape async work. (summary from the issue)
- [Behind the Scenes of Node.js Distributions](https://www.youtube.com/watch?v=1nYswjtEUvE) — Talk on how Node releases are built and distributed. (summary from the issue)
- [How to Test and Play with Web APIs the Easy Way with Postman](https://www.freecodecamp.org/news/how-to-test-and-play-with-web-apis-the-easy-way-with-postman/) — Beginner guide to exploring and testing web APIs in Postman. (summary from the issue)

### Tools, Resources and Libraries

- [node-oracledb 5.0](https://github.com/oracle/node-oracledb) — Version 5.0 of Oracle's official database driver for Node. (summary from the issue)
- [Caporal.js 2.0](https://github.com/mattallty/Caporal.js) — CLI framework release adding help generation, colours, verbosity levels, logging and typo suggestions. (summary from the issue)
- [node-dev](https://github.com/fgnass/node-dev) — Reloader that hooks `require` and restarts only when a loaded file changes. (summary from the issue)
- [DDB-Table](https://github.com/neuledge/ddb-table) — Strongly typed TypeScript library for querying and modelling DynamoDB documents. (summary from the issue)
- [NodeBB 1.14.0](https://github.com/NodeBB/NodeBB) — New release of the mature, GPLv3 Node-based forum software. (summary from the issue)
- [awesome-nodejs-security](https://github.com/lirantal/awesome-nodejs-security) — Liran Tal's curated list of Node security libraries, tools and incidents. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 14.5.0 brings V8 8.3 and experimental EventTarget, 12.18.2 LTS fixes memory leaks. · area: runtime
- [Logality](https://www.npmjs.com/package/logality) — Logger with serializers, filtering and sync or async modes; newly introduced. · area: observability
- [node-red](https://www.npmjs.com/package/node-red) — Low-code, flow-based programming tool built on Node. · area: utilities
- [hapi](https://www.npmjs.com/package/@hapi/hapi) — Web framework; support confirmed through the end of 2020 with a commercial version planned. · area: web-frameworks
- [node-oracledb](https://github.com/oracle/node-oracledb) — Oracle Database driver; 5.0 released. · area: databases-orms
- [Caporal.js](https://github.com/mattallty/Caporal.js) — Framework for command line apps; 2.0 adds help, colours, logging and typo suggestions, not compatible with v1. · area: cli-terminal
- [node-dev](https://github.com/fgnass/node-dev) — Zero-config auto-reloading for Node during development. · area: build-tooling
- [ddb-table](https://github.com/neuledge/ddb-table) — Typed DynamoDB query and modelling library. · area: databases-orms
- [NodeBB](https://github.com/NodeBB/NodeBB) — Node forum software; 1.14.0 released. · area: utilities
- [awesome-nodejs-security](https://github.com/lirantal/awesome-nodejs-security) — Curated list of Node security resources. · area: security

## Worth learning next

- EventTarget in Node and how it differs from EventEmitter.
- Structured logging practices and serializers for production Node services.
- How the event loop's phases and queues order async callbacks.

## Source

- Issue on the web: https://nodeweekly.com/issues/345
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/173108cfd1a62502)
