---
title: "Our Deep Dive is live again! (Deep Dive #02: Context Engineering)"
source: "newline"
date: 2026-04-01
topic: llm-usage
tags: [context-engineering, context-window, agent-memory, tool-calling, agent-design]
link: ""
gmail_thread: "19d456049f20dc51"
---

## Summary

newline announces its second AI Deep Dive video (16 minutes) on context engineering: controlling what an LLM sees when it decides. The mail summarises the video's three parts. Seven components compete for the same token budget in every context window; four failure modes break production systems (poisoning, distraction, confusion, clash); and four strategies, Write, Select, Compress and Isolate (WSCI), prevent them. Bigger windows (128K, 200K, 2M tokens) don't fix this because recall drops as token count grows ("context rot").

## Key takeaways

- Seven things share one token budget: system prompt, user input, conversation history, long-term memory, retrieved documents, tool definitions and output-format instructions; budget them deliberately.
- Exposing 3 relevant tools instead of 50 is reported to triple tool-selection accuracy; near-duplicate tool descriptions (send_email vs send_slack) cause "confusion" errors.
- Four failure modes: poisoning (a hallucination is treated as fact in later turns), distraction (long history makes the model repeat past actions), confusion (similar tools), clash (old memory contradicts new evidence).
- WSCI fixes: Write state outside the window (scratchpads, memory), Select only relevant documents and tools, Compress history and drop processed tool outputs (Claude Code auto-compacts at about 95% capacity), Isolate work into sub-agents with focused contexts.
- Larger context windows don't remove the need for this: recall accuracy falls as context grows.

## Worth learning next

- Implement Select for tools in a Node.js agent: retrieve a small tool subset per request with embeddings.
- Conflict resolution between long-term memory and fresh evidence (timestamps, recency rules).

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d456049f20dc51)
