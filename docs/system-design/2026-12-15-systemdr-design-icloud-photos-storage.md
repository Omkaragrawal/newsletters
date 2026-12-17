---
title: "Design iCloud Photos / Photo Storage Service - Walkthrough"
source: "systemdr"
date: 2026-12-15
topic: system-design
tags: [object-storage, image-processing, cdn, kafka, interview-prep]
link: "https://systemdr.systemdrd.com/p/design-icloud-photos-photo-storage"
gmail_thread: "1a277c14c19c9db6"
---

## Summary

A short system design walkthrough opener for a photo storage service like iCloud Photos: it is Dropbox-style file sync plus large files (2 to 20 MB), thousands per user and a grid view that must show 100+ thumbnails in under 500 ms. The emailed part covers only step 1, the thumbnail problem, solved by generating several resolutions asynchronously on upload; the rest of the walkthrough is sold separately.

## Key takeaways

- Generate several renditions on upload (about 10 KB thumbnail at 200x200, about 100 KB preview at 800x600, plus the original), store each separately in S3 with its own CDN URL, and have the grid fetch thumbnails only; the full photo loads on tap.
- Serving originals for a 100-photo grid would mean 500+ MB per page load, which is why thumbnails are a separate asset, not a resize at read time.
- Do transcoding asynchronously: upload to S3, publish an event to Kafka, let workers create renditions, upload them and update the metadata record with the thumbnail and preview URLs.

## Links

- [Design iCloud Photos / Photo Storage Service - Walkthrough](https://systemdr.systemdrd.com/p/design-icloud-photos-photo-storage) — The walkthrough itself, with no outbound content links; the email carries only the opening and the thumbnail step, followed by an ad for the author's question vault. (not read: from issue text)

## Packages and tools

- [Amazon S3](https://aws.amazon.com/s3/) — Object storage for originals and renditions · area: devops-infra
- [Apache Kafka](https://kafka.apache.org/) — Queue between upload and the transcoding workers · area: messaging-queues

## Worth learning next

- Image processing workers in Node.js with sharp, fed from Kafka or SQS
- S3 event notifications and presigned uploads
- Content-hash dedupe for uploaded files

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/design-icloud-photos-photo-storage
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a277c14c19c9db6)
