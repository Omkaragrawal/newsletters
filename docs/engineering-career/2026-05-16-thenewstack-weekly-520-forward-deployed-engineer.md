---
title: "This is AI's hottest job."
source: "The New Stack"
date: 2026-05-16
topic: engineering-career
tags: [forward-deployed-engineer, career-growth, ai-agents, coding-agents, mcp]
link: ""
gmail_thread: "19e30e1aa193cc24"
---

## Summary

Weekly Update 520, the Saturday edition by Matt Burns, makes the case that the forward deployed engineer (FDE) is the durable AI job: within ten days OpenAI launched a $4B Deployment Company built around FDEs, Google Cloud's CEO recruited for the role with dozens of openings, Anthropic embedded FDEs at FIS to build an anti-money-laundering agent, and ServiceNow and Accenture started a joint programme. The feature explains what the role is and how to get there. The rest of the issue covers AWS's Strands Agents tool design that cut agent tokens by 96%, OpenCode as a hedge against Anthropic lock-in, building a team skills library for coding agents, GitLab's restructuring around the Jevons paradox, Claude Code's agent view, and VMware Tanzu's pitch for AI governance.

## Key takeaways

- An FDE embeds with a customer to turn a model into a working production system, which makes it a role for backend engineers who can ship and also handle customers; the suggested path is the AI engineering stack (LLM basics, RAG, agents, MCP, evals), fluency with coding agents, systems thinking, business sense and real shipped work. Google's US base bands run from about $127K to $265K depending on level.
- Design agent tools around intents, not endpoints: one "get latest invoice" tool replaced five chained API-wrapper calls, and serving tools from an MCP gateway with semantic search (only relevant tools per query) took token use from about 52K to 2K, then roughly halved it again.
- Treat coding-agent skills like shared code: keep them in version control grouped by use case, split mandatory ones (security, conventions) from optional role-specific ones, sync with one command, review contributions and flag skills untouched for 90 days.
- Model-agnostic coding agents (OpenCode, 157K GitHub stars) are rising as a hedge after Anthropic limited third-party access; switching provider is a config change.
- Better multi-session dashboards (Claude Code agent view) help, but developers say the blocker for agentic workflows is trust and reliability, not visibility.

## Links

### Feature

- [Forward deployed engineer is AI's hottest job as OpenAI and Google race to hire. Here's how to become one](https://thenewstack.io/forward-deployed-engineer-fde-openai-google/) — Defines the embedded role, lists the recent hiring push (OpenAI's $4B+ Deployment Company, Google Cloud's 59 openings in a week, Anthropic, ServiceNow and Accenture) and lays out the skills path, with Google's salary bands from Applied FDE to FDE IV.

### The New Stack Makers

- [Cut AI token usage by 96%? Here's how AWS Strands Agents does it](https://thenewstack.io/strands-agents-tool-design/) — Morgan Willis shows intent-based tools answering in one call what five endpoint tools needed, and AgentCore Gateway with semantic tool search sending only relevant tools, cutting tokens from about 52K to 2K.

### Essential reads

- Why the forward deployed engineer is tech's hottest job (January 2026) — TNS's earlier explainer on what FDEs do; linked only through a tracking redirect. (not read: failed)
- [Why 157,000 developers are hedging against Anthropic with OpenCode](https://thenewstack.io/anthropic-claudecode-opencode-split) — After Anthropic blocked third-party access, OpenCode passed Claude Code on GitHub stars as a provider-agnostic option where swapping models is one config change. (not read: fetch limit)
- [How to build a skills library for your engineering team](https://thenewstack.io/engineering-team-skills-library/) — Version-controlled Markdown skills grouped by use case, mandatory versus optional sets, one-command sync, contribution review, version dashboards and staleness flags at 90 days.
- GitLab is betting a 19th-century economic theory will shape its AI era — GitLab cuts staff and rebuilds its platform on the Jevons paradox bet that cheaper code means far more software to manage; linked only through a tracking redirect. (not read: fetch limit)
- Claude Code agent view is a better dashboard. Why aren't developers convinced? — TNS on developer scepticism; see Anthropic's own post: [Agent view in Claude Code](https://claude.com/blog/agent-view-in-claude-code) — a single CLI dashboard (`claude agents`) showing which sessions need input, are working or are done, with inline replies and backgrounding.
- Tanzu Platform's 15-year head start meets the AI moment — Argues VMware Tanzu's integration, governance and observability suit safe enterprise AI deployment; linked only through a tracking redirect. (not read: failed)

### Quote of the week

- Fivetran's CPO compares letting AI agents loose with warehouse queries to "using a Lamborghini to mow the lawn"; the source article is linked only through a tracking redirect. (not read: failed)

## Packages and tools

- [Strands Agents](https://github.com/strands-agents/sdk-python) — AWS's open-source model-driven agent SDK. · area: ai-llm
- [Amazon Bedrock AgentCore Gateway](https://aws.amazon.com/bedrock/agentcore/) — Managed MCP gateway with semantic tool search for agents. · area: ai-llm
- [OpenCode](https://github.com/sst/opencode) — Open-source, provider-agnostic terminal coding agent. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent; new agent view for managing parallel sessions. · area: ai-llm

## Worth learning next

- The FDE skill set as a career option for a senior backend engineer: RAG, agents, MCP, evals plus customer-facing delivery.
- Refactoring agent tools from endpoint wrappers to intent-level operations, and measuring token savings.
- A shared, versioned skills/AGENTS.md library for a team's coding agents.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e30e1aa193cc24)
