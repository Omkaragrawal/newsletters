---
title: "Ryan Dahl: 'Why reimplement Node? It works.'"
source: "JavaScript Weekly"
date: 2026-10-13
topic: nodejs
tags: [javascript-weekly, nodejs, nodejs-releases, aws-lambda, security-releases, websockets]
link: "https://javascriptweekly.com/issues/806"
---

## Summary

JavaScript Weekly #806 leads with the Deno team joining Cloudflare: the runtime gets one final year of fixes, Deno Deploy shuts down in six months and JSR moves to Cloudflare, with Ryan Dahl conceding that Node compatibility made reimplementing Node pointless. For backend developers the more practical items are AWS Lambda Web Functions, which run an ordinary port-listening Node server (Express, Fastify, Hono) on Lambda without a handler rewrite, and Express 5.3.0, which closes five CVEs through patched dependencies. The issue also covers Bun 1.4.3's built-in type checker, Node.js 26.11 with a process timeout flag and node:sqlite virtual tables, H3 v2 and Hono 5 RC moving to web-standard Request/Response and ESM-only, and a fresh benchmark where Node 26 now gets close to C latency for WebSocket relaying.

## Key takeaways

- Deno as an independent runtime is winding down; teams on Deno Deploy have six months to migrate, and Node remains the safe default for server JavaScript.
- Lambda Web Functions let you deploy an existing Express or Fastify app to Lambda as-is, billed on active CPU time plus memory.
- Upgrade to Express 5.3.0: patched qs, proxy-addr and body-parser fix five CVEs.
- Node 26.11 adds `--process-timeout` to kill a process after a set time and virtual table support in `node:sqlite`.
- Server frameworks are converging on web-standard Request/Response (H3 v2, Hono 5) so one app can run on Node, Bun, Deno and Workers.
- Handlebars 4.7.10 fixes two critical JavaScript injection flaws reaching back to 3.0; check any server-side templating that uses it.
- A WebSocket relay benchmark found Node 26 ahead of Bun and Deno and near a C baseline, reversing an older result that was caused by a bug.

## Worth learning next

- Try deploying a small Express or Fastify service as a Lambda Web Function and compare cold starts and cost with a container on ECS or Kubernetes.
- Audit your Node services for Express and Handlebars versions and add dependency CVE checks to CI.
