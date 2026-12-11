---
title: "Lambda Web Functions: Is AWS Finally Making Lambda Web-Native?"
source: "The AI Cloud Engineers"
date: 2026-10-21
topic: cloud-aws
tags: [aws-lambda, serverless, aws, express, fastify, cost-optimization]
link: "https://blog.thecloudengineers.com/p/lambda-web-functions-is-aws-finally"
---

## Summary

AWS announced Lambda Web Functions on 12 October 2026, which let a standard Node.js HTTP server (Express, Hono, Fastify and others) run directly on Lambda without adapters or wrappers. Classic Lambdas, now called Event Functions, stay invocation-based for event workloads, while a Web Function environment listens on a port and can serve many requests at once. Billing switches to active CPU time, so time spent waiting on databases or APIs is not billed as active CPU. The post explains when to use each model and notes multi-Region deployment with latency-based routing.

## Key takeaways

- Event Functions (classic handlers) remain the right fit for S3 events, SQS consumers, EventBridge automation, scheduled jobs and async processing.
- Web Functions run a normal HTTP server; one warm environment can handle up to 128 concurrent requests instead of one environment per invocation.
- Active-CPU billing means I/O-heavy APIs stop paying for idle wait time as CPU; memory, requests and data transfer are still billed.
- Good fits: REST and GraphQL APIs, server-side rendering, microservices, streaming endpoints and AI inference APIs; native HTTP streaming and scale-to-zero are supported.
- A Web Function can be replicated across selected Regions with latency-based routing to the nearest one.
- Web Functions are an addition, not a replacement: you get the familiar server model without managing servers, load balancers or scaling.

## Worth learning next

- Running an Express or Fastify app on Lambda Web Functions vs Lambda Event Functions with API Gateway
- Connection pooling (RDS Proxy) and concurrency-safe global state in multi-request Lambda environments
