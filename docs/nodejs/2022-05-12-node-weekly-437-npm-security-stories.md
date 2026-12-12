---
title: "Node Weekly #437: The one with the npm security stories"
source: "Node Weekly"
date: 2022-05-12
topic: nodejs
tags: [node-weekly, npm, supply-chain-security, wintercg, graphql]
link: "https://nodeweekly.com/issues/437"
gmail_thread: "180b8eb304f75c73"
---

## Summary

npm put enhanced 2FA into public beta and set mandatory enrolment for the top 500 package maintainers on May 31, while researchers traced a run of backdoored npm packages to a security intern testing dependency confusion. Cloudflare, Vercel, Shopify and Node and Deno contributors formed WinterCG to standardise Web APIs for server runtimes, Jest moved to the OpenJS Foundation, and GraphQL Yoga 2.0 and KafkaJS 2.0 shipped.

## Key takeaways

- Maintainers of the top 500 npm packages are enrolled in mandatory 2FA from May 31, 2022, with improved 2FA flows in beta.
- Attackers can buy a maintainer's expired email domain and reset their npm password, another reason to enable 2FA.
- WinterCG (Web-interoperable Runtimes Community Group) aims for common Web APIs across Node, Deno, Cloudflare Workers and similar runtimes.
- Jest joins the OpenJS Foundation; NodeConf EU runs October 3-5 in Ireland.
- A low-severity OpenSSL issue was judged not worth out-of-band Node releases; fixes go into regular releases.
- KafkaJS 2.0 is the first major in four years (migration guide available); GraphQL Yoga 2.0 follows the GraphQL over HTTP spec and runs on Node, Deno or serverless.

## Links

