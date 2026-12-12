---
title: "How AI Agents Actually Work: Tool Calling and the Agent Loop"
source: "The Coding Gopher"
date: 2026-12-01
topic: ai-engineering
tags: [agents, tool-calling, llm-apis, reliability]
link: "https://thecodinggopher.substack.com/p/how-ai-agents-actually-work"
gmail_thread: "1a22e42c9a91894e"
---

## Summary

Strips agents down to their core: an LLM in a loop that proposes tool calls, which your code executes and feeds back until the model stops asking. It explains the tool-calling message format, why the stateless model makes cost grow with each step, and why long agent runs fail, with a set of boring but effective reliability fixes.

## Key takeaways

- Tools are declared as name, description and JSON Schema; the model returns a structured call (Anthropic `tool_use` block with `stop_reason: "tool_use"`, OpenAI `tool_calls`). The model only proposes; your code holds the credentials and executes.
- The agent loop (ReAct): call model, append assistant turn, run each tool call, append `tool_result` blocks keyed by `tool_use_id`, repeat up to MAX_STEPS.
- The model is stateless: the whole message list is re-sent every call, so call 10 pays again for 1-9. Trim tool outputs and use prompt caching; summarise or drop turns when context fills.
- Reliability compounds: 95% per step is about 36% over 20 steps.
- Fixes: fewer, higher-level tools; treat descriptions as prompts; return errors as tool results instead of throwing; validate arguments and make side-effecting tools idempotent; gate dangerous actions behind human approval; cap steps, tokens and wall-clock time.
- Use a fixed workflow when the steps are known; use an agent only when the path depends on tool results. Most "we need five agents" problems are tools that are too low-level.

## Links

- [How AI Agents Actually Work: Tool Calling and the Agent Loop](https://thecodinggopher.substack.com/p/how-ai-agents-actually-work) — The post itself; it has no outbound content links. It reduces an agent to a loop around one model call, shows the tool definition and tool-call message formats for Anthropic and OpenAI, explains why a stateless model makes each step re-pay for the whole history, and lists practical fixes for why long multi-step runs fail.

## Packages and tools

- [Anthropic Messages API tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) — Claude's tool calling, where the model returns `tool_use` blocks with `stop_reason: "tool_use"` and your code replies with `tool_result` blocks. · area: ai-llm
- [OpenAI function calling](https://platform.openai.com/docs/guides/function-calling) — OpenAI's equivalent, where the assistant message carries a `tool_calls` entry for your code to execute. · area: ai-llm
- [JSON Schema](https://json-schema.org/) — Schema standard used to describe each tool's arguments to the model. · area: data-validation

## Worth learning next

- Writing the same loop in Node.js/TypeScript with the Anthropic or OpenAI SDK, including idempotent tool handlers.
- Context management for long agent runs (summarisation, tool-output trimming, prompt caching).

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/how-ai-agents-actually-work
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a22e42c9a91894e)
