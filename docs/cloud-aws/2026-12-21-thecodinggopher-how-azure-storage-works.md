---
title: "How Azure Storage Actually Works"
source: "The Coding Gopher"
date: 2026-12-21
topic: cloud-aws
tags: [azure, object-storage, replication, outages, incidents]
link: "https://thecodinggopher.substack.com/p/how-azure-storage-actually-works"
gmail_thread: "1a2998e2ce2bbc06"
---

## Summary

Uses the December 13 Azure Storage outage (18 h 35 min, 26 affected services) to explain how Azure Storage is built. A dormant bug in the per-server Host Agent, triggered by an authorised internal security scan on many servers at once, met a safety rule that takes any server offline when its Host Agent dies, and together they made a large share of storage unreachable without losing data. The free part walks through the 2011 SOSP architecture (stamps, front-end, partition and stream layers), the three-copy append path, and which failures replication does and doesn't absorb. Paid post: only the free preview is covered.

## Key takeaways

- Replication answers "what if this machine fails?", not "what if every machine runs the same bad thing?": a software fault, config change or automated action that hits many servers at once can make all three copies unreachable, whatever the rack and fault-domain placement.
- A per-node safety rule ("take a server offline when its health agent dies, until verified") is right for one server and becomes the outage when the trigger fires fleet-wide; such rules need a cap on how much capacity they may remove at once.
- Recovery took hours not because the fix was hard (clear agent state, restart, reset health, no reboot) but because the procedure had never been run at that scale and hit tooling and permission problems; rehearse mass-recovery runbooks.
- Architecture: the account name in the DNS name maps to a storage stamp (10 to 20 racks of 18 nodes in the 2011 paper); a stateless front end authenticates and routes; the partition layer serves key ranges of huge tables; the stream layer stores append-only extents (about 1 GB), each on three servers.
- Write path: the primary extent node picks the offset, writes locally, forwards to two secondaries, and acknowledges only after all three are on disk, in offset order. The primary is fixed while the extent is open, so there is no per-write leader election; only the last extent is writable and earlier ones are sealed.
- Failure coverage: a disk or node loss is re-replicated from the other two copies; a rack loss costs at most one copy; a datacenter loss needs ZRS or GRS failover (GRS may lose the latest async writes).

## Links

- [How Azure Storage Actually Works](https://thecodinggopher.substack.com/p/how-azure-storage-actually-works) — The post itself; only the free preview was in the email. Its paid part covers sealing failed extents, the LSM path in partition servers, load balancing, geo-replication, erasure coding and a decision flow.
- [Azure status history](https://azure.status.microsoft/en-us/status/history/) — Microsoft's status history page where the preliminary Post Incident Review (tracking ID YG6T-SK8) was published. (not read: from issue text)
- Windows Azure Storage (SOSP 2011 paper) — Microsoft's paper describing stamps and the front-end, partition and stream layers. (not read: from issue text; link not available, tracking redirect only)

## Packages and tools

- [Azure Storage](https://azure.microsoft.com/en-us/products/storage/) — Microsoft's cloud storage service (blobs, tables, queues) whose architecture and outage the post explains. · area: devops-infra

## Worth learning next

- Compare with S3's durability and availability model and AWS regional failure isolation: how would the same fleet-wide-agent failure look in your AWS setup?
- Blast-radius limits for automated remediation (cap how many nodes a health rule may take out at once) in Kubernetes and auto-scaling groups.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/how-azure-storage-actually-works
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2998e2ce2bbc06)
