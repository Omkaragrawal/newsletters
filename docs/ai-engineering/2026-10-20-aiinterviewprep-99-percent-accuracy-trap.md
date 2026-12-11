---
title: "Advanced NLP Interview #6 - The 99% Accuracy Trap"
source: "AI Interview Prep"
date: 2026-10-20
topic: ai-engineering
tags: [tool-calling, structured-output, interview-prep, reliability]
link: "https://aiinterviewprep.substack.com/p/advanced-nlp-interview-6-the-99-accuracy"
---

## Summary

If a model gets each token of a tool call right 99% of the time, a 300-token JSON call succeeds only about 5% of the time, because sequence probability is the product of per-token probabilities (0.99^300 is roughly 0.05). The interview point is to fix the system rather than the model: per-token accuracy is the base, the number of tokens that can fail is the exponent, and senior engineers shrink the exponent. Errors also concentrate in a few high-entropy tokens such as argument values, IDs and free text, not in braces and keys.

## Key takeaways

- Constrained decoding compiles the JSON schema into a grammar and masks invalid tokens, so syntax errors drop to zero; it does not make the values correct.
- Shrink the generated surface: short keys, enums instead of free text, server-side defaults. Every token the model doesn't write can't fail.
- Pass pointers, not payloads: let the model reference an item already in context (for example `"ref": 3`) instead of retyping a UUID or address, and resolve it in code.
- Decompose the call: pick the tool first, then fill the arguments, two short decisions instead of one long one.
- Validate against the schema and retry with the exact error message fed back to the model, turning hard failures into recoverable ones.

## Worth learning next

- Structured outputs / grammar-constrained decoding in the LLM APIs you use
- Designing tool schemas with enums and ID references for agent tools
