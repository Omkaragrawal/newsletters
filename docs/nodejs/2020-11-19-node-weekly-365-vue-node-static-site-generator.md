---
title: "Node Weekly #365: Using Vue.js as a Node.js static site generator"
source: "Node Weekly"
date: 2020-11-19
topic: nodejs
tags: [node-weekly, es-modules, security-releases, native-addons, electron]
link: "https://nodeweekly.com/issues/365"
gmail_thread: "175e18be46b03165"
---

## Summary

Myles Borins jokes that Node is "ESM country now" as ES module support is set to be marked stable and the modules team winds down regular meetings. November security releases (12.19.1, 14.15.1, 15.2.1) fix a high-severity DNS-driven DoS, and a Node.js post argues that stable N-API makes 2020 the time to learn native add-ons. Also covered: ApostropheCMS 3 alpha, Electron 11 with experimental Apple Silicon support, Vue as a static site generator, Oso authorization and tools such as cote, jose and http-status.

## Key takeaways

- ES modules in Node were about to be marked stable; CommonJS keeps working.
- Upgrade to 12.19.1, 14.15.1 or 15.2.1 to fix a high-severity DoS reachable through attacker-chosen DNS requests.
- All LTS lines support N-API 3 or higher, so native add-ons can target a stable ABI.
- Electron 11 moves to Chromium 87 and starts arm64 macOS support.
- jose implements JWS, JWT, JWE, JWK and JWA for Node and browsers.
- Oso embeds authorization policies in app code, including serverless Node apps.

## Links

- [Stand Aside CommonJS, Node.js is ESM Country Now](https://twitter.com/MylesBorins/status/1329163754639155201) — Myles Borins on ESM support heading to stable and the modules team stepping back. (summary from the issue)
- [Node.js November 2020 Security Releases](https://nodejs.org/en/blog/vulnerability/november-2020-security-releases/) — Details of the DNS-driven DoS fix in 12.19.1, 14.15.1 and 15.2.1. (summary from the issue)
- [Building Modern Native Addons for Node in 2020](https://nodejs.medium.com/building-modern-native-add-ons-for-node-js-in-2020-cd3992c68e0) — Why stable N-API makes this a good time to learn native add-ons. (summary from the issue)
- [Announcing the Alpha of ApostropheCMS 3.0](https://apostrophecms.com/blog/announcing-apostrophe-3-alpha) — A modernised back end, more modularity and a Vue-based admin UI with a new rich text editor. (summary from the issue)
- [Electron 11 Released with Experimental Apple Silicon Support](https://www.electronjs.org/releases/stable#11.0.0) — Electron 11 with Chromium 87 and first steps toward arm64 macOS. (summary from the issue)

### Tutorials

- [Use a Docker Container as a Development Environment with VS Code](https://docs.microsoft.com/en-us/learn/modules/use-docker-container-dev-env-vs-code/) — Microsoft Learn module for container-based development from VS Code. (summary from the issue)
- [Using Vue as a Node.js Static Site Generator](http://thecodebarbarian.com/using-vue-as-a-node-js-static-site-generator.html) — Vue as a simple build tool for static sites with HTML templates. (summary from the issue)
- [Reusable Development Containers with Docker Compose and Dip](https://evilmartians.com/chronicles/reusable-development-containers-with-docker-compose-and-dip) — Evil Martians use Dip to start Docker Compose dev environments quickly, with Node examples. (summary from the issue)
- [Capturing User Emails in Google Sheets for PrimaryCast](https://medium.com/graphicacy/capturing-user-emails-in-google-sheets-for-primarycast-b3eaf7a38979) — A Lambda function in Node pushing sign-up emails into a Google Sheet. (summary from the issue)
- [Adding Authorization to a Serverless Node App with Oso](https://www.osohq.com/post/add-authorization-to-a-serverless-nodejs-app) — Embedding the Oso policy engine in a serverless app. (summary from the issue)

### Code and Tools

- [Cote 1.0.1](https://github.com/dashersw/cote) — Zero-configuration microservices without extra infrastructure like Nginx or Redis. (summary from the issue)
- [jose](https://github.com/panva/jose) — Universal implementation of the JSON Web family of specs. (summary from the issue)
- [node-libcurl 2.3](https://github.com/JCMais/node-libcurl) — New release of the libcurl bindings for Node. (summary from the issue)
- [http-status](https://github.com/adaltas/node-http-status) — Named constants for HTTP status codes. (summary from the issue)
- [npm v7.0.11 Released](https://blog.npmjs.org/post/634699600731815936/release-v7011) — Another npm 7 patch release. (summary from the issue)
- [A DynamoDB Data Mapper for Node](https://github.com/baseprime/dynamodb) — Data mapper for working with DynamoDB. (summary from the issue)

### Jobs callout

- [Node.js job openings thread](https://twitter.com/nodejs/status/1326913047378669569) — The Node.js account's call for job openings drew over 50 replies. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; security releases 12.19.1, 14.15.1 and 15.2.1. · area: runtime
- [node-addon-api](https://www.npmjs.com/package/node-addon-api) — C++ wrapper for N-API used to build native add-ons. · area: build-tooling
- [apostrophe](https://www.npmjs.com/package/apostrophe) — Node CMS; 3.0 alpha. · area: web-frameworks
- [electron](https://www.electronjs.org/releases/stable) — Desktop framework; 11 adds experimental Apple Silicon support. · area: frontend-ui
- [vue](https://www.npmjs.com/package/vue) — UI framework used as a static site generator. · area: frontend-ui
- [dip](https://evilmartians.com/chronicles/reusable-development-containers-with-docker-compose-and-dip) — Docker Compose dev environment wrapper. · area: devops-infra
- [oso](https://www.osohq.com/post/add-authorization-to-a-serverless-nodejs-app) — Authorization policy engine with a Node library. · area: security
- [cote](https://github.com/dashersw/cote) — Zero-config microservices; 1.0.1. · area: messaging-queues
- [jose](https://github.com/panva/jose) — JOSE and JWT library. · area: security
- [node-libcurl](https://github.com/JCMais/node-libcurl) — libcurl bindings; 2.3.0. · area: http-networking
- [http-status](https://github.com/adaltas/node-http-status) — HTTP status code constants. · area: utilities
- [npm](https://www.npmjs.com/package/npm) — Package manager; 7.0.11. · area: build-tooling
- [dynamodb](https://github.com/baseprime/dynamodb) — DynamoDB data mapper. · area: databases-orms

## Worth learning next

- Migrating a CommonJS codebase to ESM, including dual packages.
- Writing a small native add-on with node-addon-api.

## Source

- Issue on the web: https://nodeweekly.com/issues/365
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/175e18be46b03165)
