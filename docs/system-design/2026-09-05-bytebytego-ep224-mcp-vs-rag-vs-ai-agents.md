---
title: "EP224: MCP vs RAG vs AI Agents"
source: "ByteByteGo"
date: 2026-09-05
topic: system-design
tags: [mcp, rag, distributed-systems, docker, tls]
link: "https://blog.bytebytego.com/p/ep224-mcp-vs-rag-vs-ai-agents"
gmail_thread: "1a072370df31fb61"
---

## Summary

A weekly ByteByteGo refresher with five short items: a video on how the JVM works, MCP vs RAG vs AI agents, nine distributed systems patterns, virtualization vs containerization, and HTTP vs HTTPS. Each is a brief definition-level explainer, useful as a quick review.

## Key takeaways

- MCP is a standard protocol for connecting models to tools and data (APIs, databases, Gmail, Slack, GitHub) instead of a custom integration per app; RAG fetches fresh external content at query time; an agent decides and acts autonomously rather than answering one request.
- Core distributed patterns: replication, sharding, consistent hashing on a ring, pub/sub, circuit breaker, retry with backoff, leader election, quorum reads and writes (overlapping replica sets), and sagas with compensating actions.
- VMs isolate at the hardware level with a full guest OS per VM (minutes to boot); containers share the host kernel and start in milliseconds, but must match the host kernel (no Windows containers on a Linux host without nesting).
- HTTPS adds a certificate check (server certificate signed by a trusted CA, valid and for the right domain) and a key exchange that yields a symmetric session key for the rest of the connection; plain HTTP exposes passwords and tokens in transit.

## Links

- [EP224: MCP vs RAG vs AI Agents](https://blog.bytebytego.com/p/ep224-mcp-vs-rag-vs-ai-agents) — The issue on the web; it has no outbound content links beyond a sponsor and the JVM video.

## Packages and tools

- [Docker](https://www.docker.com) — Container engine named in the virtualization vs containers comparison · area: devops-infra
- [containerd](https://containerd.io) — Container runtime · area: devops-infra
- [Podman](https://podman.io) — Daemonless container engine · area: devops-infra
- [KVM](https://linux-kvm.org) — Linux kernel hypervisor · area: devops-infra

## Worth learning next

- Debug a TLS handshake with `openssl s_client` and `curl -v` against your own Node.js HTTPS service.
- Build a small MCP server in Node.js that exposes one internal API as a tool.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep224-mcp-vs-rag-vs-ai-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a072370df31fb61)
