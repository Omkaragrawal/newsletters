---
title: "Node Weekly #400: NestJS explained in 100 seconds"
source: "Node Weekly"
date: 2021-08-05
topic: nodejs
tags: [node-weekly, integration-testing, nestjs, rabbitmq, postgres]
link: "https://nodeweekly.com/issues/400"
gmail_thread: "17b1721c86c02561"
---

## Summary

Issue 400 leads with a repository of more than 40 integration-testing best practices for Node and a 100-second NestJS explainer. Node 16.6 brings V8 9.2 and a stable inspector module, with security follow-ups across the 16, 14 and 12 lines, and articles cover RabbitMQ with Docker, microservice authentication and a VPS benchmark.

## Key takeaways

- The integration-test best practices repo gives runnable patterns for component tests with Jest, Mocha, Express, Fastify and Nest.
- Node 16.6.0 adds V8 9.2 (Array.prototype.at) and marks the inspector module stable; 16.6.1 fixes security issues.
- Node 14.17.4 and 12.22.4 LTS fix an http2 security issue, so update LTS deployments.
- For microservice auth, an OpenID Connect example shows token handling across a Node and React app.
- pg-promise adds automatic connections, transactions and query formatting on top of node-postgres.
- Typegoose 8.0 lets you define Mongoose models as TypeScript classes.

## Links

### Top stories

- [40+ Node.js Integration Test Best Practices](https://github.com/testjavascript/nodejs-integration-tests-best-practices) — Patterns and a demo app for component tests, with Jest, Mocha, Express, Fastify and Nest examples. (summary from the issue)
- [NestJS Explained in 100 Seconds](https://www.youtube.com/watch?v=0M8AYU_hPas) — Fireship's short video on the high-level concepts of Nest. (summary from the issue)
- [Node v16.6.0 (Current) Released](https://nodejs.org/en/blog/release/v16.6.0/) — Brings V8 9.2 with Array.prototype.at and marks the inspector module stable. (summary from the issue)
- [Node v16.6.1](https://nodejs.org/en/blog/release/v16.6.1/) — Follow-up release with security fixes. (summary from the issue)
- [Node v14.17.4 (LTS)](https://nodejs.org/en/blog/release/v14.17.4/) — LTS release fixing an http2-related security issue. (summary from the issue)
- [Node v12.22.4 (LTS)](https://nodejs.org/en/blog/release/v12.22.4/) — LTS release with the same http2 fix. (summary from the issue)

### Articles

- [How to Use RabbitMQ and Node with Docker and Docker Compose](https://geshan.com.np/blog/2021/07/rabbitmq-docker-nodejs/) — Geshan Manandhar builds a RabbitMQ producer and consumer in Node, run through Docker. (summary from the issue)
- [Microservices Authentication Strategies: Theory to Practice](https://www.aspecto.io/blog/microservices-authentication-strategies-theory-to-practice/) — Authentication theory followed by an OpenID Connect example on Google Cloud with Node and React. (summary from the issue)
- [How to Send Emails with Node using SendGrid](https://blog.logrocket.com/how-to-send-emails-with-node-js-using-sendgrid/) — Uses SendGrid to send order confirmation emails from Node. (summary from the issue)
- [A VPS Showdown](https://joshtronic.com/2021/08/01/vps-showdown-digitalocean-lightsail-linode-upcloud-vultr/) — Josh Sherman benchmarks DigitalOcean, Lightsail, Linode, UpCloud and Vultr for small apps. (summary from the issue)

### Code and tools

- [Tempura](https://github.com/lukeed/tempura) — A 1.26KB template engine with Handlebars-like syntax. (summary from the issue)
- [Typegoose 8.0](https://github.com/typegoose/typegoose) — Define Mongoose models with TypeScript classes. (summary from the issue)
- [pg-promise](https://github.com/vitaly-t/pg-promise) — Promise-based PostgreSQL interface on node-postgres with automatic connections, transactions and query generation. (summary from the issue)
- [Sift](https://github.com/crcn/sift.js) — Run MongoDB-style queries against plain JavaScript objects. (summary from the issue)
- [AutoMapper 5.0](https://automapperts.netlify.app/) — New major version of an object-to-object mapper for TypeScript. (summary from the issue)
- [AutoMapper GitHub repo](https://github.com/nartc/mapper) — Source for AutoMapper TS. (summary from the issue)

## Packages and tools

- [jest](https://www.npmjs.com/package/jest) — Test runner used in the integration-test examples. · area: testing
- [mocha](https://www.npmjs.com/package/mocha) — Test framework used in the examples. · area: testing
- [@nestjs/core](https://www.npmjs.com/package/@nestjs/core) — Nest server framework. · area: web-frameworks
- [Node.js](https://nodejs.org/) — Runtime; 16.6.0 adds V8 9.2 and a stable inspector, with security releases on 16, 14 and 12. · area: runtime
- [amqplib](https://www.npmjs.com/package/amqplib) — RabbitMQ client for Node used in the tutorial. · area: messaging-queues
- [@sendgrid/mail](https://www.npmjs.com/package/@sendgrid/mail) — SendGrid email client. · area: http-networking
- [tempura](https://github.com/lukeed/tempura) — Tiny template engine. · area: web-frameworks
- [@typegoose/typegoose](https://github.com/typegoose/typegoose) — TypeScript classes for Mongoose models; 8.0. · area: databases-orms
- [pg-promise](https://github.com/vitaly-t/pg-promise) — PostgreSQL interface. · area: databases-orms
- [sift](https://github.com/crcn/sift.js) — MongoDB-style queries on objects. · area: utilities
- [@automapper/core](https://github.com/nartc/mapper) — Object mapper for TypeScript; 5.0. · area: utilities

## Worth learning next

- Component and integration testing patterns for Node services.
- Message queues with RabbitMQ: acknowledgements, retries and dead-letter queues.
- OpenID Connect flows between microservices.

## Source

- Issue on the web: https://nodeweekly.com/issues/400
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17b1721c86c02561)
