---
title: "Designing Data-Intensive Applications: The Cloud & Doing the Right Thing"
source: "The Pragmatic Engineer"
date: 2026-05-05
topic: databases
tags: [self-hosting, vendor-lock-in, object-storage, sre, ai-ethics, privacy]
link: "https://newsletter.pragmaticengineer.com/p/designing-data-intensive-applications-book-excerpt"
gmail_thread: "19df90e86dadb3ba"
---

## Summary

Gergely Orosz shares two excerpts from the second edition of "Designing Data-Intensive Applications" by Martin Kleppmann and Chris Riccomini. Chapter 1's section weighs cloud services against self-hosting and explains what makes a system cloud native (layered services, storage separated from compute, multitenancy) and how operations change. Chapter 14's "Doing the Right Thing" covers predictive analytics, bias, accountability, feedback loops and surveillance. Orosz closes with what changed since the 2016 edition: more cloud, AI-relevant systems, local-first software, formal methods and regulation such as GDPR.

## Key takeaways

- Self-hosting is often cheaper when you already know how to run the system and load is predictable; cloud wins when you lack the expertise or load swings widely (for example interactive analytics that need big bursts of parallel compute).
- The biggest cloud downside is loss of control: you can't add features, you wait out outages, you can't see internals to debug, you're exposed to price or product changes, sanctions and data-trust issues; no standard APIs means lock-in.
- Cloud-native systems build on higher-level services: object stores (S3, Azure Blob, R2) for durable large blocks, with local disks treated as ephemeral cache. Virtual block disks (EBS) let old software run but make every I/O a network call and sensitive to network glitches.
- Cloud databases typically keep small values in a separate service and write large blocks of many values to object storage; storage and compute are disaggregated, so analysis moves data over the network.
- In the cloud, capacity planning becomes financial planning and performance optimisation becomes cost optimisation; you still need ops for service choice, integration, migrations, quotas, security patching and incident diagnosis.
- Predictive systems extrapolate the past, so biased inputs (postcode as a proxy for race) produce biased outputs: "machine learning is like money laundering for bias". People must stay accountable for algorithmic decisions.
- Watch for self-reinforcing feedback loops (credit scores used in hiring push people into a downward spiral; pricing algorithms learned to collude at German petrol stations) and use systems thinking to anticipate them.
- Try replacing "data" with "surveillance" in your product language to test whether a collection practice still sounds acceptable.

## Links

- [Designing Data-Intensive Applications, 2nd edition](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781098119058/) — O'Reilly page for the updated edition by Kleppmann and Riccomini. (not read: fetch limit)
- [Designing Data-intensive Applications with Martin Kleppmann (podcast)](https://newsletter.pragmaticengineer.com/p/designing-data-intensive-applications) — Pragmatic Engineer Podcast episode on the second edition, cloud trade-offs and topics like MapReduce that have faded. (not read: fetch limit)
- [Designing Data-Intensive Applications 2e](https://martin.kleppmann.com/2026/03/24/designing-data-intensive-applications-2e.html) — Kleppmann's own announcement of the second edition. (not read: fetch limit)
- [ACM Code of Ethics and Professional Conduct](https://www.acm.org/code-of-ethics) — The professional ethics code the chapter cites as rarely applied in practice. (not read: fetch limit)
- The excerpts' numbered references (cloud cost studies, cloud-native database papers, bias and surveillance sources) are behind tracking redirects in the email and could not be resolved.

## Packages and tools

- [Amazon S3](https://aws.amazon.com/s3/) — Object storage that many cloud-native databases build on. · area: devops-infra
- [Cloudflare R2](https://www.cloudflare.com/developer-platform/products/r2/) — S3-compatible object storage. · area: devops-infra
- [Amazon EBS](https://aws.amazon.com/ebs/) — Network-attached virtual block storage; convenient but each I/O is a network call. · area: devops-infra
- [Snowflake](https://www.snowflake.com) — Cloud data warehouse built on object storage, an example of layered cloud services. · area: databases-orms

## Worth learning next

- How cloud-native databases (Aurora, Neon, Snowflake) split storage and compute, and what it means for latency and failure recovery.
- A build-versus-buy checklist for your own stack (Kafka, Postgres, Redis): load predictability, team expertise, lock-in and exit cost.
- GDPR basics for backend engineers: data minimisation, deletion and purpose limits in schema design.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/designing-data-intensive-applications-book-excerpt
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19df90e86dadb3ba)
