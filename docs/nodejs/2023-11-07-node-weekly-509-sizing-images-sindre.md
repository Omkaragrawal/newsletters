---
title: "Node Weekly #509: Sizing up your images with Sindre"
source: "Node Weekly"
date: 2023-11-07
topic: nodejs
tags: [node-weekly, security, image-processing, langchain, deno, heroku]
link: "https://nodeweekly.com/issues/509"
gmail_thread: "18bab0f796344859"
---

## Summary

The issue opens with Liran Tal's curated Awesome Node Security list and Sindre Sorhus's image-dimensions library, then a guide to building a retrieval-augmented generation app with LangChain in Node. In brief, Deno 1.38 can install packages with npm or pnpm, Bun made node:http 14% faster, Heroku switched its default to Node 20, and Eleventy got a mascot, followed by tools like istextorbinary, Super Expressive and node-llama-cpp.

## Key takeaways

- Awesome Node Security collects libraries (such as Helmet), learning material, tools and incident write-ups in one list.
- image-dimensions returns pixel width and height for JPEG, PNG, APNG and GIF in any modern JavaScript runtime.
- LangChain works from Node, making RAG apps possible without Python.
- Deno 1.38 supports installing dependencies with npm or pnpm.
- Heroku now defaults to Node.js 20.x.
- node-llama-cpp 2.8 runs AI models locally through llama.cpp bindings; actions/setup-node reached 4.0.

## Links

