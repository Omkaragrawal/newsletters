---
title: "Coding Challenge #138 - DMB"
source: "Coding Challenges"
date: 2026-09-26
topic: databases
tags: [coding-challenge, key-value-store, hashing, storage-engines]
link: "https://codingchallenges.substack.com/p/coding-challenge-138-dmb"
gmail_thread: "1a0dcc217ec78bc4"
---

## Summary

This week's challenge is to build your own DBM, the 1979 Unix key-value database library by Ken Thompson whose descendants (ndbm, gdbm, Berkeley DB) still sit inside mail servers and Apache modules. The steps go from an in-memory hash table to extendible hashing, an on-disk bucket format with overflow buckets, `firstkey`/`nextkey` iteration, a reorganise (compaction) step, and finally a `ccdbm` CLI with stats. (The subject line says "DMB" and the body "#139 - DBM"; it is the same challenge.) A sponsor section promotes Kestra's Hacktober event.

## Key takeaways

- Extendible hashing grows on demand: a directory indexed by the top bits of the hash points to fixed-size buckets; when a bucket overflows it splits and its local depth rises, and only when local depth equals global depth does the directory double. Nothing is ever fully rehashed.
- Lookups stay at about one or two disk reads regardless of size: directory then bucket.
- On disk, each bucket needs a header (local depth, entry count) plus offsets/lengths for variable-size records; overflow buckets handle entries that still do not fit after splitting.
- Durability trade-off: flush after every mutation for correctness first, add buffered writes later.
- Deletes leave empty slots; iteration skips them, and a reorganise rebuilds into a fresh file to reclaim space and remove overflow buckets.
- Stretch goals: binary keys/values via hex, batch mode, benchmarks against gdbm or Berkeley DB, comparing djb2/FNV-1a/MurmurHash3 distribution, TTL expiry.

## Links

- [Coding Challenge #138 - DBM](https://codingchallenges.substack.com/p/coding-challenge-138-dmb) — The challenge itself; its links to an extendible hashing explainer and the shared-solutions repo were tracking redirects that could not be resolved.

## Packages and tools

- [GNU dbm (gdbm)](https://www.gnu.org.ua/software/gdbm/) — Reference DBM implementation; `gdbmtool` is used to explore store/fetch/list/delete before coding. · area: databases-orms

## Worth learning next

- How Postgres hash indexes and LSM-tree engines compare to extendible hashing.
- Building the challenge in Node.js with `fs` file handles and `Buffer` for the binary bucket format.

## Source

- Issue on the web: https://codingchallenges.substack.com/p/coding-challenge-138-dmb
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0dcc217ec78bc4)
