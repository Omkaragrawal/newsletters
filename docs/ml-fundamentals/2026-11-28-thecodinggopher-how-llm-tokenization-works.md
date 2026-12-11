---
title: "How LLM Tokenization Actually Works"
source: "The Coding Gopher"
date: 2026-11-28
topic: ml-fundamentals
tags: [tokenization, bpe, llm-fundamentals, token-costs]
link: "https://thecodinggopher.substack.com/p/how-llm-tokenization-actually-works"
---

## Summary

Explains how text becomes token ids before a model sees it, why subword tokenization beats characters or whole words, and how byte-pair encoding (BPE) builds a vocabulary by repeatedly merging the most frequent adjacent pair starting from 256 bytes. It then uses tokenization to explain familiar LLM quirks (letter counting, arithmetic, higher cost for non-English text) and the trade-offs of vocabulary size.

## Key takeaways

- Pipeline: split text into tokens, map to ids, look up rows in an embedding table; leading spaces belong to the following token.
- Rule of thumb for English: about 4 characters or 0.75 words per token; context limits and pricing are per token.
- Vocabulary sizes: GPT-2 ~50K, cl100k_base ~100K, o200k_base ~200K, Llama 3 128K (up from 32K).
- Letter counting fails because letters are hidden inside chunks; cl100k groups digits in chunks of up to three, so arithmetic is learned as patterns. Give models tools for exact work.
- Non-English text can cost much more: a short Hindi sentence was 17 tokens in cl100k versus 5 in o200k.
- Bigger vocabularies shorten sequences but enlarge embedding/output layers (200K x 4096 is ~800M parameters in input embeddings alone).
- Budget context with the model's real tokenizer (e.g. tiktoken), not len(text)/4.

## Worth learning next

- Counting tokens in Node.js (js-tiktoken or provider token-count endpoints) for context budgeting and cost estimates.
- How prompt formatting (JSON vs plain text, languages) changes token usage and cost.
