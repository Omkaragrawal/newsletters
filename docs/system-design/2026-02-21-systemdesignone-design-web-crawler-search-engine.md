---
title: "System Design Interview: Design Web Crawler and Search Engine"
source: "The System Design Newsletter"
date: 2026-02-21
topic: system-design
tags: [system-design-interview, web-crawler, bloom-filters, deduplication, rate-limiting, orchestration]
link: "https://newsletter.systemdesign.one/p/web-crawler-system-design"
gmail_thread: "19c8005bba4f31f3"
---

## Summary

Guest post by Mandeep Singh (co-author of O'Reilly's System Design on AWS) that designs a Google-style search system as two parts: a web crawler and a search engine. The free part covers requirements, back-of-the-envelope scale, and the full crawler: a Mercator-style URL frontier with priority and politeness queues, URL and content deduplication, robots.txt, storage choices and how to coordinate the components. The search-engine half (indexing and query serving) is behind the paywall.

## Key takeaways

- Scale estimate: 200 million active sites × 50 pages ≈ 10 billion pages; at 2 MB each that is about 20 PB of raw pages, while search traffic is about 8.5 billion queries a day, roughly 100,000 per second.
- URL frontier: front queues hold priority levels (picked by weighted round-robin), back queues map one host each, and a min-heap of next-allowed fetch times enforces politeness per host.
- Make politeness adaptive: slow down on HTTP 429, back off longer on 5xx, and limit by IP as well as host, because many domains share one IP behind shared hosting or CDNs.
- Deduplicate URLs before fetching (shared key-value store sharded by consistent hashing, with a Bloom filter to save memory, accepting a few false "seen" answers) and deduplicate content after fetching with a SimHash fingerprint; honour rel=canonical.
- Store raw pages in an object store such as S3 and per-URL metadata (content location, last crawl time, status) in a sharded key-value store; no joins are needed.
- Use an orchestrator rather than direct calls or pure choreography for the crawl pipeline: it gives end-to-end tracking, retries, pausing unhealthy components and scheduling recrawls.

## Links

- [Mercator: A scalable, extensible Web crawler](https://courses.cs.washington.edu/courses/cse454/13wi/papers/mercator.pdf) — Heydon and Najork's paper on the Mercator crawler, whose two-stage front/back queue frontier the design borrows. (not read: fetch limit)
- [IRLbot: Scaling to 6 billion pages and beyond](https://s1.irl.cs.tamu.edu/people/hsin-tsang/papers/www2008.pdf) — Paper with disk-based algorithms for URL uniqueness and politeness that avoid the disk bottlenecks of FIFO frontiers at very large scale. (not read: fetch limit)
- [SimHash](https://en.wikipedia.org/wiki/SimHash) — Locality-sensitive hashing technique that gives similar documents similar fingerprints, used for near-duplicate page detection. (not read: fetch limit)
- [How to specify a canonical URL with rel="canonical"](https://developers.google.com/search/docs/advanced/guidelines/duplicate-content) — Google's guide to telling search engines which URL is the preferred one for duplicated content. (not read: fetch limit)
- [A peek behind Colossus, Google's file system](https://cloud.google.com/blog/products/storage-data-transfer/a-peek-behind-colossus-googles-file-system) — Google Cloud's overview of Colossus, the distributed storage system that replaced GFS. (not read: fetch limit)
- [System Design on AWS (O'Reilly)](https://www.oreilly.com/library/view/system-design-on/9781098146887/) — The book by Jayanth Kumar and Mandeep Singh whose chapter 15 this post is based on. (not read: fetch limit)

## Packages and tools

- [Amazon S3](https://aws.amazon.com/s3/) — Durable object store suggested for raw crawled pages. · area: devops-infra
- [SerpApi](https://serpapi.com) — Hosted search-results API returning JSON (issue partner). · area: http-networking

## Worth learning next

- Implementing a per-host token bucket plus a min-heap scheduler in Node.js for any polite outbound fetcher (webhooks, scrapers).
- Bloom filter sizing (false-positive rate vs memory) and where Redis Bloom fits.
- Inverted indexes and query serving, the paywalled second half, from another source.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/web-crawler-system-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c8005bba4f31f3)
