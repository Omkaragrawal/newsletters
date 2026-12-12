---
title: "This Week in AI Engineering: Your Agent Can Stop Waiting on Slow Tools"
source: "The Coding Gopher"
date: 2026-12-11
topic: ai-engineering
tags: [agents, tool-use, claude-api, async]
link: "https://thecodinggopher.substack.com/p/this-week-in-ai-engineering-dec-11"
gmail_thread: "1a2660f0e054e0cc"
---

## Summary
The free headline of this weekly AI-engineering roundup covers async tools on Anthropic's Messages API (launched Dec 9). They fix the long-standing problem of an agent freezing while a slow tool, such as a test suite, build or export, runs. Your app replies to the tool_use at once with a tool_result whose status is "running". Claude keeps working and calls a new wait tool when it has nothing else to do. The app later sends the real result for the original tool_use_id. The remaining items (agent tool permission checks, a 1M-token open model, a low-priced large API model) are paywalled.

## Key takeaways
- This replaces the old workaround of a fake check_status polling tool that the model had to remember to call.
- The API holds no connection, no timeout and no list of running calls. Your application runs the jobs, tracks open calls, answers the wait tool and delivers late results.
- A call becomes async only if its very first result has status "running". A first result with no status counts as final, whatever its text says.
- Status values are running, completed and failed. A block with neither status nor is_error counts as completed.
- Use async only for genuinely slow tools. Late results cost an extra request/response round trip, so fast tools should stay synchronous.

## Links

- [This Week in AI Engineering: Your Agent Can Stop Waiting on Slow Tools](https://thecodinggopher.substack.com/p/this-week-in-ai-engineering-dec-11) — The issue itself; it has no outbound content links. The free section explains async tools on the Messages API: answer a slow tool call at once with a running result, let Claude keep working and call the wait tool, then deliver the late result, with the app owning all job tracking. The Managed Agents, Qwen4 and MiniMax M4 sections are paid and were not read.

## Packages and tools

- [Claude async tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools) — New Messages API feature (Dec 9) where a tool_result with status running keeps the call open and a later message delivers the result; statuses are running, completed and failed. · area: ai-llm
- [Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/tools) — Anthropic's hosted agent runtime, which per the headline now auto-checks permissions on custom tools (paid section not read). · area: ai-llm
- [Qwen4](https://huggingface.co/Qwen) — Alibaba's Qwen model family; the issue headlines a 1M-token open-weights release you can run locally (paid section not read). · area: ai-llm
- [MiniMax M4](https://platform.minimax.io/docs/guides/pricing) — MiniMax's 2.74-trillion-parameter API model, flagged in the issue for its very low prices (paid section not read). · area: ai-llm

## Worth learning next
- Designing a job tracker and state store for long-running agent tool calls
- The tool_use / tool_result message protocol in the Claude Messages API

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/this-week-in-ai-engineering-dec-11
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2660f0e054e0cc)
