---
title: "Node Weekly #507: Taking Node to the JVM"
source: "Node Weekly"
date: 2023-10-24
topic: nodejs
tags: [node-weekly, java-interop, yarn, release-lines, npm-scripts, image-processing]
link: "https://nodeweekly.com/issues/507"
gmail_thread: "18b62659400f011a"
---

## Summary

Javet 3.0 lets Java apps embed V8 or a full Node.js runtime, and Yarn 4.0 adds a hardened security mode, a better constraints engine and pnpm-like speed. The issue reminds readers that Node 21 is an unstable Current line not meant for everyone, notes a Windows vulnerability discussed by the TSC, and covers tools such as in-process image background removal, Google's Wireit for smarter npm scripts, and an npm-publish GitHub Action.

## Key takeaways

- Javet 3.0 embeds V8 or a full Node runtime (Node 20, V8 11) inside JVM applications.
- Yarn 4.0 adds a hardened mode for security, an improved constraints engine and performance close to pnpm.
- Node 21 is a Current release; production apps should generally stay on LTS lines.
- Wireit adds caching, parallel runs and watch mode to npm and Yarn scripts.
- background-removal-js removes image backgrounds locally in Node or the browser with a 42 MB to 168 MB model (GPL licensed).
- MongoDB Node driver 6.2.0 adds coloured, syntax-highlighted BSON output.

## Links

