---
title: "Stateless vs Stateful, Explained With One Login"
source: "Better Engineering from Better Engineers"
date: 2026-12-20
topic: system-design
tags: [sessions, jwt, redis, load-balancing, scalability, stateless]
link: "https://betterengineers.substack.com/p/stateless-vs-stateful-explained-with"
gmail_thread: "1a293350a7033537"
---

## Summary

Uses one login bug (you refresh and get logged out after a second server is added behind a load balancer) to explain stateful vs stateless app servers. It covers why sticky sessions only hide the problem, the two standard fixes (a signed JWT carried by the client, or sessions in a shared Redis store) with their trade-offs, why stateless app tiers scale and survive failures, and which components are stateful by nature. It ends with a 30-second interview answer.

## Key takeaways

- The design question is "if this instance died right now, what would we lose?" If the answer is users' sessions, you've found state that belongs in the request, a shared store or the database, not in app-server memory.
- In-memory sessions make servers non-interchangeable: once a load balancer spreads requests, the server that didn't create the session treats the user as logged out.
- Sticky sessions treat the symptom: a dead server takes its sessions with it, an overloaded server keeps its users while others idle, and draining for deploys logs people out.
- JWTs let any server verify identity with no lookup, but are hard to revoke (a stolen token or banned user stays valid until expiry), hence short-lived access tokens plus refresh tokens.
- Redis-backed sessions give instant logout and bans, but put Redis on every request's path, so it must be fast and highly available; the state moved, it didn't disappear.
- Some state is inherent (databases, ledgers, carts, WebSocket connections, game rooms, collaborative docs) and needs deliberate design such as consistent hashing, room directories and reconnection logic. Rule of thumb: database stateful, app tier stateless.

## Links

- [Stateless vs Stateful, Explained With One Login](https://betterengineers.substack.com/p/stateless-vs-stateful-explained-with) — The post itself (with a one-minute video), no outbound content links.

## Packages and tools

- [Redis](https://redis.io/) — In-memory store used as the shared session store so any app server can read a user's session. · area: databases-orms

## Worth learning next

- Express session handling with a Redis store vs JWT access plus refresh tokens, including how revocation works in each.
- Scaling WebSocket servers in Node.js: sticky routing, a pub/sub backplane and reconnection.

## Source

- Issue on the web: https://betterengineers.substack.com/p/stateless-vs-stateful-explained-with
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a293350a7033537)
