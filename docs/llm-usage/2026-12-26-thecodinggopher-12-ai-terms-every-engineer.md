---
title: "12 AI Terms Every Engineer Should Know"
source: "The Coding Gopher"
date: 2026-12-26
topic: llm-usage
tags: [llm-fundamentals, tokens, rag, quantization, fine-tuning, mcp]
link: "https://thecodinggopher.substack.com/p/ai-terms-every-engineer-should-know"
gmail_thread: "1a2afcf69f842187"
---

## Summary

A free Christmas special that defines twelve terms (token, context window, temperature, embedding, hallucination, RAG, tool call, agent, MCP, fine-tuning, distillation, quantization), each with one worked example, several run on the small open model Qwen2.5-Coder 1.5B. Each entry ends with the practical consequence for an engineer, and the post closes with a "which fix do you need" map that says to try the cheapest fix first.

## Key takeaways

- Agent loops are quadratic in input cost: every step resends the whole conversation, so a loop starting at 2,000 tokens and growing by 1,000 per step has sent about 230,000 input tokens after 20 steps, not 40,000; give it a step limit and a check it cannot edit.
- Low temperature means the likeliest answer, not the correct one; at 0.2 "Python" took nearly all of the probability after "My favourite programming language is", at 1.5 it fell to 46%.
- When a RAG app answers badly, inspect the retrieved passage before touching the prompt: if the wrong page came back, no prompt will save it. Embeddings are weak on exact strings such as order numbers and error codes, so good search mixes keyword and vector retrieval.
- Tool calls: validate the model's arguments like user input, trim results (you pay for every token returned), and keep permissions in code with a human confirm for anything that deletes or pays.
- MCP turns N apps times M tools of glue code into N plus M (3 + 3 = 6 instead of 9), but does not make a server safe: its output enters the context and can carry injected instructions, so add servers like dependencies, few and least-privilege.
- Order of fixes: better prompt, then in-prompt examples, then RAG for facts, and only then fine-tuning for style; DistilBERT is the classic distillation result (40% smaller, 60% faster, 97% of BERT's understanding), and 4-bit quantization shrinks a 7B model from about 14 GB to about 3.5 GB.

## Links

- OpenAI: what are tokens — Explains tokenisation and the rule of thumb of about 4 characters per English token. (not read: from issue text; redirect-only link)
- Claude docs: context windows — Documents context window sizes, cited for most Claude models holding 1 million tokens. (not read: from issue text; redirect-only link)
- OpenAI docs: embeddings — Embedding API docs; the small model returns 1,536 numbers per text. (not read: from issue text; redirect-only link)
- Lewis et al., 2020: retrieval-augmented generation — The original RAG paper. (not read: from issue text; redirect-only link)
- Anthropic: building effective agents — Distinguishes agents (model decides the steps) from workflows with predefined steps. (not read: from issue text; redirect-only link)
- Anthropic: introducing MCP — Announcement of the Model Context Protocol, November 2024. (not read: from issue text; redirect-only link)
- OpenAI docs: supervised fine-tuning — Advises starting with about 50 good examples; per the post it also notes self-serve fine-tuning closed on December 15. (not read: from issue text; redirect-only link)
- Sanh et al., 2019: DistilBERT — The distillation paper behind the 40% smaller, 60% faster, 97% retained result. (not read: from issue text; redirect-only link)
- Dettmers and Zettlemoyer, 2022: the case for 4-bit precision — Large study finding 4-bit quantization the best size and quality trade almost everywhere. (not read: from issue text; redirect-only link)
- One-page cheat sheets — The author's free set of one-page visuals on Git, Linux, SQL, caching and system design interviews. (not read: from issue text; redirect-only link)

## Packages and tools

- [Qwen2.5-Coder](https://github.com/QwenLM/Qwen2.5-Coder) — Small open code model (1.5B used here) run locally for the post's token, temperature and hallucination examples. · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Open standard for connecting apps to tools and data through one plug shape. · area: ai-llm

## Worth learning next

- Measure token growth in your own agent loop and add compaction plus a hard step and cost limit.
- Hybrid search (BM25 plus embeddings) for a RAG feature that must match IDs and error codes exactly.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/ai-terms-every-engineer-should-know
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2afcf69f842187)
