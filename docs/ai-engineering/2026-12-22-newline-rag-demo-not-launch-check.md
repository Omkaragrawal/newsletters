---
title: "Your RAG demo is not a launch check"
source: "newline"
date: 2026-12-22
topic: ai-engineering
tags: [rag, evals, access-control, citations, latency]
link: "https://www.newline.co/@Dipen/production-rag-readiness-checklist-check-permissions-freshness-retrieval-latency-and-citations-before-launch--83b4634c"
gmail_thread: "1a29d3d9943d0090"
---

## Summary

A production-readiness checklist for RAG: launch only when five pass/fail gates (permissions, freshness, retrieval, latency, citations) clear numeric thresholds, each backed by recorded evidence. Each gate is a release decision: a failure blocks launch or triggers a rollback to the last passing version, and an untested gate counts as failed. The email is a condensed version of the full article.

## Key takeaways

- Treat RAG launch as five pass/fail gates with recorded evidence (permissions, freshness, retrieval, latency, citations), and count any untested gate as failed.
- Check permissions at every stage (retrieval, reranking, parent expansion, caching, prompt assembly): expanding an authorised chunk to its parent document can pull restricted text into the prompt. Test by asking the same question from two accounts with different access; one leak blocks release.
- Prove freshness with user-visible probes, not a green ingestion dashboard: change a fact and query it, delete a file and query its distinctive wording after invalidating caches.
- Measure recall per tenant on a labelled question set; one aggregate score lets a big tenant hide another's missing evidence. Compare keyword, vector and hybrid under real metadata filters.
- Set separate p95 limits for first token and final token, measured end to end (stage percentiles don't add up), and price the full request since retrieved tokens add input cost; roll back if either p95 fails two consecutive 10-minute windows.
- Every factual claim must cite a chunk that supports it and that the user can access; use per-request traces to tell retrieval misses from prompt-assembly or generation failures.
- Rolling an index back to an older snapshot can bring deleted documents back.

## Links

- [Production RAG readiness checklist: check permissions, freshness, retrieval, latency and citations before launch](https://www.newline.co/@Dipen/production-rag-readiness-checklist-check-permissions-freshness-retrieval-latency-and-citations-before-launch--83b4634c) — The full article, including how to avoid resurrecting deleted documents on index rollback and rerunning the two-account test with a warm cache and after access is revoked. (not read: from issue text)

## Worth learning next

- Add tenant and ACL metadata to every chunk in a Node.js RAG service and re-check it after reranking, parent expansion and cache hits.
- Build a deletion-propagation probe (delete, invalidate, query) and run it in CI before each index release.

## Source

- Issue on the web: https://www.newline.co/@Dipen/production-rag-readiness-checklist-check-permissions-freshness-retrieval-latency-and-citations-before-launch--83b4634c
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29d3d9943d0090)
