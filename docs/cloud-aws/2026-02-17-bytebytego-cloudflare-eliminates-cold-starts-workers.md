---
title: "How Cloudflare Eliminates Cold Starts for Serverless Workers"
source: "ByteByteGo"
date: 2026-02-17
topic: cloud-aws
tags: [cloudflare-workers, cold-start, consistent-hashing, load-shedding, case-study, serverless]
link: "https://blog.bytebytego.com/p/how-cloudflare-eliminates-cold-starts"
gmail_thread: "19c6c746f78a719f"
---

## Summary

Cloudflare cut Workers cold starts by 10x with "worker sharding": inside a data center, all requests for a given Worker go to one home server chosen by a consistent hash ring, so low-traffic Workers stay warm. The earlier trick of warming a Worker during the TLS handshake stopped working once scripts grew (up to 10 MB, 400 ms startup CPU) and TLS 1.3 cut the handshake to one round trip. The article covers the hash ring, the shard client and shard server roles, optimistic load shedding using Cap'n Proto capabilities, passing execution context for nested Worker calls, and the results.

## Key takeaways

- When you can't make cold starts faster, make them rarer: with 300 servers and one request a minute, even load balancing gives each server a request every ~5 hours, so every request is cold; routing a Worker to one server keeps it warm and saves over 99% of memory for that Worker.
- A consistent hash ring keeps assignments stable when servers join or leave (only neighbours on the ring move), which a plain hash table cannot do without reshuffling everything.
- Forwarding to the warm home server costs about 1 ms on the internal network versus hundreds of ms for a cold start, so forwarding always wins.
- Optimistic load shedding beats asking permission: send the request, and if the home server is overloaded it hands back the client's own lazy Worker capability, so the client serves locally and stops sharding that Worker. This avoids a round trip on the common path, and Cap'n Proto stops streaming the body once it sees the capability points back home.
- Nested invocations (dispatch Worker, user Worker, outbound Worker, tail Worker) need the execution context (limits, flags, permissions) serialised into each sharded request; a callback capability routes traces back to one collector.
- Results: only 4% of enterprise requests were sharded, yet evictions fell 10x and warm requests went from 99.9% to 99.99%, because traffic follows a power law and the long tail of low-traffic Workers was where cold starts lived.

## Links

- [Eliminating Cold Starts 2: Shard and Conquer](https://blog.cloudflare.com/eliminating-cold-starts-2-shard-and-conquer/) — Cloudflare's engineering post on worker sharding, the consistent hash ring, optimistic load shedding with Cap'n Proto and the measured gains. (not read: fetch limit)
- [Cloud Computing without Containers](https://blog.cloudflare.com/cloud-computing-without-containers/) — Cloudflare's earlier post on running Workers in V8 isolates instead of containers, the basis for their fast startup. (not read: fetch limit)

## Packages and tools

- [Cloudflare Workers](https://workers.cloudflare.com/) — Isolate-based serverless platform; script limits are now 10 MB paid, 3 MB free, with 400 ms startup CPU. · area: devops-infra
- [Cap'n Proto](https://capnproto.org/) — Serialisation and capability-based RPC system used between Workers runtime instances. · area: http-networking
- [workerd](https://github.com/cloudflare/workerd) — Open-source Workers runtime. · area: runtime

## Worth learning next

- Compare with AWS Lambda cold-start mitigations (provisioned concurrency, SnapStart) and why Lambda can't route the same way.
- Implement a consistent hash ring with virtual nodes in Node.js to see how few keys move when a node is removed.
- Optimistic versus pessimistic admission control in your own services.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-cloudflare-eliminates-cold-starts
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c6c746f78a719f)
