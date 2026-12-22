---
title: "AI Agent Engineering Interview #11 - The Near-Duplicate Leakage Trap"
source: "AI Interview Prep"
date: 2026-09-30
topic: ai-engineering
tags: [data-leakage, evaluation, deduplication, code-models, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-11"
gmail_thread: "1a0f1bf4de920227"
---

## Summary

An interview question: a code model trained on scraped GitHub shows a big jump on a random 5% file-level holdout. The first suspect is not overfitting but leakage: GitHub is massively duplicated through forks, vendored libraries, near-identical files differing by a header or variable name, copied solutions, and sibling files from the same repo that share helpers and style. A random file split puts copies on both sides, so the test measures memorization.

## Key takeaways

- Near-deduplicate before splitting (MinHash + LSH); exact hashing misses most duplicates.
- Split by group (fork network or duplicate cluster), not by file or even by repo, so every copy lands on the same side.
- Add a time-based split: train on code before a cutoff and test on repos created after it.
- Bucket test examples by similarity to their nearest training neighbour; if the gain is only in the high-overlap bucket, it is memorization.

## Links

- [AI Agent Engineering Interview #11](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-11) — the post itself.

## Worth learning next

- MinHash and locality-sensitive hashing for near-duplicate detection.
- Group k-fold cross-validation.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-11
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f1bf4de920227)
