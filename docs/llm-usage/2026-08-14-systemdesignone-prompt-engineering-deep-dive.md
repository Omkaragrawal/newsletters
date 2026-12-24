---
title: "Prompt Engineering - A Deep Dive"
source: "System Design One"
date: 2026-08-14
topic: llm-usage
tags: [prompt-engineering, context-engineering, chain-of-thought, react, tool-calling]
link: "https://newsletter.systemdesign.one/p/prompt-engineering-guide"
gmail_thread: "1a001256424b72b3"
---

## Summary

A guest post by a data engineer on how to write prompts that leave the model less to guess, and why prompting is only one layer of a working AI system. The free part explains how a model reads a prompt (tokens, a fixed context window shared by prompt and answer, attention), in-context learning, treating a prompt as separate components, zero-, one-, few- and many-shot prompting, zero-shot chain of thought, and ReAct with a worked example that stops a search tool loop. The sections on reflection loops, context engineering, RAG, failure modes and the reusable prompt checklist are for paid subscribers, so this note covers only the free part. A webinar sponsor is left out.

## Key takeaways

- Fix a weak prompt component by component (instruction, context, specific facts, examples, output format) instead of rewriting the whole thing; a poor answer usually traces back to one missing or vague component.
- Relevance beats volume: prompt and response share one token budget, and once the model has what it needs, extra text competes for attention instead of helping.
- A few diverse examples beat many similar ones: if the examples never show sarcasm, the model has to guess on "Better late than never"; every example also costs context.
- Give tool-using prompts explicit decision rules: when to call the tool, state what is still missing before each call, judge whether each result answered it, change the query rather than repeat it, cap calls (for example 3), and say so plainly instead of guessing when the cap is hit.
- ReAct alternates reasoning and tool calls, with each result added to the context for the next step, so the model can fetch facts that live in a database instead of its weights.
- "Let's think step by step" (zero-shot chain of thought) helps on many reasoning tasks without examples, but more reasoning adds cost where the task doesn't need it.

## Worth learning next

- Structured outputs and function calling with JSON schema validation in a Node.js service.
- Context engineering for RAG: reranking, compression and how much retrieved text to include.
- Prompt-injection defences when a ReAct agent reads untrusted documents.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/prompt-engineering-guide
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a001256424b72b3)
