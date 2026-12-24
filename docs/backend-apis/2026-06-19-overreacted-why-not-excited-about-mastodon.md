---
title: "Why I'm not excited about Mastodon"
source: "Overreacted (Dan Abramov)"
date: 2026-06-19
topic: backend-apis
tags: [at-protocol, federation, protocol-design, distributed-systems]
link: "https://overreacted.io/there-are-no-instances-in-atproto/"
gmail_thread: "19ee06777b2d1369"
---

## Summary

A short mail from Dan Abramov pointing to his new post "There Are No Instances in atproto". He wrote it to answer recurring questions: why he isn't excited about Mastodon, whether Bluesky is just more of the same, and whether Bluesky is under-decentralised because nobody runs "Bluesky instances". His one-line hint is that atproto is shaped like RSS plus Google Reader rather than like a federation of servers. The post itself was not readable in this run, so the notes below stay close to the mail.

## Key takeaways

- Judging atproto by "how many instances exist" applies Mastodon's mental model to a protocol that isn't built around instances at all.
- The RSS and Google Reader analogy: publishing (each user's data, hosted anywhere) is split from aggregation (services that crawl and present everyone's data), much as feeds were split from readers.
- For protocol design, where data lives and who aggregates it are separate decisions; mixing them (one server owns both your account and your view of the network) is the trade-off he says Mastodon makes.

## Links

- [There Are No Instances in atproto](https://overreacted.io/there-are-no-instances-in-atproto/) — Abramov's explanation of how atproto's architecture differs from instance-based federation like Mastodon, and why "where are the instances?" is the wrong question. (not read: fetch limit)

## Worth learning next

- ActivityPub vs AT Protocol data flow (servers that push to each other vs repositories crawled by relays and app views).
- Designing a backend that separates the system of record from read-optimised aggregate views (a CQRS-style split).

## Source

- Issue on the web: https://overreacted.io/there-are-no-instances-in-atproto/
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ee06777b2d1369)
