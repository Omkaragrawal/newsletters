---
title: "Node Weekly #360: npm 7.0 released (and a webpack 5 headache)"
source: "Node Weekly"
date: 2020-10-15
topic: nodejs
tags: [node-weekly, npm, webpack, monitoring, kubernetes]
link: "https://nodeweekly.com/issues/360"
gmail_thread: "1752d7cb1be62e3e"
---

## Summary

npm 7.0 is out with workspaces, automatic peer dependency installs and yarn.lock support, ready to ship with Node 15. Sindre Sorhus explains the pain of webpack 5 no longer polyfilling Node core modules for the browser. Tutorials cover Lambda@Edge, DynamoDB with Jedlik, GitHub Actions deploys and Prometheus plus Grafana monitoring, and tools include Volta, Day.js, node-dev 6 and Lightship.

## Key takeaways

- npm 7 adds workspaces, installs peer dependencies by default and can read `yarn.lock`; it ships with Node 15.
- webpack 5 dropped automatic polyfills for Node APIs, so packages that relied on them break in browser bundles unless fallbacks are configured.
- Volta pins and switches node, npm and yarn versions per project.
- Prometheus and Grafana are a common open source pair for Node app metrics.
- Lightship handles Kubernetes liveness/readiness checks and graceful shutdown for Node services.
- VS Code now officially supports the Raspberry Pi.

## Links

- [npm 7.0 Released](https://github.blog/2020-10-13-presenting-v7-0-0-of-the-npm-cli/) — GitHub's announcement of npm CLI 7.0 with workspaces, peer dependency installs and yarn.lock support. (summary from the issue)
- [A Webpack 5 Headache](https://blog.sindresorhus.com/webpack-5-headache-b6ac24973bf1) — Sindre Sorhus on webpack 5 removing Node polyfills and the burden on maintainers. (summary from the issue)
- [Volta](https://github.com/volta-cli/volta) — Tool manager that installs and switches node, npm and yarn quickly. (summary from the issue)
- [Electron survey](https://www.surveymonkey.com/r/ML2VFML) — The Electron team's survey on improving the framework. (summary from the issue)
- [Visual Studio Code and Raspberry Pi](https://twitter.com/code/status/1315371339012739072) — Post announcing official VS Code support for the Raspberry Pi. (summary from the issue)

### Tutorials

- [Running Distributed Code with Lambda@Edge](https://www.youtube.com/watch?v=s4b-truHXKQ) — 30-minute screencast on what Lambda@Edge is and how to use it. (summary from the issue)
- [An Introduction to Jedlik: Nicer DynamoDB for Developers](https://dev.to/harrim91/introducing-jedlik-nicer-dynamodb-for-developers-30mi) — Introduces Jedlik, a TypeScript object-document mapper for DynamoDB. (summary from the issue)
- [Build an Authenticated JAMstack App with Next.js, Airtable, Tailwind CSS, and Auth0](https://jamesqquick.hashnode.dev/build-an-authenticated-jamstack-app-with-nextjs-airtable-tailwind-css-and-auth0) — James Quick's detailed guide to an authenticated Jamstack app. (summary from the issue)
- [Jamstack app video series](https://www.youtube.com/playlist?list=PLZ14qQz3cfJJOcbbVi_nVEPqC2334LLMz) — Companion videos for the Next.js and Airtable tutorial. (summary from the issue)
- [Setting Up Automatic Deployment with GitHub Actions](https://www.youtube.com/watch?v=X3F3El_yvFg) — 40-minute screencast building a deployment workflow. (summary from the issue)
- [How to Record Phone Calls from Node (with Twilio)](https://www.twilio.com/docs/voice/tutorials/how-to-record-phone-calls-node-js) — Twilio tutorial on recording calls from Node. (summary from the issue)
- [Node.js Application Monitoring with Prometheus and Grafana](https://codersociety.com/blog/articles/nodejs-application-monitoring-with-prometheus-and-grafana) — Guide to instrumenting Node apps and graphing metrics. (summary from the issue)
- [How To Define Routes and HTTP Request Methods in Express](https://www.digitalocean.com/community/tutorials/nodejs-express-routing) — DigitalOcean tutorial on Express routing. (summary from the issue)

### Tools, Resources and Libraries

- [Day.js](https://github.com/iamkun/dayjs) — 2KB immutable date library with a mostly Moment-compatible API. (summary from the issue)
- [node-dev 6](https://github.com/fgnass/node-dev/releases/tag/v6.0.0) — Zero-config restarter whose v6 adds ES module support. (summary from the issue)
- [dotenv-linter](https://github.com/dotenv-linter/dotenv-linter) — Fast Rust-based linter for `.env` files catching duplicates and whitespace issues. (summary from the issue)
- [Lightship](https://github.com/gajus/lightship) — Liveness checks and graceful shutdown for Node services on Kubernetes. (summary from the issue)
- [sendgrid-nodejs](https://github.com/sendgrid/sendgrid-nodejs) — Official, community-driven SendGrid API library for Node. (summary from the issue)
- [Fastify 3.6.0](https://github.com/fastify/fastify) — Latest release of the low-overhead web framework. (summary from the issue)
- [Luna](https://github.com/rvpanoz/luna) — Graphical UI for managing npm dependencies. (summary from the issue)

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — Package manager; 7.0 adds workspaces, peer dependency installs and yarn.lock support. · area: build-tooling
- [webpack](https://www.npmjs.com/package/webpack) — Bundler; v5 no longer polyfills Node core modules. · area: build-tooling
- [volta](https://github.com/volta-cli/volta) — JavaScript tool version manager. · area: devops-infra
- [electron](https://www.npmjs.com/package/electron) — Desktop framework running a user survey. · area: frontend-ui
- [jedlik](https://github.com/peak-ai/jedlik) — DynamoDB object-document mapper. · area: databases-orms
- [next](https://www.npmjs.com/package/next) — React framework used in the Jamstack tutorial. · area: frontend-ui
- [twilio](https://www.npmjs.com/package/twilio) — Twilio Node helper library for recording calls. · area: utilities
- [prom-client](https://www.npmjs.com/package/prom-client) — Prometheus metrics client for Node. · area: observability
- [express](https://www.npmjs.com/package/express) — Web framework; routing tutorial. · area: web-frameworks
- [dayjs](https://github.com/iamkun/dayjs) — Small immutable date library. · area: utilities
- [node-dev](https://github.com/fgnass/node-dev) — Process restarter; v6 adds ESM support. · area: build-tooling
- [dotenv-linter](https://github.com/dotenv-linter/dotenv-linter) — .env file linter. · area: devops-infra
- [lightship](https://github.com/gajus/lightship) — Kubernetes health checks and graceful shutdown. · area: devops-infra
- [@sendgrid/mail](https://github.com/sendgrid/sendgrid-nodejs) — SendGrid email API library. · area: utilities
- [fastify](https://github.com/fastify/fastify) — Web framework; 3.6.0 released. · area: web-frameworks
- [luna](https://github.com/rvpanoz/luna) — npm dependency management UI. · area: build-tooling

## Worth learning next

- npm workspaces for monorepos, compared with Yarn and pnpm workspaces.
- Graceful shutdown in Kubernetes: SIGTERM handling, readiness probes and draining connections.

## Source

- Issue on the web: https://nodeweekly.com/issues/360
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1752d7cb1be62e3e)
