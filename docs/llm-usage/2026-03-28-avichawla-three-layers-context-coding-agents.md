---
title: "The Three Layers of Context That Make Coding Agents Actually Useful"
source: "Daily Dose of Data Science"
date: 2026-03-28
topic: llm-usage
tags: [context-engineering, github-copilot, agent-instructions, coding-agents, agents-md]
link: "https://blog.dailydoseofds.com/p/the-three-layers-of-context-that"
gmail_thread: "19d31108ec85d73f"
---

## Summary

A Microsoft-sponsored issue arguing that coding agents mostly fail from missing context, not missing capability: without the team's naming rules, lint setup and framework patterns, the first PR needs several correction rounds. It cites GitHub's study of 2,500+ instruction files (good setups give the agent a persona, exact commands, boundaries and examples of good output) and walks through GitHub Copilot's three customization layers: a repo-wide instructions file, path-scoped instruction files, and custom agents with their own tools and MCP servers, plus pre-built partner agents.

## Key takeaways

- Layer context: repo-wide rules in `.github/copilot-instructions.md` (stack, install/test/lint commands, coding standards, banned patterns like `any` or `console.log`), read before any code is generated.
- Path-specific rules live in `.github/instructions/` with `applyTo` glob frontmatter (e.g. `**/tests/*.spec.ts` for Playwright locator and independence rules), so test or language rules load only when relevant.
- Custom agents (`.github/agents/*.agent.md`) define a persona with restricted tools, e.g. a read-only security auditor that flags secrets, injection, XSS and missing auth checks but never edits files; tool restriction is a cheap guardrail.
- Effective instruction files are specific job descriptions (persona, commands, boundaries, sample output); vague "helpful assistant" files are the weak pattern.
- Partner agents (JFrog, MongoDB, PagerDuty, Terraform and others) bundle MCP connections to the real platform, so they act on live data rather than generic prompts.

## Links

- [How to write a great agents.md: Lessons from over 2,500 repositories](https://github.blog/ai-and-ml/github-copilot/how-to-write-a-great-agents-md-lessons-from-over-2500-repositories/) — GitHub's analysis of public agent instruction files: the strong ones name a specific role, give exact commands, set boundaries and show examples of good output. (not read: fetch limit)
- [Your stack, your rules: custom agents in GitHub Copilot](https://github.blog/news-insights/product-news/your-stack-your-rules-introducing-custom-agents-in-github-copilot-for-observability-iac-and-security/) — Announces Markdown-defined custom agents that extend the Copilot coding agent across terminal, editor and github.com, with partner agents from Dynatrace, Elasticsearch, JFrog, MongoDB, Neon, Terraform, PagerDuty, LaunchDarkly and others.
- [Custom agents configuration reference](https://docs.github.com/en/copilot/reference/custom-agents-configuration) — Reference for the `.agent.md` frontmatter (name, description, tools, MCP servers) used in the issue's examples. (not read: fetch limit)

## Packages and tools

- [GitHub Copilot](https://github.com/features/copilot) — AI coding assistant; supports repo instructions, path-scoped instructions and custom agents with MCP servers. · area: ai-llm
- [Onyx](https://github.com/onyx-dot-app/onyx) — Self-hostable, MIT-licensed AI chat platform that indexes 40+ connectors for RAG, with agents, deep research, MCP and a code sandbox. · area: ai-llm
- [Playwright](https://www.npmjs.com/package/playwright) — Browser test framework used in the path-specific instruction example (role/text/test-id locators). · area: testing

## Worth learning next

- Writing an AGENTS.md / copilot-instructions.md for a Node.js backend repo: exact commands, banned patterns, and a read-only reviewer agent.
- Using `applyTo`-style scoping so test, migration and infra rules load only for the files they cover.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/the-three-layers-of-context-that
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d31108ec85d73f)
