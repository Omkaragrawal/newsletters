---
title: "AI Companies Are Now Destroying Books to Feed Models"
source: "Last Week in Plain English"
date: 2026-08-25
topic: ai-engineering
tags: [training-data, synthetic-data, watermarking, stack-overflow, ai-regulation, model-collapse]
link: "https://ipenewsletter.substack.com/p/ai-companies-are-now-destroying-books"
gmail_thread: "1a038459e37cf7c7"
---

## Summary

A weekly roundup built around one theme: the supply of human-written, pre-AI training data is drying up. Stack Overflow's monthly questions fell from about 207,000 in March 2014 to 1,442 in July 2026; Amazon was traced (via an AirTag hidden in a rare book) to a Las Vegas warehouse that cuts the spines off bulk-bought books to scan them for training; and Anthropic now watermarks Claude's text output worldwide with SynthID-style green/red token biasing to meet the EU AI Act's Article 50. A recurring "AI Trust Audit" asks five assistants which synthetic-data tools to use for fine-tuning a small open model and grades how current and useful each answer is. Short items cover a Codex prompt-cache billing bug on Bedrock, Go 1.27, MariaDB tuning for WordPress, a Zod schema-factory pattern and where AI citations come from on a page.

## Key takeaways

- New technical knowledge is leaving public, indexable places: Stack Overflow went from over 1.3M questions a year (2013 to 2022) to 109k in 2025 and 12.3k in the first seven months of 2026, so neither the forum nor a model trained on it will know a library released last month; check release notes, issues and source directly.
- The decline started before ChatGPT: the share of questions getting any answer fell from 99.9% (2008) to 79.6% (2022), and volume already dropped 39% from 2016 to 2022; LLMs accelerated an exodus caused by an unfriendly community.
- Statistical text watermarks work by nudging each token toward a key-derived "green" list; the bias is detectable over long passages, but the issue argues it must sometimes pick a worse word, and it also applies when Claude only proofreads your own text.
- EU AI Act Article 50 (enforceable 2 August 2026) requires machine-readable marks on generated content, with fines up to EUR 15M or 3% of global turnover; providers are applying it globally rather than per region.
- Pre-LLM books are valuable because they cannot be contaminated by model output (avoiding model collapse); a 2025 US ruling treated buy-scan-discard as fair use, but destructive scanning erases rare originals.
- For synthetic fine-tuning data, the best assistant answers split by data type and privacy needs: Distilabel or Magpie for instruction data, SDV or YData for open-source tabular, and a licence check before distilling another lab's model; LLM-generated rows break referential integrity in relational data.
- A Codex CLI regression on Amazon Bedrock missed the prompt cache and rewrote the prefix each turn, roughly quadrupling one user's bill: watch cache-read vs cache-write token counts on agent sessions.

## Links

### The Headlines

