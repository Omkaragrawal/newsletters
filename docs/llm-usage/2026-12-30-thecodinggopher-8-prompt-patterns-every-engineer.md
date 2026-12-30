---
title: "8 Prompt Patterns Every Engineer Should Know"
source: "The Coding Gopher"
date: 2026-12-30
topic: llm-usage
tags: [prompt-engineering, prompt-caching, structured-outputs, chain-of-thought, few-shot]
link: "https://thecodinggopher.substack.com/p/prompt-patterns-every-engineer-should-know"
gmail_thread: "1a2c39ba2467af03"
---

## Summary

Part 3 of The Coding Gopher's AI Engineer's Field Guide collects eight prompt patterns that each have a measured result behind them, from a paper, a benchmark or a provider's own tests. It covers tagging inputs, few-shot examples, ordering long documents before the question, avoiding the middle of long contexts, chain of thought, self-consistency voting, schema-enforced output and prefix caching. It closes with a reminder to test prompts like code against a small fixed set of real inputs.

## Key takeaways

- Put fixed content first and changing content last to get prompt caching: Anthropic bills cached tokens at about 10% of input price (a 100k-token book cut time to first token from 11.5 s to 2.4 s), OpenAI caches automatically from 1,024 tokens, and a timestamp or user name at the top breaks the whole prefix.
- Keep the key fact out of the middle: in "Lost in the Middle", GPT-3.5 with the answer document first scored 75.8%, in 10th of 20 places 53.8%, below the 56.1% it got with no documents at all. Rerank so the best chunk sits at an edge.
- Put long documents above the question; Anthropic reports up to 30% better answers with the query at the end, especially with several documents.
- Wrap each input in its own named tag (`<email>`, `<document index="1">`) and point instructions at the tag, but treat tags as a boundary, not a security wall — anything harmful still needs a check in code.
- Use enforced schemas, not "reply in JSON": OpenAI's structured outputs hit 100% schema compliance versus 93% without; enums are the cheapest win, but a valid shape can still hold a wrong value.
- Steps before the answer (chain of thought took PaLM 540B from 17.9% to 56.9% on GSM8K) and majority vote over samples (56.5% to 74.4% with 40 samples) help on short, checkable answers; reasoning models already think, so "step by step" adds little there.
- Two or three varied examples, including an edge case, teach format faster than rules; uniform examples teach their quirks too.

## Links

- [8 Prompt Patterns Every Engineer Should Know](https://thecodinggopher.substack.com/p/prompt-patterns-every-engineer-should-know) — The post itself, read from the email; course and referral links are left out.
- The AI Engineer's Field Guide, all parts — Index of the series; the next part is on MCP. (not read: from issue text; redirect-only link)
- Anthropic prompting docs on XML tags and long-context order — Recommends one tagged document per file with its source, long documents at the top and the query last. (not read: from issue text; redirect-only link)
- GPT-3 paper (Language Models are Few-Shot Learners) — TriviaQA rose from 64.3% zero-shot to 68.0% one-shot and 71.2% few-shot for the 175B model. (not read: from issue text; redirect-only link)
- Lost in the Middle (Liu et al., 2023) — Accuracy drops when the relevant document sits mid-context rather than at either end. (not read: from issue text; redirect-only link)
- Chain-of-thought prompting (Wei et al., 2022) — Showing worked steps in examples tripled GSM8K accuracy for PaLM 540B. (not read: from issue text; redirect-only link)
- Self-consistency (Wang et al., 2022) — Sampling many reasoning chains and voting on the final answer beats a single chain. (not read: from issue text; redirect-only link)
- OpenAI Structured Outputs — Constrains output to a supplied JSON Schema; refusals and token-limit cut-offs can still break it. (not read: from issue text; redirect-only link)
- Anthropic prompt caching pricing — Cached reads at about 10% of input price, cache writes at 25% more, with a 5-minute default lifetime. (not read: from issue text; redirect-only link)
- OpenAI prompt caching — Automatic caching of repeated prefixes from 1,024 tokens. (not read: from issue text; redirect-only link)

## Packages and tools

- [Anthropic API](https://docs.anthropic.com/) — Claude API; `cache_control` breakpoints mark the cached prefix. · area: ai-llm
- [OpenAI API](https://platform.openai.com/docs) — Structured Outputs and automatic prompt caching. · area: ai-llm

## Worth learning next

- Reorder a real system prompt so all static parts come first, then measure cache hit rate and latency.
- Build a 20 to 30 case regression set for one prompt and run it in CI on every prompt or model change.
- Check where your retriever's answering chunk lands among top-k results and test adding a reranker.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/prompt-patterns-every-engineer-should-know
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2c39ba2467af03)
