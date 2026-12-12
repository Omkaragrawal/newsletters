---
title: "Node Weekly #405: Boarding the Fastify train"
source: "Node Weekly"
date: 2021-09-16
topic: nodejs
tags: [node-weekly, fastify, task-runners, cockroachdb, cli-tools]
link: "https://nodeweekly.com/issues/405"
gmail_thread: "17befb982fd977cd"
---

## Summary

This issue opens with Tasuku, a minimal terminal task runner, and the Node 16.9.1 patch that fixes a V8 9.3 regression. It leans into Fastify with a one-minute video and a recorded workshop, and includes tutorials on serverless ticketing with Begin and Puppeteer and on CockroachDB from Node, plus tools like Lowdb 3.0 and Commander 8.2.

## Key takeaways

- Node 16.9.1 fixes a regression introduced by the V8 9.3 update in 16.9.0, so upgrade if you are on 16.9.0.
- Fastify has short and long learning paths: a one-minute code tour and a 52-minute workshop recording.
- Tasuku runs a sequence of small tasks with progress shown in the terminal, good for build or setup scripts.
- awesome-nodejs lists almost 600 curated Node packages and resources by category.
- Lowdb 3.0 is a tiny local JSON database queried with plain JavaScript; xv is a small, fast test runner with native ESM support.
- Commander 8.2 remains a solid choice for building command-line interfaces.

## Links

### Top stories

- [Tasuku: A Minimal Task Runner for Node](https://github.com/privatenumber/tasuku) — Splits work into small sequential tasks with terminal progress output. (summary from the issue)
- [Node v16.9.1 (Current) Released](https://nodejs.org/en/blog/release/v16.9.1/) — Small patch fixing a regression from 16.9.0's V8 9.3 upgrade. (summary from the issue)
- [Fastify in One Minute](https://www.youtube.com/watch?v=YxiWBFQUwCQ) — A fast, code-heavy one-minute video introducing Fastify. (summary from the issue)
- [Get Started with Fastify (A Workshop Recording)](https://simonplend.com/workshop-recording-get-started-with-fastify/) — Simon Plenderleith's 52-minute recorded Fastify workshop. (summary from the issue)
- [Awesome Node](https://github.com/sindresorhus/awesome-nodejs) — A categorised, regularly updated list of almost 600 Node packages and resources. (summary from the issue)
- [Building a Virtual Conference Ticket System with Begin, AWS and Puppeteer](https://dev.to/crtr0/building-a-virtual-conference-ticket-with-begin-aws-puppeteer-hgk) — A CascadiaJS organiser's walkthrough of event tickets built on Begin's Arc serverless deployment. (summary from the issue)
- [How to Track 'Blipped' Marvel Characters with Node and CockroachDB](https://www.cockroachlabs.com/blog/tracking-blipped-marvel-characters-with-cockroachdb/) — A themed guide to using the CockroachDB distributed SQL database from Node. (summary from the issue)

### Code and tools

- [Handbrake-JS](https://github.com/75lb/handbrake-js) — Node interface to the open source Handbrake video transcoder. (summary from the issue)
- [xv](https://github.com/typicode/xv) — Simple, fast and small test runner with native ESM support. (summary from the issue)
- [Lowdb 3.0](https://github.com/typicode/lowdb) — Small local JSON database for Node, Electron and browsers, queried with plain JavaScript. (summary from the issue)
- [Commander 8.2](https://github.com/tj/commander.js) — Long-established library for building command-line apps. (summary from the issue)

## Packages and tools

- [tasuku](https://github.com/privatenumber/tasuku) — Minimal task runner with terminal progress. · area: cli-terminal
- [Node.js](https://nodejs.org/) — Runtime; 16.9.1 fixes a V8 9.3 regression. · area: runtime
- [fastify](https://www.npmjs.com/package/fastify) — Fast web framework. · area: web-frameworks
- [@architect/architect](https://www.npmjs.com/package/@architect/architect) — Arc serverless framework used by Begin. · area: devops-infra
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome used to render tickets. · area: testing
- [pg](https://www.npmjs.com/package/pg) — node-postgres, commonly used to talk to CockroachDB. · area: databases-orms
- [handbrake-js](https://github.com/75lb/handbrake-js) — Handbrake video transcoding from Node. · area: utilities
- [xv](https://github.com/typicode/xv) — Small ESM-native test runner. · area: testing
- [lowdb](https://github.com/typicode/lowdb) — Local JSON database; 3.0. · area: databases-orms
- [commander](https://github.com/tj/commander.js) — CLI framework; 8.2. · area: cli-terminal

## Worth learning next

- Fastify's plugin and encapsulation model.
- Distributed SQL trade-offs when using CockroachDB from Node.

## Source

- Issue on the web: https://nodeweekly.com/issues/405
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17befb982fd977cd)
