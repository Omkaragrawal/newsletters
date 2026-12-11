---
title: "Node Weekly #644: The NodeConf EU 2026 talks are online"
source: "Node Weekly"
date: 2026-10-15
topic: nodejs
tags: [node-weekly, nodejs-releases, aws-lambda, websockets, performance]
link: "https://nodeweekly.com/issues/644"
---

## Summary

This issue leads with the NodeConf EU 2026 talk recordings, which cover Node's new FFI support, WebAssembly via Emscripten, V8 heap management and performance profiling. Release news includes Node 26.12 (Current), where config files for runtime, test, watch and permission settings are now stable, and Node 24.22 (LTS), which brings `util.throttle` and `util.debounce`. Security releases for the 26, 24 and 22 lines are scheduled with at least one high-severity fix; Node 24 moves to maintenance and Node 26 becomes active LTS later in October. Other items include Deno joining Cloudflare, AWS Lambda Web Functions for running ordinary HTTP frameworks on Lambda, a WebSocket server benchmark across runtimes, and library updates such as Express 5.3 and p-queue 10.

## Key takeaways

- Node 26 becomes the active LTS line at the end of October and Node 24 goes to maintenance, so plan production upgrades around that.
- A security release across 26.x, 24.x and 22.x was announced with at least one high-severity issue; schedule patching rather than waiting.
- Node config files are stable in 26.12 and can hold runtime, test, watch and permission settings in one place instead of long CLI flags.
- AWS Lambda Web Functions let Express, Fastify or Hono apps run on Lambda without rewriting them around an event handler.
- In a WebSocket benchmark, Node 26 with uWebSockets.js came close to C-level latency, ahead of Bun and Deno.
- Upgrading from Zod 3 to Zod 4 cut CPU use by up to 31% for one team, a reminder that validation libraries can be a hot path.
- p-queue 10 now runs tasks in the caller's AsyncLocalStorage context, which helps keep request context in concurrency-limited work.

## Worth learning next

- Try the Node config file and the permission model on a backend service before moving it to Node 26 LTS.
- Compare AWS Lambda Web Functions with running the same Express app in a container on ECS or Kubernetes, looking at cold starts and cost.
- Watch the NodeConf EU talks on V8 heap management and profiling to get better at diagnosing memory and CPU issues in Node services.
