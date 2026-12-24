---
title: "8 months of Claude Code Lessons in 80 minutes, with Carl Vellotti"
source: "Product Growth (Aakash Gupta)"
date: 2026-01-13
topic: llm-usage
tags: [claude-code, mcp, agent-skills, workflows, agents]
link: "https://www.news.aakashg.com/p/carl-vellotti-podcast-2"
gmail_thread: "19bb4a4e79930103"
---

## Summary

Aakash Gupta's second podcast with Carl Vellotti on using Claude Code for product work, with a long written companion. It covers setting up MCP servers in two minutes, an end-to-end PM workflow (survey, research synthesis, PRD, slide deck, Linear tickets) driven from markdown files, Skills and how to make them trigger, using the Claude GitHub app as a remote worker from issues, and a cost comparison of fixed workflows versus agents. It ends with hooks, image generation via APIs, terminal shortcuts and context management.

## Key takeaways

- Workflow vs agent cost, from the demo: the same task took about 5,000 tokens and 40 seconds as a fixed workflow, about 12,000 tokens as an agent with a mapped-out process, and about 90,000 tokens (18x) as a goal-only agent. If a step can be expressed as code, code it; keep agents for open-ended work.
- Adding an MCP server is one terminal command (for example `claude mcp add --transport http linear-server https://mcp.linear.app/mcp`) plus a restart; enabled MCPs consume context, so keep only the ones you are using switched on.
- Use MCP when a tool already exists and should just work; use a raw API plus scripts for custom integrations or services without an MCP server.
- Skills keep long tasks on a narrow path and prevent drift; because auto-triggering is unreliable, name the skill in the prompt ("using your presentation skill"). Vet third-party skills for prompt injection, especially when running with permissions skipped.
- With the Claude GitHub app and an API key in repo secrets, mentioning `@claude` on an issue (even from a phone) gets the work done and a comment posted back.
- Hooks run actions at lifecycle points (session start/end, before/after a tool call, before compaction), such as running tests after edits or a desktop notification when a task finishes.

## Links

- [Advanced Claude Code for PMs: from MCPs to GitHub automation](https://www.aakashg.com/advanced-claude-code-for-product-managers-from-mcps-to-github-automation/) — Episode page with the guest's account of building daily Claude Code workflows, why Claude Code grew so fast by focusing on deep coding work, and what Opus 4.5 changed.
- [Episode on YouTube](https://youtu.be/59gy_24KIVE) — Video of the episode. (not read: failed)

### Related posts from the issue

- [Claude Code tutorial for AI PMs (Carl's first episode)](https://www.news.aakashg.com/p/carl-vellotti-podcast) — The earlier episode on Claude Code basics: automatic context reading, token visibility, planning and custom agents.
- [How to use Claude Code like a pro](https://www.news.aakashg.com/p/how-to-use-claude-code-like-a-pro) — Weekly AI update on Claude Code v2.1 features plus news; mostly for paid subscribers.
- [ChatGPT for PMs](https://www.news.aakashg.com/p/chatgpt-for-pms) — Ten PM use cases for ChatGPT (PRDs, SQL, prototypes and more) with example prompts, and a case for longer, richer prompts.
- [How to build AI products](https://www.news.aakashg.com/p/how-to-build-ai-products) — Argues for designing AI into the core workflow ("compound AI") rather than bolting on assistants, with Attio as the example.
- [The AI PRD](https://www.news.aakashg.com/p/ai-prd) — Why PRDs still matter beside prototypes (hypothesis, strategic fit, test plan, success metrics, side effects) and a short modern PRD template.
- [Product requirements documents](https://www.news.aakashg.com/p/product-requirements-documents-prds) — History of the PRD and a structured approach with examples, common mistakes and best practices.
- [Practical AI agents](https://www.news.aakashg.com/p/practical-ai-agents) — Loaded as an index of the author's PM and AI articles rather than the post itself. (not read: failed)
- [Product management in the AI era](https://www.news.aakashg.com/p/product-management-ai-era) — Podcast with a VP of Product on using AI in PM work and why AI output still needs human review.
- [Steal 6 of my Claude skills](https://www.news.aakashg.com/p/steal-6-of-my-claude-skills) — Six reusable skills: LinkedIn post writer, prompt engineer, agent workflow, idea validator, PRD writer and product designer.
- [Claude Skills tutorial](https://www.news.aakashg.com/p/claude-skills-tutorial) — Introduces Skills as reusable instruction packs that reduce context rot, alongside that week's AI news.
- [AI agents for PMs: the ultimate guide](https://www.news.aakashg.com/p/ai-agents-pms) — LLMs vs agents, a short history of agentic AI (GPT-4, LangChain, ReAct) and a four-way taxonomy of agent products.
- [The ultimate guide to n8n for PMs](https://www.news.aakashg.com/p/pawel-huryn-podcast2) — Podcast masterclass on building automations in n8n.
- [A Google AI PM's tool stack](https://www.news.aakashg.com/p/marily-nika-podcast) — Six daily tools (AI Studio, Opal, NotebookLM, Perplexity, ChatGPT, Fireflies) and an 18-month roadmap to AI PM roles.

## Packages and tools

- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's agentic CLI used for the whole PM workflow. · area: ai-llm
- [Linear MCP server](https://linear.app/docs/mcp) — Gives Claude Code about 25 Linear tools (create, read, update tickets). · area: ai-llm
- [Claude GitHub app](https://github.com/apps/claude) — Lets `@claude` mentions on issues and PRs run Claude Code in a repo. · area: devops-infra
- [Anthropic skills](https://github.com/anthropics/skills) — Official skills repo, including the document skills (PowerPoint, Word, Excel, PDF) and a skill creator. · area: ai-llm
- [n8n](https://n8n.io/) — Workflow automation tool from the related episode. · area: utilities

## Worth learning next

- Write one reusable skill for a task you repeat (for example a PR description or incident summary) and call it explicitly.
- Add a Claude Code hook that runs the test suite after file edits in a Node.js repo.

## Source

- Issue on the web: https://www.news.aakashg.com/p/carl-vellotti-podcast-2
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bb4a4e79930103)
