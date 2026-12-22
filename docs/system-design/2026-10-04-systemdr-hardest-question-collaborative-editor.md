---
title: "The Hardest Question in the Question Bank"
source: "System Design Interview Roadmap"
date: 2026-10-04
topic: system-design
tags: [collaborative-editing, operational-transformation, crdt, event-sourcing, system-design-interview]
link: "https://systemdr.systemdrd.com/p/the-hardest-question-in-the-question"
gmail_thread: "1a104f95b68e0ca8"
---

## Summary

Why "design Google Docs" is the hardest question in the author's 52-question system design bank: unlike store-and-serve problems, its core is merging concurrent edits so both survive in the same order on every client. The post shows why naive approaches fail, how Operational Transformation works, and the broader ideas it unlocks. It ends with a promo for the author's cohort.

## Key takeaways

- Last-write-wins silently drops one user's edit; "the server merges" fails because concurrent positions shift (an insert at 5 and a delete at 3 cannot just be applied in sequence).
- OT represents edits as operations such as insert(pos, char) and delete(pos); the server transforms each incoming operation against operations the client has not yet seen, then broadcasts it, so all clients converge.
- Example: on "Hello", A inserts " World" at 5 and B inserts "!" at 5; B's op is transformed to position 11, giving "Hello World!".
- The operation log is the data model and the document is a replay of it: the same idea as event sourcing in payment ledgers and audit trails, favouring immutable append-only logs over mutable rows.
- CRDTs solve the same problem by making operations commute so order does not matter; per the post, Notion uses CRDTs and Google Docs uses OT.

## Worth learning next

- Yjs or Automerge CRDTs behind a Node.js WebSocket server
- Event sourcing with an append-only ledger in PostgreSQL

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/the-hardest-question-in-the-question
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a104f95b68e0ca8)
