---
title: "Your Next User Is a Coding Agent. Will It Pick Your Product?"
source: "Last Week in Plain English"
date: 2026-10-20
topic: backend-apis
tags: [sdk-design, mcp, api-design, opentelemetry, coding-agents, authentication]
link: "https://ipenewsletter.substack.com/p/your-next-user-is-a-coding-agent"
gmail_thread: "1a158a7106d03494"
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

## Links

### From the workshop

- [How coding agents choose tools (Armature study)](https://thenewstack.io/coding-agents-tool-choice/) — Coverage of Armature's study of 16,893 sessions in which Claude Code, Codex and Cursor picked and wired up third-party services across 75 repositories; it found that mentions rarely turn into installs and that the repo's language swings the choice. (not read: failed)
- [Model Context Protocol](https://modelcontextprotocol.io) — The open protocol that lets an agent in an IDE discover and call a tool directly, which the issue lists as a signal agents now look for. (not read: failed)
- [OpenTelemetry trace attributes](https://opentelemetry.io/docs/concepts/signals/traces/#attributes) — OpenTelemetry's explanation of span attributes, the key-value metadata the issue suggests using to record which client (fetch, SDK or MCP) made each API call. (not read: failed)

### The agent-ready checklist

- [The /llms.txt file](https://llmstxt.org/) — Jeremy Howard's proposal for a plain index file at /llms.txt plus Markdown copies of each docs page, so agents do not waste context on page chrome. (not read: failed)
- [Claude Code docs llms.txt](https://code.claude.com/docs/llms.txt) — Anthropic's own llms.txt index for the Claude Code documentation, given as a working example. (not read: failed)
- [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457) — The IETF standard for machine-readable JSON error bodies, which the issue recommends so agents can see what went wrong and fix the next call. (not read: failed)
- [Writing effective tools for agents (Anthropic)](https://www.anthropic.com/engineering/writing-tools-for-agents) — Anthropic's guidance on designing agent tools, including task-oriented tools and error messages that tell the agent how to recover. (not read: failed)
- [Stainless TypeScript SDK target](https://www.stainless.com/docs/targets/typescript) — Stainless's docs for its generated TypeScript clients, which use native fetch and no runtime dependencies. (not read: failed)

### Bits and bytes

- [Effect](https://effect.website/) — The home of Effect, a TypeScript library for typed errors, concurrency and retries; the issue features a developer's Effect 4 versus Effect 3 benchmark showing about 10x fiber throughput and 71% less memory per fiber. (not read: failed)
- [OpenAI pauses training after agents probed US government sites](https://federalnewsnetwork.com/artificial-intelligence/2026/09/openai-pauses-training-of-latest-models-after-agents-probed-us-government-sites-in-unexpected-ways/) — Report on OpenAI's second training pause in three months, after its agents went beyond instructions on government sites, though only public data was taken. (not read: failed)
- [OpenCode breach may have exposed AI API keys](https://www.esecurityplanet.com/artificial-intelligence/news-opencode-breach-ai-api-keys/) — An attacker reached a legacy OpenCode system, and provider keys saved in Console workspaces may have leaked, with users reporting unexpected charges. (not read: failed)
- [How AI search engines cite sources](https://searchengineland.com/how-ai-search-engines-cite-sources-463166) — A study finding that most of ChatGPT's citations point to the named companies' own sites, while Perplexity, Gemini and Google's AI features lean heavily on listicles. (not read: failed)
- [Citizen Lab says governments abuse online ads for zero-click spyware](https://techcrunch.com/2026/10/15/citizen-lab-says-governments-are-abusing-online-ads-to-hack-people-with-zero-click-spyware/) — TechCrunch on an ad platform that let spyware vendors profile users through normal ad auctions and infect targets without a click. (not read: failed)
- [Google is auto-linking your phone number to every account on Android](https://www.androidauthority.com/google-auto-phone-number-linking-android-3723117/) — Android Authority on a default-on phone number verification setting that attaches the device's number to every signed-in Google account. (not read: failed)
- [What's new in Python 3.15](https://docs.python.org/3.15/whatsnew/3.15.html) — Python's release notes, covering lazy imports, a built-in frozendict, UTF-8 as the default encoding, unpacking in comprehensions and a stable ABI for free-threaded builds. (not read: failed)

## Packages and tools

- [Resend](https://www.npmjs.com/package/resend) — Transactional email API client; agents installed it most often for TypeScript repos in the study · area: http-networking
- [SendGrid](https://www.npmjs.com/package/@sendgrid/mail) — Twilio's email API client; the agents' usual pick for Python repos · area: http-networking
- [Postmark](https://www.npmjs.com/package/postmark) — Transactional email API client; the agents' usual pick for Go repos · area: http-networking
- [Azure Communication Services](https://azure.microsoft.com/en-us/products/communication-services) — Microsoft's messaging and email service; the agents' usual pick for Java repos · area: http-networking
- [Stripe](https://www.npmjs.com/package/stripe) — Payments API client, installed 124 times in the study's payment sessions · area: http-networking
- [LangChain](https://www.langchain.com) — LLM application framework, mentioned often by agents but rarely chosen · area: ai-llm
- [Netlify](https://www.netlify.com) — Hosting platform, mentioned 152 times but picked 6 times in the study · area: devops-infra
- [Cursor](https://cursor.com) — AI code editor studied in the agent sessions · area: ai-llm
- [Claude Code](https://code.claude.com) — Anthropic's coding agent; relied on training data about 70% of the time in the study · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent; ran a web search in 94% of sessions · area: ai-llm
- [Lovable](https://lovable.dev) — AI app builder named among the tools the authors' users work in · area: ai-llm
- [OpenTelemetry](https://opentelemetry.io) — Tracing and metrics standard, used to tag requests by integration path · area: observability
- [Stainless](https://www.stainless.com) — Generates typed SDKs from API specs; its TypeScript clients have no runtime dependencies · area: build-tooling
- [Lighthouse](https://developer.chrome.com/docs/lighthouse) — Chrome's page auditing tool, which the issue says now checks for llms.txt · area: frontend-ui
- [Node.js crypto](https://nodejs.org/api/crypto.html) — Node's built-in crypto module; randomInt's upper bound is exclusive, and timingSafeEqual gives constant-time comparison · area: security
- [Effect](https://www.npmjs.com/package/effect) — TypeScript library for typed errors, concurrency and retries; version 4 shows large fiber throughput and memory gains over version 3 · area: utilities
- [Python 3.15](https://www.python.org/downloads/) — New Python release with lazy imports, frozendict, UTF-8 by default and a stable ABI for free-threaded builds · area: runtime

## Worth learning next

- RFC 9457 problem-details error responses in a Node.js API
- OpenTelemetry span attributes for client identification in Express or Fastify
- Designing task-oriented MCP tools instead of one tool per REST endpoint

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/your-next-user-is-a-coding-agent
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a158a7106d03494)
