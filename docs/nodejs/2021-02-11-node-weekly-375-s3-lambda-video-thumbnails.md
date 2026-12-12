---
title: "Node Weekly #375: S3 + Lambda + Node = Easy video thumbnailing"
source: "Node Weekly"
date: 2021-02-11
topic: nodejs
tags: [node-weekly, aws-lambda, supply-chain-security, kafka, graphql]
link: "https://nodeweekly.com/issues/375"
gmail_thread: "177923c26e780868"
---

## Summary

The lead tutorial generates video thumbnails in AWS Lambda with Node and FFmpeg whenever a video lands in S3. The issue also reports the dependency-confusion supply chain attack in which a researcher got npm, PyPI and RubyGems to install look-alike public versions of internal package names at over 35 companies, alongside LTS updates, a KafkaJS intro, PM2 cluster sizing and tools like SQL Formatter and Mercurius 7.

## Key takeaways

- Dependency confusion: if an internal package name also exists on the public registry with a higher version, package managers may install the public one; use scopes and registry pinning.
- Node 14.15.5, 12.20.2 and 10.23.3 update npm to 6.14.11 and backport a security fix.
- npm v7 changed the lockfile format (lockfileVersion 2), which is worth understanding before upgrading CI.
- KafkaJS is a pure-JS Kafka client; the Confluent intro builds a Slack bot that reports npm package updates.
- Running more PM2 cluster workers than CPU cores does not automatically help; measure to size clusters.
- Mercurius 7 builds GraphQL servers and gateways on Fastify.

## Links

- [How to Generate Thumbnails using AWS Lambda from Videos Uploaded to S3](https://www.norrapscm.com/posts/2021-02-08-generate-thumbnails-in-lambda-from-s3-with-ffmpeg/) — Uses Node and FFmpeg in Lambda to create thumbnails from S3 video uploads and write them back to S3 (summary from the issue)
- [systeminformation: A System Information Library for Node](https://github.com/sebhildebrandt/systeminformation) — Lets a Node program query hardware and OS details such as CPU, USB, printers, Bluetooth and audio (summary from the issue)

### Node.js project

- [Node v14.15.5, v12.20.2 and v10.23.3 (LTS) Released](https://nodejs.org/en/blog/release/v14.15.5/) — LTS release notes updating npm to 6.14.11 and backporting a security fix (summary from the issue)
- [Node v12.20.2](https://nodejs.org/en/blog/release/v12.20.2/) — The matching fixes for the v12 line (summary from the issue)
- [Node v10.23.3](https://nodejs.org/en/blog/release/v10.23.3/) — The matching fixes for the v10 line (summary from the issue)
- [How a Researcher Hacked Over 35 Tech Firms in Novel Supply Chain Attack](https://www.bleepingcomputer.com/news/security/researcher-hacks-over-35-tech-firms-in-novel-supply-chain-attack/) — Reports how publishing internal-only package names to public registries led npm, PyPI and RubyGems clients to download the counterfeits (summary from the issue)

### Quick bits

- [Node.js 2021 community survey](https://nodejs.medium.com/have-20-minutes-take-the-node-js-2021-user-survey-b4a9ee7eb878) — Reminder that the Node.js user survey closes on February 15 (summary from the issue)

### Tutorials and stories

- [Catching Up with the Package Lockfile Changes in npm v7](https://nitayneeman.com/posts/catching-up-with-package-lockfile-changes-in-npm-v7/) — Nitay Neeman explains what the npm v7 lockfile changes mean in practice (summary from the issue)
- [An Intro to KafkaJS: A Modern Kafka Client for Node](https://www.confluent.io/blog/getting-started-with-kafkajs/) — Tommy Brunn's beginner tutorial builds a Slack bot that reports npm package updates via KafkaJS (summary from the issue)
- [How to Create a Custom GitHub Action with Node](https://spacejelly.dev/posts/how-to-create-a-custom-github-action-with-node-javascript/) — Colby Fayock builds a GitHub Action that thanks contributors on new pull requests (summary from the issue)
- [Right Sizing PM2 Clusters](https://vadosware.io/post/right-sizing-pm2-clusters/) — Victor Adossi experiments with how many PM2 cluster workers to run for a Node app (summary from the issue)

### Code and tools

- [SQL Formatter: A Pretty Printer for SQL Queries](https://github.com/zeroturnaround/sql-formatter) — A library and CLI that pretty-prints SQL in many dialects, with an online demo (summary from the issue)
- [Purest 4.0: A REST API Client Library](https://github.com/simov/purest) — Major release of a long-lived REST client with a fluent API (summary from the issue)
- [capture-website 1.3: Capture Screenshots of Websites](https://github.com/sindresorhus/capture-website) — A Puppeteer wrapper for website screenshots from Node or the CLI; 1.3 adds an `inset` option (summary from the issue)
- [allserver: Multi-Protocol Simple RPC Server and Client](https://www.npmjs.com/package/allserver) — RPC library sharing client and server code across HTTP, gRPC, GraphQL, WebSockets and more (summary from the issue)
- [saml2-js 2.1.0: Security Assertion Markup Language (SAML) Made Easier](https://github.com/Clever/saml2#readme) — Wraps the SAML protocol in a simpler interface for SSO (summary from the issue)
- [Mercurius 7.0: Implement GraphQL Servers and Gateways with Fastify](https://github.com/mercurius-js/mercurius) — Library for GraphQL servers and gateways on Fastify (summary from the issue)
- [Marked 2.0: A Fast Markdown Parser and Compiler](https://github.com/markedjs/marked) — Markdown parser and compiler for browser or server (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 14.15.5, 12.20.2 and 10.23.3 LTS updates with npm 6.14.11 and a security backport. · area: runtime
- [systeminformation](https://github.com/sebhildebrandt/systeminformation) — System and hardware information library. · area: utilities
- [npm](https://www.npmjs.com/package/npm) — Package manager; v7 lockfile changes explained. · area: build-tooling
- [kafkajs](https://www.npmjs.com/package/kafkajs) — Modern Kafka client for Node. · area: messaging-queues
- [pm2](https://www.npmjs.com/package/pm2) — Process manager with cluster mode. · area: devops-infra
- [sql-formatter](https://github.com/zeroturnaround/sql-formatter) — SQL pretty printer library and CLI. · area: databases-orms
- [purest](https://github.com/simov/purest) — REST API client; 4.0 released. · area: http-networking
- [capture-website](https://github.com/sindresorhus/capture-website) — Website screenshots via Puppeteer; 1.3 adds inset. · area: utilities
- [allserver](https://www.npmjs.com/package/allserver) — Multi-protocol RPC server and client. · area: http-networking
- [saml2-js](https://github.com/Clever/saml2#readme) — SAML SSO made simpler; 2.1.0 released. · area: security
- [mercurius](https://github.com/mercurius-js/mercurius) — GraphQL server and gateway for Fastify; 7.0 released. · area: web-frameworks
- [marked](https://github.com/markedjs/marked) — Markdown parser and compiler; 2.0 released. · area: utilities

## Worth learning next

- Protect internal npm packages from dependency confusion with scopes, `.npmrc` registry mapping and lockfile review.
- KafkaJS consumer groups and offset handling in a Node service.
- Event-driven media processing with S3 triggers, Lambda and FFmpeg layers.

## Source

- Issue on the web: https://nodeweekly.com/issues/375
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/177923c26e780868)
