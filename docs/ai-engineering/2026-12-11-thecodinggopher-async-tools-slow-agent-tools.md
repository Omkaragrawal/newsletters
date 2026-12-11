---
title: "This Week in AI Engineering: Your Agent Can Stop Waiting on Slow Tools"
source: "The Coding Gopher"
date: 2026-12-11
topic: ai-engineering
tags: [agents, tool-use, claude-api, async]
link: "https://thecodinggopher.substack.com/p/this-week-in-ai-engineering-dec-11"
---

## Summary
The free headline of this weekly AI-engineering roundup covers async tools on Anthropic's Messages API (launched Dec 9). They fix the long-standing problem of an agent freezing while a slow tool, such as a test suite, build or export, runs. Your app replies to the tool_use at once with a tool_result whose status is "running". Claude keeps working and calls a new wait tool when it has nothing else to do. The app later sends the real result for the original tool_use_id. The remaining items (agent tool permission checks, a 1M-token open model, a low-priced large API model) are paywalled.

## Key takeaways
- This replaces the old workaround of a fake check_status polling tool that the model had to remember to call.
- The API holds no connection, no timeout and no list of running calls. Your application runs the jobs, tracks open calls, answers the wait tool and delivers late results.
- A call becomes async only if its very first result has status "running". A first result with no status counts as final, whatever its text says.
- Status values are running, completed and failed. A block with neither status nor is_error counts as completed.
- Use async only for genuinely slow tools. Late results cost an extra request/response round trip, so fast tools should stay synchronous.

## Worth learning next
- Designing a job tracker and state store for long-running agent tool calls
- The tool_use / tool_result message protocol in the Claude Messages API
