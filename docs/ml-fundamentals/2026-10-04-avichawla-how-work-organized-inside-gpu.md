---
title: "How Work is Organized Inside a GPU"
source: "Daily Dose of Data Science"
date: 2026-10-04
topic: ml-fundamentals
tags: [gpu, cuda, structured-output, decision-models, document-extraction]
link: "https://blog.dailydoseofds.com/p/how-work-is-organized-inside-a-gpu"
gmail_thread: "1a103c32ee5405a5"
---

## Summary

Three items. A short pointer to Lift, an open-weights model that turns a PDF or image plus a JSON schema into matching JSON in one pass. A walkthrough of the GPU work hierarchy, from kernel to grid, blocks, warps and threads on streaming multiprocessors. And a comparison of three output contracts for LLM calls: free-text decoding, schema-constrained structured output, and scoring a fixed set of candidate answers.

## Key takeaways

- A kernel launch creates a grid; the grid splits into thread blocks that each stay on one SM (sharing fast shared memory); blocks split into warps of 32 threads that run the same instruction on different data.
- Branch divergence inside a warp is costly: each path runs separately with the other threads masked off.
- GPUs hide memory latency rather than remove it: when a warp stalls on memory, the scheduler switches to another resident warp at almost no cost. Too few blocks leave SMs idle; too few resident warps leave nothing to switch to.
- For fixed-choice decisions (routing, classification, policy checks), scoring the allowed candidates returns a label plus a probability distribution directly, with nothing to parse.
- Structured output still decodes token by token but masks illegal tokens so the schema holds; use it when values are unknown or nested (tool arguments). Use free text only when you need newly written prose.
- Lift claims 90.2% field accuracy across 11,000 fields with a 9B model, returns null instead of inventing missing values, and can be self-hosted with vLLM.

## Links

- [Lift on GitHub](https://github.com/datalab-to/lift) — Open-weights schema-guided document extraction model. (not read: from issue text)

## Packages and tools

- [Lift](https://github.com/datalab-to/lift) — Model that extracts JSON matching a supplied schema from PDFs and images, reading all pages in one pass. · area: ai-llm

## Worth learning next

- Constrained decoding and JSON schema output in Node.js LLM clients
- Replacing an LLM classification call with a small classifier and calibrated thresholds

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-work-is-organized-inside-a-gpu
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a103c32ee5405a5)
