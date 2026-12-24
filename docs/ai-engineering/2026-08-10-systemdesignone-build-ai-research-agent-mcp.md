---
title: "How to Build an AI Research Agent"
source: "The System Design Newsletter (Neo Kim)"
date: 2026-08-10
topic: ai-engineering
tags: [agent-loop, deep-research, mcp, tool-design, agent-evals]
link: "https://newsletter.systemdesign.one/p/how-to-build-an-ai-research-agent-with-mcp"
gmail_thread: "19feb85a0b5765e8"
---

## Summary

Issue #168 (Part 5 of the Generative AI Masterclass series), written by guest author Louis-François Bouchard, builds a research agent that splits a hard question into sub-questions, calls search and fetch tools in a loop and returns a cited report. The free part makes the case for building your own agent instead of using a hosted one (tool control, workflow control, audit trail, cost), sets the design targets and constraints, and covers Part 1, the agent loop: what an agent is, the think-act-observe cycle, three loop patterns, and stop conditions. The later parts (tool design, MCP, multi-agent patterns, evaluation and the Python build) are paid and not in the email.

## Key takeaways

- Most agent failures are termination failures: every loop needs three stops, whichever trips first: a completion signal (final answer with no tool call), an iteration cap (about 15 to 25 turns for research, fewer for simple jobs), and a token or dollar budget cap that returns partial results with a flag.
- If a cap keeps firing for one kind of question, treat it as a sign of a broken tool or a task the agent wasn't designed for, not as something to fix by raising the cap.
- Agent vs workflow comes down to who picks the next step: if the steps are known up front, hard-code a workflow, which is cheaper, faster and easier to debug; use an agent only when the path depends on what the data shows.
- Loop patterns: start with prompted ReAct (reasoning interleaved with tool calls), move to Plan-and-Execute when wandering is expensive, and add a Reflection critic step when single-pass quality plateaus; reasoning models are a separate option that moves planning inside the model.
- Build your own agent for runtime ownership: only the tools you expose can be called, you set stopping rules and human escalation, and you keep a replayable trajectory log to evaluate the steps, not just the final answer.
- Design targets for the sample agent: 10 to 20 tool calls, 2 to 4 minutes, a 600 to 1,200 word report with 8 to 15 citations and per-section confidence, a ten-turn cap, and a reviewer that checks every claim cites a retrieved source. The paid part also says tool quality drops past about 20 tools.

## Links

- [Fine-tuning AI models (previous issue)](https://newsletter.systemdesign.one/p/fine-tuning-ai-models) — The prior part of the series, on when fine-tuning beats prompting or retrieval for domain style and reasoning, covering LoRA and QLoRA, dataset quality and a framework for a domain-expert model.
- [Louis-François Bouchard](https://louisbouchard.substack.com/welcome) — The guest author's own newsletter on practical AI; he co-founded Towards AI and wrote Building LLMs for Production (not read: failed)

## Packages and tools

- [LangGraph](https://github.com/langchain-ai/langgraph) — Framework for building stateful agent loops and graphs · area: ai-llm
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) — SDK with built-in agent loop, tool calling and handoffs · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io) — Open protocol for exposing tools (here search and fetch) to any model · area: ai-llm

## Worth learning next

- Adding iteration and budget caps plus a trajectory log to a Node.js agent loop, and evaluating runs by tool-call count as well as answer quality.
- Writing a small MCP server that exposes search and fetch tools with clear descriptions and recoverable errors.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/how-to-build-an-ai-research-agent-with-mcp
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19feb85a0b5765e8)