- [Stack Overflow's question collapse (coverage)](https://ppc.land/stack-overflow-drops-to-1-442-questions-in-july-down-99-from-2014-peak/) — Report on Stack Overflow logging 1,442 questions in July 2026, down about 99% from the 2014 peak, based on its public data. (not read: fetch limit)
- [The Great Unracking](https://stackoverflow.blog/2025/12/24/the-great-unracking-saying-goodbye-to-the-servers-at-our-physical-datacenter/) — Stack Overflow's December 2025 post saying goodbye to the servers in its physical datacenter after moving to the cloud. (not read: fetch limit)
- [404 Media: we tracked a shipment of rare books](https://404media.co/we-tracked-a-shipment-of-rare-books-it-ended-at-an-amazon-ai-training-facility) — The investigation that followed an AirTag in a bulk book order to Amazon's VGT3 scanning site, where spines are cut off and originals discarded. (not read: fetch limit)
- [Model collapse (Nature)](https://www.nature.com/articles/s41586-024-07566-y) — Research showing models trained recursively on generated data lose the tails of the original distribution and degrade. (not read: fetch limit)
- [Google Books](https://books.google.com) — Contrast case: books were scanned and the originals kept. (not read: fetch limit)
- [How Claude marks AI-generated content](https://support.claude.com/en/articles/16266773) — Anthropic Help Center article disclosing statistical text watermarks for models launched from 2 August 2026 and C2PA metadata on generated files. (not read: fetch limit)
- [EU AI Act Article 50](https://artificialintelligenceact.eu/article/50/) — The transparency article requiring providers to mark AI-generated content in a machine-readable way. (not read: fetch limit)
- [Claude text watermark (Anthropic)](https://www.anthropic.com/news/claude-text-watermark) — Anthropic's description of the mechanism, a variant of green/red token biasing keyed by a secret Anthropic holds. (not read: fetch limit)
- [SynthID-Text (Nature)](https://www.nature.com/articles/s41586-024-08025-4) — Google DeepMind's 2024 paper on scalable watermarking of LLM text by biasing token sampling. (not read: fetch limit)

### TidBits

- [Codex on Bedrock cache bug](https://github.com/openai/codex/issues/35300) — Reported regression where Codex CLI sessions on Amazon Bedrock miss the prompt cache and rewrite large parts of the prompt, inflating bills. (not read: fetch limit)
- [Go 1.27 release notes](https://go.dev/doc/go1.27) — Adds generic methods, encoding/json/v2, native UUIDs, post-quantum ML-DSA signatures, experimental SIMD, a goroutine-leak profiler and a size-specialised allocator said to cut small-object allocation cost by up to 30%. (not read: fetch limit)

## Packages and tools

- [SDV](https://github.com/sdv-dev/SDV) — Open-source Synthetic Data Vault for tabular and relational synthetic data. · area: ai-llm
- [distilabel](https://github.com/argilla-io/distilabel) — Framework for generating synthetic instruction and preference data with LLMs. · area: ai-llm
- [Magpie](https://github.com/magpie-align/magpie) — Method and code for extracting instruction data from aligned LLMs by prompting with only the chat template prefix. · area: ai-llm
- [MOSTLY AI](https://mostly.ai) — Synthetic structured-data platform; the issue says its brand was acquired by Syntho in June 2026. · area: ai-llm
- [Tonic.ai](https://www.tonic.ai) — Synthetic and de-identified test data for relational databases. · area: databases-orms
- [YData](https://ydata.ai) — Synthetic data plus data profiling. · area: ai-llm
- [NVIDIA NeMo](https://www.nvidia.com/en-us/ai-data-science/products/nemo/) — NVIDIA's AI platform, which includes the Data Designer tool for synthetic LLM and agent training data. · area: ai-llm
- [TRL](https://github.com/huggingface/trl) — Hugging Face library for supervised fine-tuning and RLHF-style training. · area: ai-llm
- [Unsloth](https://github.com/unslothai/unsloth) — Faster, lower-memory LLM fine-tuning. · area: ai-llm
- [Axolotl](https://github.com/axolotl-ai-cloud/axolotl) — Config-driven LLM fine-tuning toolkit. · area: ai-llm
- [LLaMA-Factory](https://github.com/hiyouga/LLaMA-Factory) — Unified fine-tuning tool for many open models. · area: ai-llm
- [Codex CLI](https://github.com/openai/codex) — OpenAI's terminal coding agent; hit by a Bedrock prompt-cache regression. · area: ai-llm
- [zod](https://www.npmjs.com/package/zod) — TypeScript schema validation; the tidbit shows a schema factory that injects tenant config into schemas. · area: data-validation
- [MariaDB](https://mariadb.org) — MySQL-compatible database; tuning its config cut a 3 GB WooCommerce site from 860 ms to 250 ms responses. · area: databases-orms

## Worth learning next

- Prompt caching on Bedrock and the Anthropic API: how prefixes are matched and how to monitor cache hit rates for agent workloads.
- Zod schema factories for multi-tenant validation in Node.js APIs.
- Where to find answers for fresh libraries: GitHub Discussions and issues, changelogs, and reading source.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/ai-companies-are-now-destroying-books
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a038459e37cf7c7)
