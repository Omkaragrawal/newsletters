---
title: "How Distributed Systems Store Files: Databases, Object Storage, and the Trade-offs"
source: "Engineering at Scale (Animesh)"
date: 2026-03-22
topic: system-design
tags: [object-storage, s3, postgresql, system-design-fundamentals]
link: "https://engineeringatscale.substack.com/p/when-to-use-blob-storage-vs-database"
gmail_thread: "19d135a788c17818"
---

## Summary

A design walk-through for a file upload app (files with title, description and
category, plus a feed of recent uploads with previews). It starts with the naive
design of storing file bytes in the database (PostgreSQL `bytea`, MySQL BLOB, MongoDB
GridFS), lists why it breaks as traffic grows, then moves to the standard pattern of
metadata in the database and content in object storage uploaded through pre-signed
URLs. It closes with real cases where the database is still the better home for files
and a hybrid rule of thumb.

## Key takeaways

- Files in the database hurt at scale: big rows raise memory use and slow queries, app servers that proxy bytes run out of memory, field limits apply (PostgreSQL about 1 GB per field, MySQL about 4 GB), backups and replication slow down, and storage costs roughly 5 to 20x more than blob storage.
- Standard pattern: store metadata plus a `file_path` reference in the database, return a pre-signed URL, and let the client upload straight to S3; reads also bypass the backend (and can go through a CDN).
- The price is consistency: metadata and content can drift, so you need retries, cleanup of orphans and reconciliation, and two backup regimes.
- Keep files in the database when atomicity matters (receipts and invoices created in the same transaction as a payment), when files are small and rarely read (config files), or when built-in encryption, access control and audit logging are required (regulated systems).
- Social media media (images, video, files over 100 MB via multipart upload) belongs in object storage; many systems run a hybrid and decide by size, access pattern, consistency need and operational cost.

## Packages and tools

- [Amazon S3](https://aws.amazon.com/s3/) — Object storage used for file content, with pre-signed URLs and multipart uploads. · area: devops-infra
- [PostgreSQL](https://www.postgresql.org/) — Relational database; `bytea` column type for binary data in the naive design. · area: databases-orms
- [MongoDB GridFS](https://www.mongodb.com/docs/manual/core/gridfs/) — MongoDB's way of storing large files in chunks inside the database. · area: databases-orms

## Worth learning next

- S3 pre-signed PUT and POST URLs from a Node.js API with the AWS SDK v3, plus S3 event notifications to confirm uploads.
- Handling failed or abandoned uploads: pending metadata states, lifecycle rules and orphan sweeps.

## Source

- Issue on the web: https://engineeringatscale.substack.com/p/when-to-use-blob-storage-vs-database
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d135a788c17818)
