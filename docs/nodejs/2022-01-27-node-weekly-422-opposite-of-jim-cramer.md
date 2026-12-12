---
title: "Node Weekly #422: Doing the opposite of Jim Cramer with Node"
source: "Node Weekly"
date: 2022-01-27
topic: nodejs
tags: [node-weekly, npm, electron, cli-tools, serverless]
link: "https://nodeweekly.com/issues/422"
gmail_thread: "17e9cebb4dc69a54"
---

## Summary

A mixed issue led by Trilium Notes, a Node-built knowledge base app, and a Wordle-style SMS game on Twilio Serverless, with the Node team polling whether to deprecate the multipleResolves process event. Articles include a beginner's npm series, extracting secrets from Electron apps, and image processing with Sharp, and the tools section covers Gluegun, PureORM, fdir, Oclif and hyperid.

## Key takeaways

- The Node team asked users whether process.on('multipleResolves') can be deprecated; it was rarely useful and is on the way out.
- TypeScript 4.6 entered beta, and Electron passed 100,000 GitHub stars.
- Secrets bundled into an Electron app are easy to pull out of the package, so keep API keys on a server.
- Sharp handles resizing, rotating and other image processing in Node with little code.
- PureORM lets you write plain SQL and get back nested business objects instead of using a query builder.
- hyperid and fdir are small, fast picks for unique IDs and directory crawling.

## Links

