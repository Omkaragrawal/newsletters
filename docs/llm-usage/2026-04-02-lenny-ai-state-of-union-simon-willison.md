---
title: "An AI state of the union: We've passed the inflection point, dark factories are coming, and automation timelines | Simon Willison"
source: "Lenny's Newsletter"
date: 2026-04-02
topic: llm-usage
tags: [agentic-engineering, coding-agents, prompt-injection, tdd, ai-security, podcast]
link: "https://www.lennysnewsletter.com/p/an-ai-state-of-the-union"
gmail_thread: "19d4e32059f91763"
---

## Summary

Podcast with Simon Willison (Django co-creator, Datasette author, coiner of "prompt injection") on where AI coding stands. He argues November 2025 (GPT-5.2 and Opus 4.5) was the point where coding agents went from "mostly works" to "actually works", says he now writes about 95% of his code from his phone and is mentally drained by late morning, and thinks mid-career engineers, not juniors, are most exposed. He shares the agentic engineering patterns he uses daily, describes the coming "dark factory" where nobody writes or reviews code and AI does its own QA, and explains why prompt injection remains unsolved. The mail carries the episode outline and references; Lenny's own takeaways are cut off.

## Key takeaways

- Three patterns Simon uses every day: red/green TDD (have the agent write a failing test first, then make it pass), templates (start agents from a known-good project skeleton) and hoarding (keep a personal library of small tools and research notes agents can reuse).
- The lethal trifecta: an agent that has private data, sees untrusted content and can communicate externally can be made to leak data; remove at least one of the three, because prompt injection has no reliable fix.
- Normalisation of deviance applies to AI security: each time an unsafe agent setup "works", teams relax further, which is how he expects an AI "Challenger disaster" to happen.
- "Dark factory" is the next step: pipelines where agents write, test and QA code with no human reading it; the bottleneck moves to specifying and verifying.
- Agentic coding is cognitively intense: running several agents in parallel exhausts the human supervising them.
- Informal benchmarks such as "draw a pelican riding a bicycle" in SVG track model progress in ways formal benchmarks miss.

## Links

### Simon's writing

- [Agentic Engineering Patterns](https://simonwillison.net/guides/agentic-engineering-patterns) — Simon's guide collecting the patterns he uses with coding agents. (not read: fetch limit)
- [Red/green TDD](https://simonwillison.net/guides/agentic-engineering-patterns/red-green-tdd) — The pattern of having the agent write and run a failing test before implementing, so success is checkable. (not read: fetch limit)
- [The lethal trifecta for AI agents: private data, untrusted content, and external communication](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta) — Why combining those three capabilities lets an attacker exfiltrate data through prompt injection. (not read: fetch limit)
- [Prompt injection series](https://simonwillison.net/series/prompt-injection) — Simon's running collection of posts on prompt injection since he named it. (not read: fetch limit)
- [CaMeL offers a promising new direction for mitigating prompt injection attacks](https://simonwillison.net/2025/Apr/11/camel) — On Google DeepMind's CaMeL design that separates trusted control flow from untrusted data. (not read: fetch limit)
- [The last six months in LLMs, illustrated by pelicans on bicycles](https://simonwillison.net/2025/Jun/6/six-months-in-llms) — A talk tracing model progress through his pelican SVG test. (not read: fetch limit)
- [Gemini 3.1 Pro](https://simonwillison.net/2026/Feb/19/gemini-31-pro) — His notes on the Gemini 3.1 Pro release. (not read: fetch limit)
- [AI for Data Journalism: demonstrating what we can do with this stuff right now](https://simonwillison.net/2024/Apr/17/ai-for-data-journalism) — Talk showing practical LLM uses for journalists working with data. (not read: fetch limit)

### Other references

- [Head of Claude Code: What happens after coding is solved | Boris Cherny](https://www.lennysnewsletter.com/p/head-of-claude-code-what-happens) — Earlier Lenny episode with the creator of Claude Code. (not read: fetch limit)
- [The coming AI security crisis (and what to do about it) | Sander Schulhoff](https://www.lennysnewsletter.com/p/the-coming-ai-security-crisis) — Earlier episode on why AI guardrails and prompt-injection defences fall short. (not read: fetch limit)
- [AI prompt engineering in 2025: What works and what doesn't | Sander Schulhoff](https://www.lennysnewsletter.com/p/ai-prompt-engineering-in-2025-sander-schulhoff) — Earlier episode on prompting techniques that hold up. (not read: fetch limit)
- [Test Driven Development](https://martinfowler.com/bliki/TestDrivenDevelopment.html) — Martin Fowler's definition of TDD: write a failing test, make it pass, refactor. (not read: fetch limit)
- [The Challenger Disaster: Normalisation of Deviance](https://psychsafety.com/normalisation-of-deviance) — How organisations gradually accept rising risk because nothing has gone wrong yet. (not read: fetch limit)
- [State of the product job market](https://www.lennysnewsletter.com/p/state-of-the-product-job-market-in-ee9) — Lenny's analysis of tech hiring trends. (not read: fetch limit)
- [Import and export your memory from Claude](https://support.claude.com/en/articles/12123587-import-and-export-your-memory-from-claude) — Help article on moving Claude's memory between accounts or tools. (not read: fetch limit)
- [Jensen Huang on Nvidia's future, physical AI and the inference explosion](https://www.youtube.com/watch?v=gwW8GKwHB3I) — Interview referenced in the episode. (not read: failed)
- [Inside Linear: Building with taste, craft, and focus | Karri Saarinen](https://www.lennysnewsletter.com/p/inside-linear-building-with-taste) — Earlier episode on Linear's product craft. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://code.claude.com/docs/en/overview) — Anthropic's coding agent, one of the two agents Simon credits with the inflection point · area: ai-llm
- [Codex](https://chatgpt.com/codex) — OpenAI's coding agent · area: ai-llm
- [Datasette](https://github.com/simonw/datasette) — Simon's tool for exploring and publishing data as SQLite-backed web apps · area: databases-orms
- [simonw/tools](https://github.com/simonw/tools) — Simon's collection of small single-page tools, mostly built with LLMs · area: utilities
- [simonw/research](https://github.com/simonw/research) — Repo of research tasks Simon runs with coding agents · area: ai-llm
- [Tesseract](https://github.com/tesseract-ocr/tesseract) — Open-source OCR engine mentioned in the episode · area: utilities
- [OpenClaw](https://openclaw.ai) — Open-source personal agent that runs locally and acts across your accounts · area: ai-llm
- [NanoClaw](https://nanoclaw.dev) — Smaller, container-isolated alternative to OpenClaw · area: ai-llm
- [Wispr Flow](https://wisprflow.ai) — Voice dictation app used for prompting by speaking · area: utilities
- [Redis](https://redis.io) — In-memory data store mentioned in the episode · area: databases-orms
- [Node.js](https://nodejs.org) — JavaScript runtime mentioned in the episode · area: runtime

## Worth learning next

- Apply the lethal-trifecta check to any agent you give access to email, a database or the web: list which of the three capabilities it has.
- Red/green TDD with a coding agent on a Node.js service, compared with letting it write tests after the code.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/an-ai-state-of-the-union
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d4e32059f91763)
