---
title: "Geohashing vs Quadtrees"
source: "Better Engineering from Better Engineers"
date: 2026-12-25
topic: system-design
tags: [geospatial, geohash, quadtrees, interview-prep, sharding]
link: "https://betterengineers.substack.com/p/geohashing-vs-quadtrees"
gmail_thread: "1a2ad4c4fece3311"
---

## Summary

How "find the nearest drivers, restaurants or friends" scales past brute force over 100 million points. Both answers turn a 2D search into a 1D one: geohashing encodes latitude and longitude into a Base-32 string where a shared prefix means nearby, and quadtrees recursively split space into four quadrants that adapt to data density. The post covers how each works, their gotchas, a comparison table and a structured interview answer for "find nearby drivers".

## Key takeaways

- Always query the user's geohash cell plus its 8 neighbours, then filter by exact (haversine) distance: two points metres apart can sit on opposite sides of a cell border with totally different prefixes, and a cell is a rectangle, not a circle.
- Geohash turns proximity into a prefix query (`WHERE geohash LIKE '9q8yy9%'`) that an ordinary B-tree index serves; a normal two-column lat/long index can only narrow one dimension at a time.
- Pick length by radius: 6 characters is about 1.2 km by 0.6 km (good for "within a kilometre"), 7 is about 153 m and 8 about 38 m by 19 m (drivers within a few hundred metres).
- Geohash is a fixed grid, so density is uneven (ocean cells empty, Manhattan cells packed); quadtrees split only crowded nodes past a capacity, so dense cities get deep fine nodes and deserts stay as one big square.
- Quadtrees usually live in memory, need a rebuild plan after restarts, churn when objects move every few seconds (batch or periodic rebuilds help) and are harder to shard; geohash shards easily by prefix.
- Common combination: route by geohash prefix to a shard, then search a quadtree inside it; keep hot driver locations in Redis and expire stale ones.

## Links

- How to Design a Food Delivery Service — Related Better Engineers walkthrough of a location-heavy system. (not read: from issue text; redirect-only link)
- Data Partitioning and Sharding — Related post on splitting data across nodes, relevant to sharding by geohash prefix. (not read: from issue text; redirect-only link)
- Caching Techniques in Distributed Systems — Related post on cache strategies for hot data such as live locations. (not read: from issue text; redirect-only link)
- The Database Index Playbook — Related post on how database indexes work and when to use them. (not read: from issue text; redirect-only link)
- Data Structures That Power Your Database — Related post on B-trees, LSM trees and other storage structures. (not read: from issue text; redirect-only link)

## Packages and tools

- [Redis](https://redis.io/) — In-memory store whose GEOADD and GEOSEARCH commands use geohash-style encoding under the hood. · area: databases-orms
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — Key-value database named as having geohash support. · area: databases-orms
- [Cloud Firestore](https://firebase.google.com/docs/firestore) — Google's document database, named as supporting geohash queries. · area: databases-orms
- [MySQL](https://www.mysql.com/) — Relational database with built-in geohash functions. · area: databases-orms

## Worth learning next

- Redis GEOSEARCH for a "nearby drivers" endpoint in Node.js, with TTL-based expiry of stale locations.
- PostGIS and Uber's H3 hexagonal grid as alternatives to geohash for proximity search.

## Source

- Issue on the web: https://betterengineers.substack.com/p/geohashing-vs-quadtrees
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2ad4c4fece3311)
