---
title: "System Design Interview: Design YouTube"
source: "The System Design Newsletter"
date: 2026-01-29
topic: system-design
tags: [system-design-interview, video-streaming, object-storage, pagination, cdn]
link: "https://newsletter.systemdesign.one/p/youtube-system-design"
gmail_thread: "19c0987e7ee38402"
---

## Summary

Issue #117 walks through the classic "design YouTube" interview question. It opens with the scale (500+ hours uploaded per minute, billions of streams a day, every upload turned into 6+ renditions and hundreds of segments) and then models the clarifying questions a candidate should ask, each paired with why the answer matters: 1M uploads/day, 100M DAU, a 100:1 read-to-write ratio, files up to 256 GB, 240p to 4K output, first frame under 500 ms, 10 to 30 minutes of acceptable processing time, eventual consistency for new uploads and 99.9% uptime, with livestreaming out of scope. It then lists functional and non-functional requirements and a REST API built around pre-signed upload URLs, a manifest-returning stream endpoint, a fire-and-forget watch-progress endpoint and cursor-paginated search. The rest of the post (high-level design, transcoding, storage, CDN and scaling) is behind the paywall and not covered here.

## Key takeaways

- Keep heavy bytes off the app servers: `POST /v1/videos` reserves an ID and returns a pre-signed blob-storage URL, so clients upload directly to S3 and the API only handles metadata.
- A 256 GB file limit forces multipart, chunked uploads with per-chunk retries and resumable sessions, so a dropped connection never loses progress.
- Playback returns metadata plus a manifest URL; the client does adaptive bitrate streaming from the CDN, which is how you hit a sub-500 ms first frame on varied networks.
- Watch-progress updates can reach millions of writes per second: send them fire-and-forget and store them in a high-write store such as DynamoDB, trading consistency for latency.
- Use cursor-based pagination (a `next_cursor` token) for search and comments; offset pagination degrades into "skip 10 million rows".
- Asking scale, read/write ratio, file size, latency and consistency questions up front is what justifies sharding, async processing and caching later in the interview.

## Worth learning next

- Adaptive bitrate streaming (HLS/DASH manifests and segment sizing) and how a transcoding pipeline fans one upload out into renditions, for example with a queue plus worker pool on Kubernetes.
- S3 multipart upload and pre-signed URLs from a Node.js backend (AWS SDK v3).
- Keyset (cursor) pagination in SQL and in DynamoDB.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/youtube-system-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c0987e7ee38402)
