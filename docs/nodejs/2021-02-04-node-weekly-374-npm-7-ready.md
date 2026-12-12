---
title: "Node Weekly #374: npm 7 is ready for the big time"
source: "Node Weekly"
date: 2021-02-04
topic: nodejs
tags: [node-weekly, npm, aws-lambda, postgres, observability]
link: "https://nodeweekly.com/issues/374"
gmail_thread: "1776dbeaceebb5d4"
---

## Summary

npm 7 leaves beta and becomes generally available with workspaces, automatic peer dependency installs and a new lockfile format, and AWS Lambda gains a Node 14 runtime. Node 15.8.0 bundles npm 7.5 with `npm diff`, and the tools section brings Google's Release Please and Sqlcommenter, Envalid 7, pg-boss and pg-anonymizer.

## Key takeaways

- npm 7 GA: workspaces, peer dependencies installed automatically (which can surface new conflicts), and lockfile v2.
- AWS Lambda now runs Node 14, bringing V8 8.x features, diagnostic reports and better streams APIs.
- Node 15.8.0 ships npm 7.5 with `npm diff` and adds prime generation and checking to `crypto`.
- Release Please builds changelogs, GitHub releases and release PRs from Conventional Commits.
- Sqlcommenter appends comments with calling-code context to SQL from supported ORMs, so slow queries can be traced back to code.
- pg-boss uses Postgres features such as SKIP LOCKED for a reliable job queue, and pg-anonymizer dumps Postgres with sensitive fields replaced by fake data.

## Links