- [Trilium Notes: A Knowledge Base App Built with Node](https://github.com/zadam/trilium) — Hierarchical note-taking app built on Express, mostly used as an Electron desktop app. (summary from the issue)
- [Building a Wordle-Like SMS Game with Twilio Serverless](https://www.twilio.com/blog/build-wordle-like-sms-game-serverless) — Tutorial for an SMS Wordle built with Twilio Functions, the Serverless Toolkit and Node. (summary from the issue)
- [Can process.on('multipleResolves') Be Deprecated?](https://twitter.com/i/web/status/1486045217635643396) — Node team poll on whether anyone relies on the multipleResolves promise event. (summary from the issue)

### In brief

- [Developer uses Node to buy stocks doing the opposite of Jim Cramer](https://www.youtube.com/watch?v=BrcugNqRwUs) — Video of a Node trading bot that takes the reverse position of a TV pundit's picks. (summary from the issue)
- [Announcing TypeScript 4.6 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-4-6-beta/) — Microsoft's beta announcement for TypeScript 4.6. (summary from the issue)
- [Electron](https://www.electronjs.org/) — Electron's site, noted as the project passed 100,000 GitHub stars. (summary from the issue)
- [Electron 100k stars celebration](https://twitter.com/electronjs/status/1486134826272890885) — Electron's post marking the milestone. (summary from the issue)
- [State of JS Survey](https://stateofjs.com/) — The annual JavaScript ecosystem survey, open for responses again. (summary from the issue)

### Articles

- [A Complete Beginner's Guide to npm](https://css-tricks.com/a-complete-beginners-guide-to-npm/) — Nine-part CSS-Tricks series that teaches npm from the ground up. (summary from the issue)
- [Using Node.js from Google Sheets (with Fusebit)](https://fusebit.io/blog/run-nodejs-from-google-sheets/) — Shows how to run Node code from a spreadsheet, relying on the commercial Fusebit platform. (summary from the issue)
- [How to Extract Secrets from an Electron App](https://www.staszewski.me/how-to-extract-secrets-from-unsafe-electron-app/) — Demonstrates how easily secrets can be pulled from a packaged Electron app. (summary from the issue)
- [Awesome Node-RED](https://github.com/naimo84/awesome-nodered) — Curated list of resources for the low-code, event-driven Node-RED tool. (summary from the issue)
- [How To Process Images in Node.js with Sharp](https://www.digitalocean.com/community/tutorials/how-to-process-images-in-node-js-with-sharp) — DigitalOcean tutorial on resizing, rotating and transforming images with Sharp. (summary from the issue)

### Code & Tools

- [Gluegun 5.0](https://github.com/infinitered/gluegun) — Toolkit for building Node CLIs with templating, subcommands and argument parsing. (summary from the issue)
- [PureORM 3.0](https://github.com/craigmichaelmartin/pure-orm) — SQL toolkit where you write native SQL and receive nested business objects. (summary from the issue)
- [Serverless Boilerplate with Express and TypeScript](https://github.com/ixartz/Serverless-Boilerplate-Express-TypeScript) — Starter combining the Serverless Framework, Express, TypeScript, Prettier and Husky. (summary from the issue)
- [fdir 5.2](https://github.com/thecodrr/fdir) — High-performance directory crawler with async and sync modes. (summary from the issue)
- [Phoenix](https://github.com/kasper/phoenix) — macOS window and app manager scripted in JavaScript. (summary from the issue)
- [Oclif 2.3](https://oclif.io/) — Heroku's open CLI framework, grown from its own tooling. (summary from the issue)
- [Oclif on GitHub](https://github.com/oclif/oclif) — Source repository for Oclif. (summary from the issue)
- [Hazelcast IMDG Node.js Client](https://github.com/hazelcast/hazelcast-nodejs-client) — Node client for the Hazelcast in-memory data grid. (summary from the issue)
- [hyperid](https://github.com/mcollina/hyperid) — Fast unique ID generator with published benchmarks. (summary from the issue)

## Packages and tools

- [Trilium Notes](https://github.com/zadam/trilium) — Hierarchical knowledge base app built on Express and Electron. · area: utilities
- [typescript](https://www.npmjs.com/package/typescript) — Typed JavaScript; 4.6 in beta. · area: build-tooling
- [Electron](https://www.electronjs.org/) — Desktop app framework; passed 100k GitHub stars. · area: frontend-ui
- [npm](https://www.npmjs.com/package/npm) — Node package manager, covered in a beginner's series. · area: build-tooling
- [Fusebit](https://fusebit.io/) — Commercial integration platform used to run Node from Google Sheets. · area: devops-infra
- [node-red](https://www.npmjs.com/package/node-red) — Low-code event-driven programming tool. · area: utilities
- [sharp](https://www.npmjs.com/package/sharp) — High-performance image processing library. · area: utilities
- [gluegun](https://github.com/infinitered/gluegun) — CLI-building toolkit; 5.0 released. · area: cli-terminal
- [pure-orm](https://github.com/craigmichaelmartin/pure-orm) — Native-SQL toolkit returning business objects; 3.0 released. · area: databases-orms
- [serverless](https://www.npmjs.com/package/serverless) — Framework for deploying serverless functions, used in the boilerplate. · area: devops-infra
- [Husky](https://www.npmjs.com/package/husky) — Git hooks manager included in the serverless boilerplate. · area: build-tooling
- [Prettier](https://www.npmjs.com/package/prettier) — Code formatter included in the serverless boilerplate. · area: build-tooling
- [fdir](https://github.com/thecodrr/fdir) — Fast directory crawler; 5.2 released. · area: utilities
- [Phoenix](https://github.com/kasper/phoenix) — JavaScript-scriptable macOS window manager. · area: utilities
- [oclif](https://github.com/oclif/oclif) — CLI framework from Heroku; 2.3 released. · area: cli-terminal
- [hazelcast-client](https://github.com/hazelcast/hazelcast-nodejs-client) — Node client for the Hazelcast in-memory data grid. · area: databases-orms
- [hyperid](https://github.com/mcollina/hyperid) — Fast unique ID generator. · area: utilities

## Worth learning next

- Why secrets must never ship inside a desktop or front-end bundle, and how to proxy API calls instead.
- Choosing a CLI framework: Gluegun vs Oclif vs Commander.
- Image pipelines with Sharp for thumbnails and format conversion.

## Source

- Issue on the web: https://nodeweekly.com/issues/422
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17e9cebb4dc69a54)
