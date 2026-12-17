---
title: "Make your PDF citations earn their links"
source: "newline"
date: 2026-12-04
topic: ai-engineering
tags: [rag, grounding, hallucination, evals, document-parsing]
link: "https://www.newline.co/@Dipen/build-a-rag-app-that-answers-questions-with-pdf-page-citations--1c8cd3ab"
gmail_thread: "1a240c216fc325d4"
---

## Summary

A guide to page-level citations in a RAG app over PDFs: a citation should pass the test "which line backs this answer?". Store document ID, filename and page with every extracted passage, have the model write one claim per sentence with source IDs and a verbatim supporting quote, then check markers and quotes in code before showing links. It also covers when a single search misses half of a two-part question and how to say "no supporting passage" honestly. The full article (diagram indexing, a CLI and a browser demo) is on newline.

## Key takeaways

- A page number makes an answer look checked even when it isn't; make every citation pass an evidence check: does the cited passage contain the quoted words, and do they support the claim?
- Build links from stored records (doc ID + filename + page), not model output; PyMuPDF pages are 0-indexed, so display page index 0 as page 1; filenames can collide, so key on the doc ID.
- Ask for one claim per sentence, each ending with per-query source IDs, plus a word-for-word quote per ID; validate with a regex that every sentence has a marker and every marker was actually retrieved.
- Normalise whitespace before matching quotes (PDF line breaks), and log quote mismatches separately from missing or invented source IDs.
- For two-part questions (lesson pattern + capstone requirement), run separate searches; raising top-k can still return only the higher-ranked half.
- Track citation precision and answer relevance on a fixed question set: good citations but off-point answers → fix the prompt; fluent answers on tangential pages → fix retrieval; change one side at a time.
- Test a diagram-only question: a text-only index should say it found no supporting passage instead of guessing.

## Links

- [Build a RAG app that answers questions with PDF page citations](https://www.newline.co/@Dipen/build-a-rag-app-that-answers-questions-with-pdf-page-citations--1c8cd3ab) — The full article; the public teaser only confirms PyMuPDF for extraction and the flag-when-unsupported goal, the rest (figure indexing, CLI, demo) is for subscribers (not read: paywall).

## Packages and tools

- [PyMuPDF](https://pymupdf.readthedocs.io/) — Python PDF library used to extract text with page indexes (0-based) · area: ai-llm

## Worth learning next

- Citation verification as a post-processing step in a Node.js RAG API (quote matching, marker validation).
- Multi-query retrieval for compound questions.

## Source

- Issue on the web: https://www.newline.co/@Dipen/build-a-rag-app-that-answers-questions-with-pdf-page-citations--1c8cd3ab
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a240c216fc325d4)
