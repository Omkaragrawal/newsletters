---
title: "Create a UI for queued chat like ChatGPT and Claude"
source: "Learnersbucket (Prashant Yadav)"
date: 2026-04-02
topic: nodejs
tags: [promises, abortcontroller, async, coding-interview, queues]
link: "https://learnersbucket.substack.com/p/create-a-ui-for-queued-chat-like"
gmail_thread: "19d4dcc5232f035b"
---

## Summary

A machine-coding interview question from an agentic AI company: build a ChatGPT/Claude-style chat UI where prompts queue up and run one at a time, each chat runs several async sub-operations, a chat completes only when all its sub-operations finish, any running chat can be aborted (cancelling its children), and failed or finished chats can be retried. The post gives the high-level design: a chat state plus a queue, a single processing loop guarded so it only starts once, mocked child promises that resolve or reject after 1 to 10 seconds, and one AbortController per chat passed down to every child. The full low-level implementation is in the author's paid course.

## Key takeaways

- Run a queue sequentially with one async `while (queue.length)` loop and a guard flag (`isProcessing`) so new submissions enqueue instead of starting a second loop.
- Give each parent task one AbortController and pass its `signal` to every child operation; aborting the parent cancels all children, and children should reject on `signal`'s abort event.
- Report child status through a callback so the UI updates each sub-operation as it settles, not only when the parent finishes.
- Retry by pushing the same chat back onto the queue; it then flows through the normal processing path, so retry needs no separate code path.
- The problem combines classic JS interview pieces: promise queues executed in sequence, promise retry and an accordion UI per chat card.

## Links

- [Create a UI for queued chat like ChatGPT and Claude](https://learnersbucket.substack.com/p/create-a-ui-for-queued-chat-like) — The post with the problem statement and flow diagram; related practice questions (queue promises, execute promises in sequence, retry promises, accordion group) are on the author's paid platform. (not read: fetch limit)

## Packages and tools

- [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) — Web and Node.js API for cancelling async work through an `AbortSignal`, the core of the abort-all-children design · area: runtime

## Worth learning next

- The same pattern on the backend: a per-request AbortSignal passed to `fetch`, database queries and child tasks in Node.js, plus `AbortSignal.timeout()` and `AbortSignal.any()`.
- Concurrency-limited queues (p-queue) as the next step after strictly sequential processing.

## Source

- Issue on the web: https://learnersbucket.substack.com/p/create-a-ui-for-queued-chat-like
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d4dcc5232f035b)
