---
title: "CODE Magazine: Connections newsletter - Real World AI Dev Early Bird Price Ends Jan 15"
source: "CODE Magazine"
date: 2026-01-06
topic: llm-usage
tags: [mcp, context-engineering, prompt-engineering, coding-agents, instruction-files]
link: ""
gmail_thread: "19b90efaefaa7c4b"
---

## Summary

The first CODE Connections of 2026 is mostly a calendar: a free Agentic RAG webinar, a five-day AI-assisted development course, monthly webinars on production prompting, securing Microsoft Fabric and AI in regulated industries, and the Visual Studio Live! dates. The useful part is "Worth your time" and two CODE blog items: Microsoft Research's Promptions, which replaces prompt rewording with generated UI controls; the argument that MCP tool definitions eat the context window and that agents should instead write code against tools (the Anthropic and Cloudflare approach, cutting tokens by about 98 percent); a video critique of McKinsey's "88 percent AI adoption" figure; and John Miller's post on generating process instruction files that keep coding agents inside a project's rules.

## Key takeaways

- Loading every MCP tool definition and routing every intermediate result through the model wastes context; letting the agent write code that calls tools in a sandbox and returns only the result cut one Drive-to-Salesforce task from about 150,000 to 2,000 tokens.
- Cloudflare's Code Mode exposes its whole API through two tools (search and execute) in about 1,000 tokens instead of an estimated 1.17 million.
- Generated refinement controls (detail level, tone, focus) let users steer output without rewriting prompts, and in a 16-person study helped them discover options they hadn't thought of.
- Codify project rules (AI provenance, review cycle, branching) as `.instructions.md` files, generate them from committed prompt files so they can be rerun when the process changes, and have a second model check them for conflicts.
- The McKinsey critique: loosened definitions inflate adoption headlines, and companies spending over 20 percent of digital budgets on AI were twice as likely to fail, so copying what winners do doesn't guarantee results (summary from the issue; the video link could not be resolved from the tracked email).

## Links

### Worth your time

- [Promptions helps make AI prompting more precise with dynamic UI controls](https://www.microsoft.com/en-us/research/?p=1157824) — Microsoft Research's open-source framework that turns a prompt into refinement controls; a study of 16 technical professionals found it easier to express nuance and explore, though some controls were hard to predict.
- [Code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp) — Anthropic's pattern of presenting MCP servers as code APIs that the agent loads on demand and calls from code, processing data outside the model; the worked example saves 98.7 percent of tokens.
- [Code Mode: give agents an entire API in 1,000 tokens](https://blog.cloudflare.com/code-mode-mcp/) — Cloudflare's agents write code against a typed SDK run in a sandbox, so its MCP server covers the whole API with two tools at about 1,000 tokens of context.

### Inside CODE

- [AI-Assisted Greenfield Software Development, Part 3: Generating the Process Instruction Files](https://codemag.com/Blog/AIPractitioner/AIAGSD3) — John Miller has AI write prompt files under an instruction-generation standard, runs them to produce `.instructions.md` files for provenance, review and branching rules, and uses another model to check the results.

## Packages and tools

- [Promptions](https://github.com/microsoft/Promptions) — MIT-licensed TypeScript/React monorepo that adds dynamic refinement controls to chat UIs, calling OpenAI or Azure OpenAI through a server proxy · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol for connecting agents to tools and data; its token cost is the subject of the code-execution articles · area: ai-llm
- [GitHub Copilot](https://github.com/features/copilot) — The coding assistant taught in CODE's five-day AI-assisted development course · area: ai-llm

## Worth learning next

- Try the code-execution pattern with an MCP server you use: expose tools as a small TypeScript module and let the agent write one script instead of many tool calls.
- Write `.instructions.md` (or CLAUDE.md / AGENTS.md) files for your own repos covering review rules and branching, and keep the prompts that generate them in the repo.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b90efaefaa7c4b)
