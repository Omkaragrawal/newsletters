---
title: "Node Weekly #395: A little look back.."
source: "Node Weekly"
date: 2021-07-01
topic: nodejs
tags: [node-weekly, security-releases, dependencies, worker-threads, orms]
link: "https://nodeweekly.com/issues/395"
gmail_thread: "17a630a771cc7fa4"
---

## Summary

This issue leads with the July 2021 Node.js security releases for the 12, 14 and 16 lines, Google's experimental deps.dev dependency explorer and the launch of GitHub Copilot. Its second half is a recap of the most popular items from the first half of 2021, from ORM roundups and an Express-to-Fastify migration guide to Docker best practices and how Node processes die.

## Key takeaways

- Node.js 12.22.2, 14.17.2 and 16.4.1 shipped as security releases; the one high-severity fix applied only to the 12.x line, so upgrade 12.x first.
- deps.dev from Google maps dependency graphs of GitHub and npm packages, which is handy for checking what a package pulls in.
- When building POST bodies, use URLSearchParams or FormData rather than string concatenation, as Jake Archibald shows after a weak Copilot suggestion.
- Piscina gives a managed pool of worker threads, a simple way to move CPU-heavy work off the event loop.
- Malibu is a zero-dependency, ESM-first CSRF middleware that works with Express and tinyhttp.
- Popular reads of the half-year: nine JS/TS ORMs compared, moving from Express to Fastify, ten Docker rules for Node images, and clean process shutdown.

## Links

### News and articles

