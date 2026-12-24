---
title: "It's You. / DEV Digest"
source: "DEV Community"
date: 2026-07-07
topic: engineering-career
tags: [career-growth, interview-prep, webmcp, playwright, harness-engineering]
link: ""
gmail_thread: "19f3d21d0d4c5a18"
---

## Summary

A DEV Community digest that is mostly career and wellbeing posts (accountability after regret, six months of focused work, grinding LeetCode again, introverts building visibility, health as the base of a career) plus two technical ones: a minimal WebMCP agent wired up with Playwright and Gemini, and a trend report from the AI Engineer conference on harness engineering and evals.

## Key takeaways

- WebMCP lets a web page expose tools that an AI agent can discover and call; driving a live browser with Playwright and passing those tools to the Gemini API avoids the limits of a browser extension and is useful for testing agent behaviour against real pages.
- The AI Engineer conference trend is moving from code completion to repository-scale "software factories" and multi-agent systems, with harness engineering (durable execution, schema-checked outputs) turning non-deterministic models into reliable components.
- For interview prep, cover core data-structure tooling and the recurring algorithm patterns first (a Pareto approach) rather than grinding problems by brute force.
- Career progress comes mostly from sustained action and reflection; visible work (open source, writing, talks) raises your baseline, but not at the cost of rest and health.

## Links

- [It's You.](https://dev.to/francistrdev/its-you-29k0) — Uses regret as a push to act: luck matters, but accountability, reflection and community involvement are what move a career in a hard job market. (not read: fetch limit)
- [A New Personal Best: What Six Months of Locking In Can Do](https://dev.to/georgekobaidze/a-new-personal-best-what-six-months-of-locking-in-can-do-p3k) — Six focused months: hackathon wins, a move into engineering management, open-source and writing, and charity fundraising. (not read: fetch limit)
- [I Tried to Escape LeetCode for 2 Years (But Here We Are)](https://dev.to/konark_13/i-tried-to-escape-leetcode-for-2-years-but-here-we-are-1k99) — The motivation and burnout cycle of interview prep, and getting past it by learning the standard library and core patterns. (not read: fetch limit)
- [Build a Minimal WebMCP Agent with Playwright and Gemini](https://dev.to/gramli/build-a-minimal-webmcp-agent-with-playwright-and-gemini-24fh) — Builds a bridge from page-exposed WebMCP tools to Gemini through a Playwright-controlled browser. (not read: fetch limit)
- [How to Shine as an Introvert in a Loud Tech World](https://dev.to/konark_13/how-to-shine-as-an-introvert-in-a-loud-tech-world-4ipb) — Moving from social anxiety to public speaking step by step, networking while unemployed, and documenting progress publicly. (not read: fetch limit)
- [From Harness Engineering to Evals: What's Trending at AI Engineer](https://dev.to/dailycontext/from-harness-engineering-to-evals-4212) — Conference trends: software factories, multi-agent systems, harness engineering for durable execution and schema compliance, and evals. (not read: fetch limit)
- [Your Career Matters. So Does the Person Building It.](https://dev.to/hemapriya_kanagala/your-career-matters-so-does-the-person-building-it-2jle) — Treating rest and movement as the foundation of a long career rather than an afterthought. (not read: fetch limit)

## Packages and tools

- [playwright](https://www.npmjs.com/package/playwright) — Browser automation used to host the live page and bridge WebMCP tools to the model. · area: testing
- [WebMCP](https://github.com/webmachinelearning/webmcp) — Proposed browser API for pages to expose tools to AI agents. · area: ai-llm
- [@google/genai](https://www.npmjs.com/package/@google/genai) — Gemini API SDK used as the agent's model. · area: ai-llm

## Worth learning next

- Prototype a WebMCP-style tool on an internal admin page and drive it with Playwright plus an LLM to test agent flows end to end.
- Read up on harness engineering: durable execution and schema validation around LLM calls in a Node.js service.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f3d21d0d4c5a18)
