---
title: "AI Agent Engineering Interview #10 - The Prompt Boundary Tokenizer Trap"
source: "AI Interview Prep"
date: 2026-09-29
topic: ai-engineering
tags: [tokenization, code-completion, evaluation, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-10"
gmail_thread: "1a0ec785a30ffc01"
---

## Summary

An interview question: a code tokenizer retrained to merge across whitespace makes sequences ~40% shorter and lowers held-out loss, so why could IDE autocomplete get worse? Because loss is measured on finished files while autocomplete runs on half-typed code. Long merged tokens mean the cursor often lands mid-token (a split the model never saw in training), newline-plus-indent fusion removes clean stop points, and in Python fused indentation commits scope and code in one step.

## Key takeaways

- Compare tokenizers on bits-per-byte, not per-token loss, which isn't comparable across vocabularies.
- Evaluate at real cursor positions: cut files at random character offsets (mid-identifier, mid-line, after indentation) and score exact match and edit similarity against the old tokenizer.
- Measure how often single-line completions stop cleanly at the line end.
- Check round-trip fidelity (`decode(encode(x)) == x`) for tabs, mixed indentation and trailing whitespace.
- Token healing (back off the last prompt token and constrain the next token to match typed text) fixes the mid-token problem but adds latency on every keystroke.

## Links

- [AI Agent Engineering Interview #10](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-10) — the post itself.

## Worth learning next

- How BPE merges are learned and why pre-tokenization rules split on whitespace.
- Fill-in-the-middle training for code models.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-10
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ec785a30ffc01)