- [July 2021 Security Releases](https://nodejs.org/en/blog/vulnerability/july-2021-security-releases/) — Node.js announcement of 12.22.2, 14.17.2 and 16.4.1, fixing one high-severity issue in 12.x and several medium-severity ones. (summary from the issue)
- [Node.js 12.22.2 release](https://nodejs.org/en/blog/release/v12.22.2/) — Release notes for the 12.x security update. (summary from the issue)
- [Node.js 14.17.2 release](https://nodejs.org/en/blog/release/v14.17.2/) — Release notes for the 14.x security update. (summary from the issue)
- [Node.js 16.4.1 release](https://nodejs.org/en/blog/release/v16.4.1/) — Release notes for the 16.x security update. (summary from the issue)
- [Google's New Tool for Understanding Your Dependencies](https://deps.dev/) — deps.dev, an experimental Google service that maps the dependency graphs of GitHub and npm packages. (summary from the issue)
- [GitHub Copilot: An AI 'Pair Programmer'](https://copilot.github.com/) — GitHub's VS Code extension, built with OpenAI, that suggests code as you type. (summary from the issue)
- [Encoding Data for POST Requests Properly](https://jakearchibald.com/2021/encoding-data-for-post-requests/) — Jake Archibald explains how to build request bodies safely with URLSearchParams and FormData, prompted by a poor Copilot example. (summary from the issue)
- [Deploying a Serverless API to AWS with Claudia.js](https://blog.logrocket.com/deploying-a-serverless-api-to-aws-with-claudia-js/) — Tutorial on using Claudia.js to push an Express-style API to AWS Lambda. (summary from the issue)
- [Migrating From Capybara to Puppeteer](https://eng.wealthfront.com/2021/06/25/migrating-from-capybara-to-puppeteer/) — Wealthfront describes why and how it moved its end-to-end tests from Selenium-based Capybara to Puppeteer. (summary from the issue)

### Code and tools

- [A Code Generator for Making HTTP Requests](https://www.labnol.org/apps/urlfetch.html) — Web tool that produces request code for Axios in Node, curl, browser fetch or Google Apps Script. (summary from the issue)
- [Malibu: Framework-Agnostic CSRF Middleware](https://github.com/tinyhttp/malibu) — Zero-dependency, ESM-first CSRF middleware with TypeScript types for Express and tinyhttp. (summary from the issue)
- [capture-website 2.0](https://github.com/sindresorhus/capture-website) — A Puppeteer wrapper for taking website screenshots from Node or the command line. (summary from the issue)
- [Piscina: A Fast Worker Thread Pool Implementation](https://github.com/piscinajs/piscina) — A pool that tracks and caps the number of Node worker threads. (summary from the issue)
- [XO: An Opinionated but Configurable ESLint Wrapper](https://github.com/xojs/xo) — An ESLint wrapper with strong defaults that can still be configured. (summary from the issue)
- [Ora: An Elegant Terminal Spinner](https://github.com/sindresorhus/ora) — A small spinner library for command-line tools. (summary from the issue)

### The most popular items of 2021, so far

- [Nine JavaScript and TypeScript ORMs for 2021](https://www.sitepoint.com/javascript-typescript-orms/) — Roundup with code examples of nine data libraries including Knex.js, Mongoose, TypeORM, Waterline and Bookshelf. (summary from the issue)
- [How to Migrate Your App from Express to Fastify](https://www.sitepoint.com/express-to-fastify-migrate/) — Walkthrough of moving an existing Node app from Express to Fastify. (summary from the issue)
- [10 Best Practices to Containerize Node Web Applications with Docker](https://snyk.io/blog/10-best-practices-to-containerize-nodejs-web-applications-with-docker/) — Liran Tal and Yoni Goldberg's rules for building small, secure Node Docker images. (summary from the issue)
- [An Interview with Ryan Dahl](https://evrone.com/ryan-dahl-interview) — Interview with Node and Deno's creator about Deno's challenges, Rust and Vim. (summary from the issue)
- [The Death of a Node.js Process](https://thomashunter.name/posts/2021-03-08-the-death-of-a-nodejs-process) — Thomas Hunter II on how Node processes terminate and how to shut down cleanly. (summary from the issue)
- [A Simple Start to ES Modules in Node.js](https://kentcdodds.com/blog/super-simple-start-to-es-modules-in-node-js) — Kent C. Dodds gives a minimal example for developers new to ES modules in Node. (summary from the issue)
- [Tauri](https://tauri.studio/en/) — A Rust-based framework for building desktop apps for Linux, macOS and Windows with a web frontend. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — JavaScript runtime; 12.22.2, 14.17.2 and 16.4.1 are security releases. · area: runtime
- [deps.dev](https://deps.dev/) — Google's experimental explorer for package dependency graphs. · area: security
- [GitHub Copilot](https://copilot.github.com/) — AI code suggestion extension for VS Code. · area: ai-llm
- [claudia](https://www.npmjs.com/package/claudia) — Claudia.js, deploys Node projects to AWS Lambda and API Gateway. · area: devops-infra
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome automation, used for end-to-end tests. · area: testing
- [urlfetch code generator](https://www.labnol.org/apps/urlfetch.html) — Generates HTTP request code for several clients. · area: http-networking
- [malibu](https://github.com/tinyhttp/malibu) — Framework-agnostic CSRF middleware. · area: security
- [capture-website](https://github.com/sindresorhus/capture-website) — Website screenshots from Node or the CLI; version 2.0. · area: utilities
- [piscina](https://github.com/piscinajs/piscina) — Worker thread pool for Node. · area: runtime
- [xo](https://github.com/xojs/xo) — Opinionated ESLint wrapper. · area: build-tooling
- [ora](https://github.com/sindresorhus/ora) — Terminal spinner. · area: cli-terminal
- [knex](https://www.npmjs.com/package/knex) — SQL query builder. · area: databases-orms
- [mongoose](https://www.npmjs.com/package/mongoose) — MongoDB object modelling. · area: databases-orms
- [typeorm](https://www.npmjs.com/package/typeorm) — TypeScript ORM. · area: databases-orms
- [waterline](https://www.npmjs.com/package/waterline) — Adapter-based ORM from Sails. · area: databases-orms
- [bookshelf](https://www.npmjs.com/package/bookshelf) — ORM built on Knex. · area: databases-orms
- [express](https://www.npmjs.com/package/express) — Web framework. · area: web-frameworks
- [fastify](https://www.npmjs.com/package/fastify) — Fast web framework, the target of the migration guide. · area: web-frameworks
- [Tauri](https://tauri.studio/en/) — Rust framework for desktop apps with web frontends. · area: frontend-ui

## Worth learning next

- Worker threads and pooling with Piscina for CPU-bound work.
- Graceful shutdown handling for Node services in containers.
- Using deps.dev to review transitive dependencies before adding a package.

## Source

- Issue on the web: https://nodeweekly.com/issues/395
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17a630a771cc7fa4)
