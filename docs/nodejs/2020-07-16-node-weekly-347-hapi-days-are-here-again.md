---
title: "Node Weekly #347: Hapi days are here again.."
source: "Node Weekly"
date: 2020-07-16
topic: nodejs
tags: [node-weekly, hapi, job-scheduling, cli-tools, databases]
link: "https://nodeweekly.com/issues/347"
gmail_thread: "17358da4e73693f8"
---

## Summary

A quiet summer week whose main news is that Hapi will carry on under new governance rather than winding down. The issue leads with Bree, a job scheduler with worker threads and cron support, plus tutorials on tiny Tauri desktop apps and production Node on Ubuntu 20.04. The tools section is busy: wait-on, node-libcurl 2.2, a RabbitMQ client, xmlbuilder2 and node-pg-migrate.

## Key takeaways

- Hapi is not shutting down after all: it is moving to a new governance model to keep development going.
- Bree runs scheduled jobs in worker threads and accepts cron expressions and human-friendly intervals.
- Tauri builds small cross-platform desktop apps with a Rust core and web front-end, as a lighter alternative to Electron.
- wait-on blocks until ports, files or sockets are ready, which is handy in CI and docker-compose start-up scripts.
- node-pg-migrate manages Postgres schema migrations from Node.

## Links

- [Bree: A Powerful Node Job Scheduler with Workers and Cron Support](https://jobscheduler.net/) — Homepage of Bree, a scheduler using worker threads, cron syntax and human-readable intervals, with an email-queue example. (summary from the issue)
- [Creating Tiny Desktop Apps with Tauri and Vue.js](https://www.smashingmagazine.com/2020/07/tiny-desktop-apps-tauri-vuejs/) — Tutorial on Tauri, a Rust-based toolkit for small cross-platform desktop apps built with web tech. (summary from the issue)
- [An Update on the Future of the Hapi Web Services Framework](https://github.com/hapijs/hapi/issues/4113) — Hapi's maintainers explain that instead of ending the project it will move to new governance. (summary from the issue)
- [How To Set Up a Node App for Production on Ubuntu](https://www.digitalocean.com/community/tutorials/how-to-set-up-a-node-js-application-for-production-on-ubuntu-20-04) — DigitalOcean guide to a production Node setup on a self-managed Ubuntu 20.04 server. (summary from the issue)
- [Doing Basic Sentiment Analysis of Restaurant Reviews from Node](https://itnext.io/sentiment-analysis-of-restaurant-reviews-542727dc24e2) — Article doing English sentiment analysis of reviews with the natural, apos-to-lex-form and stopword libraries. (summary from the issue)

### Tools, Resources and Libraries

- [Hukum](https://github.com/abskmj/hukum) — Shows live GitHub Actions progress in the terminal. (summary from the issue)
- [Super Expressive](https://github.com/francisrstokes/super-expressive) — Builds regular expressions through an almost natural-language API. (summary from the issue)
- [wait-on](https://github.com/jeffbski/wait-on) — CLI and library that waits for files, ports, sockets or HTTP resources to become available or go away. (summary from the issue)
- [node-libcurl 2.2](https://github.com/JCMais/node-libcurl) — Node bindings for libcurl, the long-standing multi-protocol transfer library. (summary from the issue)
- [Haredo](https://github.com/KristjanTammekivi/Haredo) — Node client library for the RabbitMQ message broker. (summary from the issue)
- [xmlbuilder2](https://github.com/oozcitak/xmlbuilder2) — Converts objects to XML, parses and serializes XML, and builds documents with chained calls. (summary from the issue)
- [Jaxcore Bumblebee](https://github.com/jaxcore/bumblebee) — JavaScript framework for building voice assistant apps. (summary from the issue)
- [node-pg-migrate](https://github.com/salsita/node-pg-migrate) — Database migration management for Postgres driven from Node. (summary from the issue)

## Packages and tools

- [bree](https://github.com/breejs/bree) — Job scheduler with worker threads, cron and human-friendly intervals. · area: messaging-queues
- [hapi](https://github.com/hapijs/hapi) — Web services framework; continues under new governance. · area: web-frameworks
- [natural](https://www.npmjs.com/package/natural) — Natural language processing toolkit for Node. · area: ai-llm
- [apos-to-lex-form](https://www.npmjs.com/package/apos-to-lex-form) — Expands English contractions to their lexical form. · area: utilities
- [stopword](https://www.npmjs.com/package/stopword) — Removes stopwords from text. · area: utilities
- [hukum](https://github.com/abskmj/hukum) — Terminal display of GitHub Actions progress. · area: cli-terminal
- [super-expressive](https://github.com/francisrstokes/super-expressive) — Natural-language-like regex builder. · area: utilities
- [wait-on](https://github.com/jeffbski/wait-on) — Wait for ports, files, sockets or URLs. · area: cli-terminal
- [node-libcurl](https://github.com/JCMais/node-libcurl) — libcurl bindings; 2.2 released. · area: http-networking
- [haredo](https://github.com/KristjanTammekivi/Haredo) — RabbitMQ client. · area: messaging-queues
- [xmlbuilder2](https://github.com/oozcitak/xmlbuilder2) — XML builder, parser and serializer. · area: utilities
- [Jaxcore Bumblebee](https://github.com/jaxcore/bumblebee) — Voice application framework. · area: ai-llm
- [node-pg-migrate](https://github.com/salsita/node-pg-migrate) — Postgres migration tool. · area: databases-orms

## Worth learning next

- Worker threads in Node and when to offload CPU-bound jobs.
- Schema migration strategies for Postgres in CI/CD.

## Source

- Issue on the web: https://nodeweekly.com/issues/347
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17358da4e73693f8)