- [Awesome Node Security](https://github.com/lirantal/awesome-nodejs-security) — Liran Tal's curated list of Node security libraries, learning resources, tools and incident stories (summary from the issue)
- [image-dimensions](https://github.com/sindresorhus/image-dimensions) — Gets image width and height for JPEG, PNG, APNG and GIF in any modern runtime, with more formats wanted (summary from the issue)
- [Building AI Apps with LangChain and Node.js](https://developer.salesforce.com/blogs/2023/11/building-ai-applications-with-langchain-and-node-js) — Julián Duque builds a RAG app with LangChain's JavaScript version (summary from the issue)

### In brief

- [Deno 1.38](https://deno.com/blog/v1.38) — Deno can now install packages using npm or pnpm, improving Node compatibility (summary from the issue)
- [Bun v1.0.10: node:http gets 14% faster](https://bun.sh/blog/bun-v1.0.10#node-http-gets-14-faster) — Bun speeds up its node:http wrapper around Bun.serve by 14% (summary from the issue)
- [Heroku: Node.js 20.x is now the default](https://devcenter.heroku.com/changelog-items/2708) — Heroku apps now get Node 20 by default (summary from the issue)
- [VS Code floating editor windows](https://github.com/microsoft/vscode/issues/10121#issuecomment-1790316086) — Support for moving editors into floating windows is on its way (summary from the issue)
- [webapp-to-winservice](https://github.com/jakobwarnhjelm/webapp-to-winservice) — Experiments showing how to run a Node app as a Windows service (summary from the issue)
- [NodeConf EU](https://www.nodeconf.eu/) — The Irish Node conference is under way, with talk videos to follow (summary from the issue)
- [Eleventy's new mascot](https://www.11ty.dev/blog/mascot-david/) — Eleventy unveils a mascot while Node's contest continues (summary from the issue)

### Articles

- [How to Build a Server-Side React App Using Vite and Express](https://thenewstack.io/how-to-build-a-server-side-react-app-using-vite-and-express/) — Paul Scanlon demonstrates SSR and server-side data fetching without a full framework (summary from the issue)
- [Best Practices for Bootstrapping a Node App Configuration](https://www.lirantal.com/blog/best-practices-for-bootstrapping-a-node-js-application-configuration) — Liran Tal on setting up configuration for a Node application (summary from the issue)

### Code and tools

- [istextorbinary](https://github.com/bevry/istextorbinary) — Tells whether a file is text or binary from its name and then its contents; 7.0 released (summary from the issue)
- [Super Expressive](https://github.com/francisrstokes/super-expressive) — Builds regular expressions with a fluent, near-natural-language API (summary from the issue)
- [log-update](https://github.com/sindresorhus/log-update) — Logs by overwriting the previous output, handy for progress bars; 6.0 released (summary from the issue)
- [node-datachannel](https://github.com/murat-dogan/node-datachannel) — Node bindings for libdatachannel, a C++17 WebRTC and WebSockets implementation; 0.5 released (summary from the issue)
- [Cloud SQL Node.js Connector](https://github.com/GoogleCloudPlatform/cloud-sql-nodejs-connector) — Connect to Google Cloud SQL instances from Node; 1.1 released (summary from the issue)
- [setup-node](https://github.com/actions/setup-node) — GitHub Action that installs a chosen Node version; 4.0 released (summary from the issue)
- [unix-permissions](https://github.com/ehmicky/unix-permissions) — Helpers for POSIX file permissions; 6.0 released (summary from the issue)
- [node-llama-cpp](https://github.com/withcatai/node-llama-cpp) — Run AI models locally through llama.cpp bindings; 2.8 released (summary from the issue)
- [temporary-path](https://github.com/sindresorhus/temporary-path) — Generates a random temporary path or directory; 1.0 released (summary from the issue)
- [Nightwatch.js](https://github.com/nightwatchjs/nightwatch) — Integrated end-to-end testing framework; 3.3 released (summary from the issue)
- [file-type](https://github.com/sindresorhus/file-type) — Detects the file type of a buffer; 18.6 released (summary from the issue)

## Packages and tools

- [helmet](https://www.npmjs.com/package/helmet) — Security headers middleware listed in Awesome Node Security. · area: security
- [image-dimensions](https://github.com/sindresorhus/image-dimensions) — Image width and height detection. · area: utilities
- [langchain](https://www.npmjs.com/package/langchain) — LLM application framework used for RAG in Node. · area: ai-llm
- [Deno](https://deno.com/blog/v1.38) — Runtime; 1.38 installs with npm or pnpm. · area: runtime
- [Bun](https://bun.sh/blog/bun-v1.0.10#node-http-gets-14-faster) — Runtime; 1.0.10 speeds up node:http. · area: runtime
- [Heroku](https://devcenter.heroku.com/changelog-items/2708) — Platform now defaulting to Node 20. · area: devops-infra
- [vite](https://www.npmjs.com/package/vite) — Build tool used for server-side React with Express. · area: build-tooling
- [istextorbinary](https://github.com/bevry/istextorbinary) — Text or binary file detection; 7.0 released. · area: utilities
- [super-expressive](https://github.com/francisrstokes/super-expressive) — Fluent regex builder. · area: utilities
- [log-update](https://github.com/sindresorhus/log-update) — Overwriting terminal logger; 6.0 released. · area: cli-terminal
- [node-datachannel](https://github.com/murat-dogan/node-datachannel) — WebRTC data channels; 0.5 released. · area: http-networking
- [@google-cloud/cloud-sql-connector](https://github.com/GoogleCloudPlatform/cloud-sql-nodejs-connector) — Cloud SQL connector; 1.1 released. · area: databases-orms
- [actions/setup-node](https://github.com/actions/setup-node) — GitHub Action for Node setup; 4.0 released. · area: devops-infra
- [unix-permissions](https://github.com/ehmicky/unix-permissions) — POSIX permissions helpers; 6.0 released. · area: utilities
- [node-llama-cpp](https://github.com/withcatai/node-llama-cpp) — Local LLMs via llama.cpp; 2.8 released. · area: ai-llm
- [temporary-path](https://github.com/sindresorhus/temporary-path) — Temporary paths; 1.0 released. · area: utilities
- [nightwatch](https://github.com/nightwatchjs/nightwatch) — End-to-end testing; 3.3 released. · area: testing
- [file-type](https://github.com/sindresorhus/file-type) — File type detection; 18.6 released. · area: utilities

## Worth learning next

- Work through the Awesome Node Security list and pick two libraries to adopt.
- Build a small RAG prototype with LangChain JS over internal docs.
- Try running a local model with node-llama-cpp.

## Source

- Issue on the web: https://nodeweekly.com/issues/509
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18bab0f796344859)
