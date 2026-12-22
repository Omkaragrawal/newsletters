---
title: "Genie Session Recap: Using Google's Antigravity to Search for Beauty"
source: "Software Design: Tidy First?"
date: 2026-12-22
topic: llm-usage
tags: [coding-agents, code-quality, refactoring, rust, b-tree]
link: "https://newsletter.kentbeck.com/p/genie-session-recap-using-googles"
gmail_thread: "1a29ba64c30d884e"
---

## Summary

Recap of a live session (about 300 people, 66-minute recording) in Kent Beck's series on making coding agents serve human needs; this one was the need to experience beauty in code. The group used an agent in Google Antigravity to tour his sixth Rust B+ tree, which beats the standard library's BTreeMap, asking it to find both the most beautiful and the ugliest parts, then cleaned up the ugliest. It follows the earlier "Human Need: Beauty" post.

## Key takeaways

- Ask the agent "What's the ugliest code left in this codebase?" instead of asking it to lecture on aesthetics; it pointed straight at nested drop-guard code, which was then replaced by two small top-level primitives.
- Prototype a future tool by having today's agent simulate it: here, an agent as a guide to beauty and ugliness in a codebase.
- Quarantine dangerous code in one module: all unsafe raw-pointer math lives in a single node module and is forbidden elsewhere.
- Make the common case fast: leaf inserts skip parent-split tracking because a leaf isn't full 19 times out of 20.
- Get subtle boundary cases right once: one small register-sized cursor wrapped by thin permission types means five edge cases live in one place.
- Agent work can drain you: slow responses break flow and invite multitasking, and arguing with the agent about whether it "did the thing" costs more than writing it by hand.

## Links

- [Genie Session Recap: Using Google's Antigravity to Search for Beauty](https://newsletter.kentbeck.com/p/genie-session-recap-using-googles) — The recap post with the session recording; no other content links in the email. (not read: from issue text)

## Packages and tools

- [Google Antigravity](https://antigravity.google/) — Google's agent-first IDE where agents plan changes, write code, run commands and verify in a browser; used for the session (and the month's sponsor). · area: ai-llm

## Worth learning next

- Add a "find the ugliest code" pass to your agent workflow on a Node.js service, and tidy one item per session.
- B+ tree internals (node layout, splits, range iteration) as background for database index behaviour.

## Source

- Issue on the web: https://newsletter.kentbeck.com/p/genie-session-recap-using-googles
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29ba64c30d884e)
