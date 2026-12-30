---
title: "RAG System Design: 10 Production Problems and How Senior Engineers Solve Them"
source: "System Design Nuggets"
date: 2026-12-29
topic: ai-engineering
tags: [rag, chunking, retrieval, hybrid-search, rag-evaluation]
link: "https://designgurus.substack.com/p/rag-system-design-10-production-problems"
gmail_thread: "1a2c28acbb459565"
---

## Summary

Ten problems that show up after a RAG demo goes to production, in the order they tend to appear, told through an insurance claims assistant over 200,000 documents that months after launch says basements are covered, quotes a replaced policy and shows a contractor a managers-only document, and a newer model doesn't help. The email carries the first three (diagnosing which stage failed, chunks that cut rules in half, follow-up questions that aren't searchable); the rest (stale answers, access leaks, slow replies and more) is behind the paywall.

## Key takeaways

- Diagnose before you tune: collect about 100 bad answers and, for each, ask "was the correct passage in what we sent the model?" If not, no prompt or model change will fix it; if yes, the problem is downstream of search. Upgrading the model barely moved the claims assistant.
- Log every request with the question, the retrieved passages, each document's version and the final answer, so bug reports aren't guesswork, and protect those logs as carefully as the documents, since they show who could read what.
- Chunk where the document splits (headings, paragraphs, table rows), not every N characters, and attach context (document title, section name) to each chunk; repeat table headers in every chunk so a row like "Basement, No, $0" keeps its meaning.
- Search small, read large: match on short precise chunks, then hand the model the whole surrounding section.
- Rewrite follow-ups into standalone questions with a small model ("What about boats?" becomes "Is water damage covered for boats?") before searching, log both versions, and send the original question to the answering model; add keyword search for exact codes and names like "form C-117", which semantic search handles poorly.

## Links

- [RAG System Design: 10 Production Problems](https://designgurus.substack.com/p/rag-system-design-10-production-problems) — The full post with all ten problems; the email stops after problem 3. (not read: from issue text)

## Worth learning next

- Building a retrieval eval set (question, expected passage) to measure recall separately from answer quality.
- Enforcing document-level access control in the retriever (filtering by user permissions before ranking), which the paid part covers as leaks.

## Source

- Issue on the web: https://designgurus.substack.com/p/rag-system-design-10-production-problems
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2c28acbb459565)
