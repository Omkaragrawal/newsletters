---
title: "AI Agent Engineering Interview #3 - The Tool-Call Trap"
source: "AI Interview Prep"
date: 2026-09-22
topic: ai-engineering
tags: [tool-calling, agent-harness, chat-templates, model-migration, ai-interview]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-3"
gmail_thread: "1a0c8796cfc5dc64"
---

## Summary

An interview scenario: after swapping an agent's backbone from DeepSeek to Qwen to cut costs, tool calls silently stop executing with no errors. The post explains that tool-call output formats differ by model family even when the JSON schema is portable, so the harness's parser stops recognising calls, and gives the fix and the answer an interviewer wants.

## Key takeaways

- Each model family emits tool calls in its own trained format (Qwen `<tool_call>` blocks, Mistral `[TOOL_CALLS]`, DeepSeek its own function-call markup); a parser tuned for one finds nothing in another and dumps the call into plain content.
- With no `tool_calls` field the agent loop thinks the model is done, exits cleanly and returns raw markup; nothing errors and dashboards stay green.
- Hand-built prompt strings make it worse: the new model reads tool definitions in a layout it was never trained on and really does degrade.
- Always render prompts with the target model's own chat template (`apply_chat_template`) and match the inference server's tool-call parser to the model family.
- Add a CI contract test with a canary prompt that must yield a parsed tool call, and alert whenever response content contains tool-call markup.
- Treat chat templates and parsers as a versioned contract between model and harness before blaming model capability.

## Links

- [AI Agent Engineering Interview #3 - The Tool-Call Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-3) — The post itself (not read: from issue text).

## Packages and tools

- [Hugging Face Transformers chat templates](https://huggingface.co/docs/transformers/chat_templating) — `apply_chat_template` renders messages and tool definitions in a model's own trained format · area: ai-llm

## Worth learning next

- Add a canary tool-call test to the CI of any Node.js agent that can switch models or providers.
- How vLLM and other servers select tool-call parsers per model.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-3
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0c8796cfc5dc64)