- [Javet 3.0](https://www.caoccao.com/Javet/) — Embed V8 interpreters or full Node.js runtimes in Java apps, now supporting Node 20 and V8 11 (summary from the issue)
- [Yarn 4.0 Released](https://yarnpkg.com/blog/release/4.0) — Yarn 4 adds a hardened mode, a better constraints engine and faster installs (summary from the issue)
- [Node.js releases: LTS vs Current](https://nodejs.dev/en/about/releases/) — The Releases page explaining how Current and LTS lines relate, as a reminder that Node 21 is not for everyone yet (summary from the issue)

### Node.js project in brief

- [Node.js TSC meeting](https://www.youtube.com/watch?v=dYEq-RB1tME) — TSC meeting recording that discusses the risk of a serious unpatchable Windows vulnerability, around the 35-minute mark (summary from the issue)
- [A Node.js mascot idea](https://twitter.com/Ang_ngl/status/1716108679257145365) — A mascot concept the editor likes, with the contest still open (summary from the issue)
- [Sponsor Yagiz Nizipli](https://github.com/sponsors/anonrig) — GitHub Sponsors page for the Ada URL parser author and Node performance contributor (summary from the issue)
- [Hashnode headless mode](https://hashnode.com/headless) — Write on Hashnode and render the posts in your own front end (summary from the issue)
- [Backroad](https://backroad.sudomakes.art/) — Early Node take on Python's Streamlit where you write the backend and the framework builds most of the UI (summary from the issue)

### Articles

- [Adding Search to an Eleventy Site Without Client-Side JS](https://www.philiprenich.com/blog/adding-search-to-an-eleventy-site-without-client-side-javascript/) — Philip Renich adds search to an 11ty static site with no client-side JavaScript (summary from the issue)
- [ES Module Imports in Node.js and the Browser](https://eli.thegreenplace.net/2023/es-module-imports-in-nodejs-and-the-browser/) — Eli Bendersky's short recap of basic ES module setup in both environments (summary from the issue)

### Code and tools

- [background-removal-js](https://github.com/imgly/background-removal-js) — Removes image backgrounds in Node or the browser without a third-party service (summary from the issue)
- [Background removal live demo](https://img.ly/showcases/cesdk/background-removal/web) — Try the background removal model in the browser (summary from the issue)
- [Wireit](https://github.com/google/wireit) — Makes npm and Yarn scripts smarter with caching, parallelism and watch mode (summary from the issue)
- [Wireit VS Code extension](https://marketplace.visualstudio.com/items?itemName=google.wireit) — Editor support for Wireit configuration (summary from the issue)
- [npm-publish](https://github.com/JS-DevTools/npm-publish) — GitHub Action that publishes to npm when the version changes; 3.0 runs on Node 20 (summary from the issue)
- [MongoDB Node.js driver v6.2.0](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.2.0) — Small release adding colour and syntax highlighting to printed BSON (summary from the issue)
- [Serverless Offline](https://github.com/dherault/serverless-offline) — Local emulation of AWS Lambda and API Gateway for the Serverless Framework; 8.5 released (summary from the issue)
- [SQS Consumer](https://github.com/bbc/sqs-consumer) — Build SQS apps with less boilerplate; 7.4 released (summary from the issue)
- [Mercurius](https://github.com/mercurius-js/mercurius) — GraphQL servers and gateways on Fastify; 13.2 released (summary from the issue)
- [Necord](https://necord.org/) — Discord bot framework on NestJS; 6.2 released (summary from the issue)
- [express-rate-limit](https://github.com/express-rate-limit/express-rate-limit) — Basic rate-limiting middleware; 7.1.2 released (summary from the issue)
- [WhatsApp Bot](https://github.com/clytage/whatsapp-bot) — Ready-to-run WhatsApp bot; 2.0 released (summary from the issue)
- [http-fake-backend](https://github.com/micromata/http-fake-backend) — Fake backend built from JSON files; 5.0 supports Node 18 but the project is archived (summary from the issue)
- [OpenAI API client](https://github.com/openai/openai-node) — Official OpenAI Node library; 4.13.0 released (summary from the issue)

## Packages and tools

- [Javet](https://www.caoccao.com/Javet/) — Embeds V8 and Node.js in Java; 3.0 released. · area: runtime
- [yarn](https://yarnpkg.com/blog/release/4.0) — Package manager; 4.0 adds hardened mode and constraints. · area: build-tooling
- [Node.js](https://nodejs.dev/en/about/releases/) — Runtime; 21 is Current, 20 heading to LTS. · area: runtime
- [backroad](https://github.com/sudomakes/backroad) — Streamlit-like app framework for Node. · area: web-frameworks
- [@11ty/eleventy](https://www.npmjs.com/package/@11ty/eleventy) — Static site generator used for server-side search. · area: frontend-ui
- [@imgly/background-removal](https://github.com/imgly/background-removal-js) — Local image background removal. · area: ai-llm
- [wireit](https://github.com/google/wireit) — Smarter npm scripts. · area: build-tooling
- [npm-publish](https://github.com/JS-DevTools/npm-publish) — GitHub Action for npm publishing; 3.0 released. · area: devops-infra
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 6.2 released. · area: databases-orms
- [serverless-offline](https://github.com/dherault/serverless-offline) — Local Lambda emulation; 8.5 released. · area: devops-infra
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — SQS consumer helper; 7.4 released. · area: messaging-queues
- [mercurius](https://github.com/mercurius-js/mercurius) — Fastify GraphQL adapter; 13.2 released. · area: web-frameworks
- [necord](https://necord.org/) — Discord bots on NestJS; 6.2 released. · area: web-frameworks
- [express-rate-limit](https://github.com/express-rate-limit/express-rate-limit) — Rate limiting; 7.1.2 released. · area: security
- [whatsapp-bot](https://github.com/clytage/whatsapp-bot) — WhatsApp bot; 2.0 released. · area: utilities
- [http-fake-backend](https://github.com/micromata/http-fake-backend) — JSON-based fake backend; 5.0 released. · area: testing
- [openai](https://github.com/openai/openai-node) — OpenAI SDK; 4.13.0 released. · area: ai-llm

## Worth learning next

- Try Yarn 4's hardened mode on a repo that accepts outside pull requests.
- Add Wireit caching to a slow multi-step npm build.
- Review the Node release schedule to set a policy for when to adopt new majors.

## Source

- Issue on the web: https://nodeweekly.com/issues/507
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18b62659400f011a)
