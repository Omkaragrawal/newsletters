---
title: "opus / codex | winner"
source: "Staying Ahead (Vaibhav Sisinty)"
date: 2026-02-09
topic: llm-usage
tags: [ai-code-review, claude-code, codex, model-comparison, concurrency]
link: "https://www.stayingahead.com/p/opus-codex-winner"
gmail_thread: "19c425d7e9791421"
---

## Summary

A hands-on comparison of Claude Opus 4.6 and GPT-5.3 Codex, released minutes apart on Feb 5, on the same code-review task. The author rebuilt the concurrency bugs from an earlier Swift test as about 500 lines of Python (asyncio, threads and shared mutable state) and gave both models the same spec. Both handled the architecture questions equally well; in the bug hunt Codex found more bugs (22 of 28) and Claude was more than twice as fast but found fewer (19 of 28), with no false positives from either. Running both caught all 28, which leads to the post's main point: use two models for review.

## Key takeaways

- Single-model review leaves bugs behind: Claude alone found 68% of the 28 seeded bugs, Codex alone 79%, both together 100%. Only 13 bugs were found by both; the 15 found by just one model are the ones that would ship.
- The winner depends on the language: in the earlier Swift test the result was different, because the same logical bug becomes a different problem in a different runtime and the model whose training fits that form does better.
- Claude's unique finds were Python-runtime specific (`__del__` touching shared state from the GC, dead code, a misleading field name, a missing termination sentinel); Codex's leaned towards contracts and invariants (state set before startup succeeds, missing `FAILED`/`STARTING` cases in `release()`, string state comparisons instead of enums).
- Concrete asyncio pitfalls the models flagged: calling `asyncio.Queue.put_nowait` from a `threading.Thread` (not thread-safe, only works by luck of the GIL), a failure handler that never stops the camera (resource leak), a double `release()` when stop runs during an awaited start, and a shutdown deadlock where `await queue.put(None)` blocks forever on a full `maxsize=1` queue with no consumer.
- Harness affects speed: Claude got all files up front in a Project, while Codex in VS Code asked for read permission file by file (4-7 approvals), which explains part of the speed gap.
- Style differed: Claude wrote longer explanations (82 words on one race, with a `threading.Lock` fix), Codex gave terse findings with field names and line numbers.

## Links

- [Full review prompt (CHALLENGE_SPEC)](https://docs.google.com/document/d/1sBo7Lgwj_4i3LzLl3GeO3ld7SPvBKmssYYWI4ir2ChY/edit) — The exact instructions given to both models: trace data flow, reason about concurrency, rank risks and analyse the state machine, then review the code. (not read: failed)
- [Test files](https://drive.google.com/drive/folders/1fw_lM5FoW1EKnBlMNdzbSlYjteE3qrWC) — The three Python source files, spec, README and demo script used in the test. (not read: failed)
- [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams) — Claude Code feature where several agents split a coding task into subtasks and coordinate, each working on part of the codebase with shared context. (not read: fetch limit)
- [Introducing OpenAI Frontier](https://openai.com/index/introducing-openai-frontier/) — OpenAI's announcement of Frontier, described in the issue as a platform giving developers early access to experimental models and research previews. (not read: fetch limit)

## Packages and tools

- [AIML API](https://aimlapi.com/) — One API and SDK for 200+ models (LLMs, image, speech) so you don't manage each provider separately · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent; the test used Opus 4.6 through claude.ai Projects · area: ai-llm
- [OpenAI Codex](https://openai.com/codex/) — OpenAI's coding agent, used here as GPT-5.3 Codex inside VS Code · area: ai-llm

## Worth learning next

- Add a second-model review step to your PR flow (for example one model writes, another reviews) and track how many unique findings each adds.
- Study the thread/async boundary in your own stack: in Node.js, worker_threads plus a shared queue or SharedArrayBuffer raises the same race and shutdown-deadlock questions as asyncio plus threads.

## Source

- Issue on the web: https://www.stayingahead.com/p/opus-codex-winner
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c425d7e9791421)