- [npm 7 Now 'Generally Available'](https://github.blog/2021-02-02-npm-7-is-now-generally-available/) — GitHub announces the production release of npm 7 with workspaces, automatic peer dependency installs and an improved lockfile (summary from the issue)
- [Node 14.x Runtime Now Available in AWS Lambda](https://aws.amazon.com/blogs/compute/node-js-14-x-runtime-now-available-in-aws-lambda/) — AWS adds a Node 14 Lambda runtime with V8 8.0/8.1 features, diagnostic reporting and improved streams (summary from the issue)
- [Node v15.8.0 (Current) Released](https://nodejs.org/en/blog/release/v15.8.0/) — Release notes: npm 7.5 with `npm diff`, a prime generator and checker in `crypto`, and `readline` tweaks (summary from the issue)
- [Awesome Node: Over 600 Curated Node Packages, Resources and Links](https://github.com/sindresorhus/awesome-nodejs) — A categorized, maintained list of Node packages and resources (summary from the issue)
- [Node(Source) By the Numbers 2020](https://nodesource.com/blog/node-by-numbers-2020) — NodeSource shares 2020 download stats for its Node distribution, including popular versions and user locations (summary from the issue)

### Tutorials and stories

- [Don't Use Functions As Callbacks Unless They're Designed for It](https://jakearchibald.com/2021/function-callback-risks/) — Jake Archibald shows how passing arbitrary functions as callbacks can break in subtle ways when either side changes (summary from the issue)
- [Experimenting with Remote Debugging: Node.js Runtime Code Injection](https://blog.sqreen.com/remote-debugging-nodejs-runtime-code-injection/) — Uses the remote inspector and Chrome DevTools protocol to change a running Node process (summary from the issue)
- [Using Vue 3 with Electron to Build a Desktop App](https://www.youtube.com/watch?v=LnRCX074VfA) — A 10-minute screencast building a local file explorer with Vue and Electron (summary from the issue)
- [Zero-Downtime Deploys with DigitalOcean, GitHub, and Docker](https://blog.logrocket.com/zero-downtime-deploys-with-digitalocean-github-and-docker/) — A Node example of zero-downtime deployments that works for any Docker-run app (summary from the issue)
- [Deploying a Prisma App to Vercel and Setting Up Connection Pooling with PgBouncer](https://www.youtube.com/watch?v=tsOHw2T1HvI) — Video walkthrough of deploying Prisma to Vercel with PgBouncer pooling in front of Postgres (summary from the issue)
- [How To Use TypeScript in a Node.js and Express Project](https://www.youtube.com/watch?v=X3L96ZMLWsw) — Video guide to adding TypeScript to an Express app (summary from the issue)

### Code and tools

- [Miss Piggy: A Test Runner for Puppeteer](https://krasimirtsonev.com/blog/article/miss-piggy-puppeteer-test-runner) — A thin structure for writing website tests with Puppeteer (summary from the issue)
- [Envalid 7.0: Environment Variable Validation](https://github.com/af/envalid) — Validates environment variables before a program runs; v7 is a TypeScript rewrite with no runtime dependencies and breaking changes (summary from the issue)
- [Release Please 10.0: A Release Automation Tool from Google](https://github.com/googleapis/release-please) — Generates changelogs, GitHub releases and release PRs from Conventional Commits (summary from the issue)
- [Introducing Sqlcommenter: An Open Source ORM Auto-Instrumentation Library](https://cloud.google.com/blog/topics/developers-practitioners/introducing-sqlcommenter-open-source-orm-auto-instrumentation-library) — Google's library that adds comments describing the calling code to SQL from supported ORMs (summary from the issue)
- [eslint-config-auto: Automatically Configure ESLint Based on Project Dependencies](https://github.com/davidjbradshaw/eslint-config-auto) — A meta config that reads package.json and enables matching ESLint plugins and recommended configs (summary from the issue)
- [pg-boss 5.1.0: Postgres + Node Job Queueing System](https://github.com/timgit/pg-boss) — A background job queue built on Postgres features for reliable async execution (summary from the issue)
- [pg-anonymizer: Anonymized Data Dumping from Postgres](https://github.com/rap2hpoutre/pg-anonymizer) — Exports a Postgres database with sensitive data swapped for realistic fake values (summary from the issue)
- [The Official Dropbox API v2 SDK for JavaScript 9.0](https://github.com/dropbox/dropbox-sdk-js) — Dropbox's official JavaScript SDK for its v2 API, now at 9.0 (summary from the issue)

## Packages and tools

- [npm](https://github.blog/2021-02-02-npm-7-is-now-generally-available/) — Package manager; v7 GA with workspaces, auto peer deps and lockfile v2; 7.5 adds npm diff. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; 15.8.0 adds crypto prime functions and bundles npm 7.5. · area: runtime
- [AWS Lambda](https://aws.amazon.com/blogs/compute/node-js-14-x-runtime-now-available-in-aws-lambda/) — Serverless compute; Node 14 runtime now available. · area: devops-infra
- [awesome-nodejs](https://github.com/sindresorhus/awesome-nodejs) — Curated list of Node packages and resources. · area: utilities
- [Electron](https://www.npmjs.com/package/electron) — Desktop app framework used with Vue 3 in the screencast. · area: frontend-ui
- [prisma](https://www.npmjs.com/package/prisma) — ORM deployed to Vercel with PgBouncer pooling. · area: databases-orms
- [Miss Piggy](https://krasimirtsonev.com/blog/article/miss-piggy-puppeteer-test-runner) — Test runner for Puppeteer. · area: testing
- [envalid](https://github.com/af/envalid) — Environment variable validation; 7.0 TypeScript rewrite with no deps. · area: data-validation
- [release-please](https://github.com/googleapis/release-please) — Release automation from Conventional Commits; 10.0 released. · area: devops-infra
- [semantic-release](https://github.com/semantic-release/semantic-release) — Automated versioning and publishing, mentioned as a comparison. · area: devops-infra
- [sqlcommenter](https://github.com/google/sqlcommenter) — ORM auto-instrumentation that tags SQL with code context. · area: observability
- [eslint-config-auto](https://github.com/davidjbradshaw/eslint-config-auto) — Auto-configures ESLint from dependencies. · area: build-tooling
- [pg-boss](https://github.com/timgit/pg-boss) — Postgres-backed job queue; 5.1.0 released. · area: messaging-queues
- [pg-anonymizer](https://github.com/rap2hpoutre/pg-anonymizer) — Anonymized Postgres dumps. · area: databases-orms
- [dropbox](https://github.com/dropbox/dropbox-sdk-js) — Official Dropbox API v2 SDK; 9.0 released. · area: utilities

## Worth learning next

- A Postgres-backed job queue (pg-boss) versus SQS or Kafka for background work in a Node service.
- npm workspaces for a monorepo of Node services and shared packages.
- Validating configuration at startup with envalid or a schema library.

## Source

- Issue on the web: https://nodeweekly.com/issues/374
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1776dbeaceebb5d4)
