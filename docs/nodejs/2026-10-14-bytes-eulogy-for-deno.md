---
title: "Bytes: A Eulogy for Deno"
source: "Bytes"
date: 2026-10-14
topic: nodejs
tags: [bytes, nodejs, javascript-ecosystem, typescript]
link: "https://bytes.dev/archives/529"
---

## Summary

Bytes #529 marks the end of Deno as an independent runtime after the team joined Cloudflare, and looks at what it left behind for the JavaScript ecosystem. Deno pushed scoped runtime permissions (which fed into Node's opt-in permission model), browser-standard server APIs like fetch and Web Streams through WinterCG, and running TypeScript without a build step, all of which Node and Bun now offer. Its early stance against npm and centralised packages faded as it chased Node compatibility. The rest of the issue is short links: mise auto-updating dev tools, OpenCode 2.0, TanStack Start 1.0, and a post on leaky-bucket algorithms.

## Key takeaways

- Deno's runtime is winding down; its main ideas live on in Node and Bun.
- Node's permission model, now stable, came partly from Deno's deny-by-default permissions for network and file access.
- Web-standard APIs on the server (fetch, Request/Response, Web Streams) make code more portable across Node, Bun and edge runtimes.
- Native TypeScript execution without a separate build has become an expected runtime feature.
- Spot-the-bug reminder: `Array.prototype.push` returns the new length, not the array, so `array.push(x).sort()` throws.

## Worth learning next

- Try Node's permission model (`--permission` with file system and network allow-lists) on a small service to see what it blocks.
- Read up on leaky bucket versus token bucket rate limiting and implement one as Express or Fastify middleware.
