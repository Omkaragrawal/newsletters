---
title: "EP200: HTTP/2 over TCP vs HTTP/3 over QUIC"
source: "ByteByteGo"
date: 2026-01-31
topic: backend-apis
tags: [http2, http3, quic, head-of-line-blocking, networking, git]
link: "https://blog.bytebytego.com/p/ep200-http2-over-tcp-vs-http3-over"
gmail_thread: "19c14e8a22250cb3"
---

## Summary

This weekly refresher's lead item explains why HTTP/3 is a transport change rather than an HTTP change: HTTP/2 multiplexes streams over one TCP connection, so a single lost packet stalls them all, while QUIC moves multiplexing into the transport so only the affected stream waits. It also covers how Cursor's coding agent stays fast, how Git stores data in the `.git` directory, how NAT maps many private devices to one public IP, and a sponsored walk-through of building a computer-vision app on Ring's new developer APIs.

## Key takeaways

- HTTP/2 fixes HTTP/1.1's many-connections problem with multiplexing, but every stream still shares TCP's single ordered byte stream, so one lost packet blocks all streams (TCP head-of-line blocking).
- HTTP/3 runs on QUIC over UDP; each stream has its own ordering and loss recovery, so a loss only delays that stream. The gain shows most on lossy networks such as mobile.
- Cursor's agent loop is router, then context retrieval, file edits with tools and sandboxed commands until tests pass; it stays fast with a sparse mixture-of-experts model, speculative decoding (small model drafts, big model verifies) and context compaction.
- Git is plumbing (`hash-object`, `cat-file`, `update-index`) under porcelain (`add`, `commit`); all history is four object types (blob, tree, commit, tag) stored by hash in `.git/objects`, with refs, index, config and HEAD alongside.
- NAT rewrites outbound packets to the router's public IP plus a unique port and keeps a translation table to route replies back to the right private address.
- The Ring example is a typical event pipeline: motion webhook, fetch the clip, run YOLO object detection, write results to DynamoDB, chart them.

## Links

- [How Cursor Shipped its Coding Agent to Production](https://blog.bytebytego.com/p/how-cursor-shipped-its-coding-agent) — ByteByteGo's full deep dive, written with Cursor, on how the agent is put together and what makes Composer fast. (not read: fetch limit)

## Packages and tools

- [Cursor](https://cursor.com) — AI code editor whose agent and Composer model are explained in the issue. · area: ai-llm
- [Git](https://git-scm.com) — Version control; the issue explains its object store and plumbing commands. · area: cli-terminal
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — Store for detection results in the Ring example. · area: databases-orms
- [YOLO (Ultralytics)](https://github.com/ultralytics/ultralytics) — Object-detection model family used on the camera clips. · area: ai-llm

## Worth learning next

- Enabling HTTP/3 on a load balancer or CDN in front of a Node.js API and measuring the effect on mobile clients.
- QUIC connection migration and 0-RTT, and what they mean for replay safety.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep200-http2-over-tcp-vs-http3-over
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c14e8a22250cb3)
