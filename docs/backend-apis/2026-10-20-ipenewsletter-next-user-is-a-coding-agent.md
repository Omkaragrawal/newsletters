---
title: "Your Next User Is a Coding Agent. Will It Pick Your Product?"
source: "Last Week in Plain English"
date: 2026-10-20
topic: backend-apis
tags: [sdk-design, mcp, api-design, opentelemetry, coding-agents, authentication]
link: "https://ipenewsletter.substack.com/p/your-next-user-is-a-coding-agent"
---

## Summary

The authors of a transactional email API explain why they brought back their SDK and MCP server a week after cutting the product down to a single raw fetch call: coding agents, not humans, increasingly choose which tools get installed. A cited study of 16,893 agent sessions shows that agents often install something other than what they mention, discover tools in different ways, and pick vendors based on the repo's language. The issue gives an "agent-ready" checklist for docs and APIs, explains how to measure fetch vs SDK vs MCP usage with OpenTelemetry, and audits how five LLMs handle magic-link and OTP emails, including two common security mistakes.

## Key takeaways

- Being mentioned is not being installed: in the study PayPal was mentioned 139 times in payment sessions and installed zero times; LangChain was mentioned 194 times and picked 4.
- Agents discover tools differently (Codex web-searched in 94% of sessions, mostly with `site:` queries; Claude Code relied on training data about 70% of the time), and the same prompt picked different email vendors for TypeScript, Python, Go and Java repos.
- Agents favour signals that reduce broken builds: an official npm or PyPI package, strict TypeScript types, predictable errors and an MCP server. A raw HTTP endpoint makes them hand-roll auth and error handling, so they may choose a competitor.
- Agent-ready checklist: publish `/llms.txt` and Markdown versions of every docs page; design MCP tools around tasks instead of wrapping each REST route; return RFC 9457 errors with a code, the bad field and a fix hint; ship a zero-dependency, strictly typed TypeScript SDK; write quickstarts that `site:` search can find.
- Tag SDK and MCP requests with a distinct client header and record it as an OpenTelemetry span attribute to see which integration path real traffic uses.
- Magic links: email security scanners pre-fetch links and can use up single-use GET links, so confirm with a POST step.
- OTPs: `crypto.randomInt(100000, 999999)` excludes 999999 and every leading-zero code; use `randomInt(0, 1_000_000)` padded to six digits, salt the hash and compare with `timingSafeEqual`.

## Worth learning next

- RFC 9457 problem-details error responses in a Node.js API
- OpenTelemetry span attributes for client identification in Express or Fastify
- Designing task-oriented MCP tools instead of one tool per REST endpoint