- [An Enhanced 2FA Experience for Your npm Account](https://github.blog/2022-05-10-enhanced-2fa-experience-for-your-npm-account/) — New 2FA features enter public beta, with top-500 maintainers enrolled on May 31. (summary from the issue)
- [A Community Group for Web-Interoperable JavaScript Runtimes](https://blog.cloudflare.com/introducing-the-wintercg/) — Introduces WinterCG to standardise Web APIs for non-browser JavaScript environments. (summary from the issue)
- [Ryan Dahl on JavaScript Containers](https://tinyclouds.org/javascript_containers) — Argues the JavaScript sandbox is a higher-level kind of Linux container that will matter more. (summary from the issue)
- [Mystery of Industry-Focused Backdoored npm Packages Solved](https://www.theregister.com/2022/05/12/npm-attacks-code-white-jfrog/) — Backdoored packages turned out to be a security firm intern's dependency confusion research. (summary from the issue)

### Quick bytes

- [NodeConf EU](https://www.nodeconfremote.com/) — Conference site; NodeConf EU runs October 3-5 in Ireland. (summary from the issue)
- [NodeConf EU 2022 call for speakers](https://sessionize.com/nodeconf-eu-2022) — Speaker submissions open until July 6. (summary from the issue)
- [Jest joins the OpenJS Foundation](https://engineering.fb.com/2022/05/11/open-source/jest-openjs-foundation/) — Meta moves the Jest testing framework to the OpenJS Foundation. (summary from the issue)
- [OpenSSL fixes in regular releases, May 2022](https://nodejs.org/en/blog/vulnerability/openssl-fixes-in-regular-releases-may2022/) — Explains why a low-severity OpenSSL issue won't trigger new Node releases right now. (summary from the issue)
- [Node.js 16 LTS is now available on Vercel](https://vercel.com/changelog/node-js-16-lts-is-now-available) — Vercel adds Node 16 LTS. (summary from the issue)
- [AWS Lambda Node 16 support comment](https://github.com/aws/aws-lambda-base-images/issues/14#issuecomment-1121436293) — AWS note that official Lambda support for Node 16 was coming soon. (summary from the issue)
- [npm packages and expired email domains](https://www.theregister.com/2022/05/10/security_npm_email/) — How buying expired domains enables package takeovers, and why 2FA matters. (summary from the issue)

### Articles

- [What's Involved in Running a Ransomware Attack in a Node Module](https://charliegerard.dev/blog/ransomware-script-node-module/) — A learning experiment showing how easily ransomware could be hidden in a Node module. (summary from the issue)
- [How We Employed The New ES Module Support in TypeScript](https://yonatankra.com/how-to-use-the-new-ecmascript-module-in-typescript/) — Using TypeScript's new ECMAScript module support. (summary from the issue)
- [How to Use the GitHub Pulls API to Manage Pull Requests](https://fusebit.io/blog/github-pulls-api-manage-prs/) — Managing pull requests programmatically with the GitHub Pulls API. (summary from the issue)
- [Managing OAuth 2.0 User Credentials in Your Node App](https://fusebit.io/blog/manage-oauth-user-creds/) — Handling OAuth 2.0 user tokens in a Node app. (summary from the issue)

### Code & Tools

- [GraphQL Yoga 2.0](https://www.the-guild.dev/blog/announcing-graphql-yoga-v2) — Lightweight, fully featured GraphQL server following the GraphQL over HTTP spec, for Node, Deno or serverless. (summary from the issue)
- [GraphQL Yoga on GitHub](https://github.com/dotansimha/graphql-yoga) — Source repository for GraphQL Yoga. (summary from the issue)
- [URL State Machine](https://github.com/anonrig/url-js) — Fast URL parser aiming to follow the WHATWG URL spec. (summary from the issue)
- [Agenda 4.3](https://github.com/agenda/agenda) — MongoDB-backed job scheduler with rate limiting, pause/resume and repeatable jobs. (summary from the issue)
- [nve 15.0](https://github.com/ehmicky/nve) — Runs files, commands or a REPL under one or more specific Node versions. (summary from the issue)
- [Kafka.js 2.0](https://github.com/tulios/kafkajs) — First major release in four years of the Kafka client, with a migration guide. (summary from the issue)
- [MongoDB Node.js Driver v4.6.0](https://github.com/mongodb/node-mongodb-native/releases/tag/v4.6.0) — Lets you set a custom type for the document in change events. (summary from the issue)
- [Hexo 6.2](https://github.com/hexojs/hexo) — New release of the Node blog framework. (summary from the issue)

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — Registry adds enhanced 2FA and mandatory 2FA for top-500 maintainers. · area: security
- [jest](https://www.npmjs.com/package/jest) — Test framework moving to the OpenJS Foundation. · area: testing
- [Node.js](https://nodejs.org/) — Runtime; Node 16 LTS arrives on Vercel, OpenSSL fixes go into regular releases. · area: runtime
- [typescript](https://www.npmjs.com/package/typescript) — Typed JavaScript with new ES module support. · area: build-tooling
- [graphql-yoga](https://github.com/dotansimha/graphql-yoga) — GraphQL server; 2.0 released. · area: web-frameworks
- [URL State Machine](https://github.com/anonrig/url-js) — Spec-compliant URL parser. · area: http-networking
- [agenda](https://github.com/agenda/agenda) — MongoDB-backed job scheduler; 4.3 released. · area: messaging-queues
- [nve](https://github.com/ehmicky/nve) — Runs commands under specific Node versions; 15.0. · area: cli-terminal
- [kafkajs](https://github.com/tulios/kafkajs) — Kafka client; 2.0 released. · area: messaging-queues
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official driver; 4.6.0 adds typed change events. · area: databases-orms
- [hexo](https://github.com/hexojs/hexo) — Blog framework; 6.2 released. · area: build-tooling

## Worth learning next

- Dependency confusion: how scoped and private package names get hijacked and how to prevent it.
- WinterCG and writing server code against Web-standard APIs that run on several runtimes.
- KafkaJS 1.x to 2.0 migration steps.

## Source

- Issue on the web: https://nodeweekly.com/issues/437
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/180b8eb304f75c73)
