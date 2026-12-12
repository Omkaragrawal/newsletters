---
title: "One Backend, 10 Architectures: From 100 Users to Global Scale"
source: "System Design Nuggets"
date: 2026-12-09
topic: system-design
tags: [scalability, monolith, architecture-evolution, interview-prep]
link: "https://designgurus.substack.com/p/10-ways-to-design-the-same-backend"
gmail_thread: "1a25b170b2d387b6"
---

## Summary

Designs the same social posting app (profiles, follows, posts with photos, home feed, notifications, search) ten times at increasing scale, arguing that architecture is a function of scale rather than a fixed property. Copying big-company designs too early wastes time and money, while having no plan for growth leads to firefighting. The emailed part covers the framing and the first two tiers; the rest is on the web.

## Key takeaways

- The hard parts as scale grows are the fan-out-heavy home feed, media storage and delivery, notifications, and a read:write ratio of one to two orders of magnitude.
- Tier 1 (about 100 users): one monolith, one relational DB, feed as a single SQL query; development speed is the dominant cost, so skip microservices, brokers, caches and Kubernetes.
- Even at tier 1, do the cheap basics: backed-up or managed DB, version-controlled migrations, environment-based config.
- Tier 2 (about 1,000 users): still a monolith, but with a managed DB on its own instance with backups and point-in-time recovery, plus object storage behind a CDN so app servers never stream image bytes.
- For each tier, know the signal that justifies moving up (e.g. data starts to matter, downtime becomes unacceptable) rather than scaling preemptively.

## Links

- [One Backend, 10 Architectures: From 100 Users to Global Scale](https://designgurus.substack.com/p/10-ways-to-design-the-same-backend) — The article itself, which has no outbound links. The free part sets up the sample social app and its hard parts, then covers design 1 (a single monolith and database) and the start of design 2 (managed database plus object storage behind a CDN); designs 3 to 10 are for paid subscribers.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Open-source relational database, suggested as the single database for the first prototype. · area: databases-orms
- [MySQL](https://www.mysql.com/) — Open-source relational database, the other option named for the first design. · area: databases-orms
- [Kubernetes](https://kubernetes.io/) — Container orchestration platform, listed among things to avoid at the smallest scale. · area: devops-infra

## Worth learning next

- Feed fan-out strategies (fan-out on write vs read, hybrid for celebrities).
- Read replicas and connection pooling as the next step for a Postgres-backed Node.js monolith.

## Source

- Issue on the web: https://designgurus.substack.com/p/10-ways-to-design-the-same-backend
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a25b170b2d387b6)
