---
title: "Why State is the Hardest Thing in Software Design"
source: "ByteByteGo"
date: 2026-10-01
topic: architecture
tags: [state-management, stateless-services, distributed-systems, scalability]
link: "https://blog.bytebytego.com/p/why-state-is-the-hardest-thing-in"
gmail_thread: "1a0f81becce72c92"
---

## Summary

An article on why state (what a system remembers that affects its behaviour) is the hardest part of software design, and on strategies for managing it. Free preview only; the email carries just the introduction and stops at "What Is State?".

## Key takeaways

- State is everywhere useful software does anything: logged-in users, the text in an editor, a worker's record of done and pending tasks, rows in a database.
- The hard part is keeping state correct while requests overlap, servers are added, machines fail and new versions deploy.
- "Make the application stateless" does not mean no state; it means making individual application servers replaceable by moving their important state somewhere else.
- To reason about any design, ask why the state exists, who owns it, and what happens when it becomes unavailable.

## Worth learning next

- Where to put session, cache and job state when scaling Node.js services horizontally
- Ownership of state in microservices (single writer per data set)

## Source

- Issue on the web: https://blog.bytebytego.com/p/why-state-is-the-hardest-thing-in
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f81becce72c92)
