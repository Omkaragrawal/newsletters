---
title: "What happens when the right answer changes?"
source: "newline"
date: 2026-12-08
topic: ai-engineering
tags: [rag, citations, index-freshness, evals]
link: "https://www.newline.co/@Dipen/building-an-enterprise-knowledge-base-with-rag-frameworks--579cbd77"
gmail_thread: "1a2555b8ba954cb2"
---

## Summary

A short lesson on testing a RAG knowledge assistant for stale answers. Ask a question your team already asked twice, where a guide still has an old setup command and a closed ticket explains the replacement, store each passage with its source and document version, and check that cited passages actually support the answer. Then update the guide, refresh the index and replay the question, using the cited version to tell whether the index or the document is at fault. It ends on choosing between scheduled refresh and streaming updates.

## Key takeaways

- Store every chunk with its source and document version: when a refresh still returns the old answer, an old version in the citation means a superseded entry survived (delete it), while the current version means the document itself is wrong (edit it).
- A right answer can cite a passage that does not support it, so read each cited excerpt; check that the citations back the reason as well as the command.
- If no source records why something changed, write that down before tuning retrieval.
- Test the gap before a scheduled refresh: with a 2 a.m. batch, an afternoon question can get yesterday's instructions with nothing in the answer saying so.
- Use a static index refreshed after each revision for docs that change between milestones; move to streaming updates only when mid-session edits are frequent enough to mislead someone.

## Links

- [Building an Enterprise Knowledge Base with RAG Frameworks](https://www.newline.co/@Dipen/building-an-enterprise-knowledge-base-with-rag-frameworks--579cbd77) — The full article behind this email; the public part frames RAG as looking up documents at question time and suggests testing on a corpus you know well. The email says it goes on to hybrid keyword plus vector search and why hiding a citation to a restricted document still leaves that passage in the prompt. (partly read: paywall)

## Worth learning next

- Hybrid search (BM25 plus vectors) so exact error strings like ECONNREFUSED and plain-language questions both retrieve the right passage.
- Access control in RAG: filter restricted documents before retrieval, not just in the displayed citations.
- Change-data-capture or webhook-driven index updates for frequently edited docs.

## Source

- Issue on the web: https://www.newline.co/@Dipen/building-an-enterprise-knowledge-base-with-rag-frameworks--579cbd77
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2555b8ba954cb2)
