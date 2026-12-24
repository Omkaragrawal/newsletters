---
title: "Making AI agents work in the real world"
source: "Refactoring"
date: 2026-01-21
topic: ai-engineering
tags: [ai-agents, agent-design, agent-observability, human-in-the-loop, browser-automation, reliability]
link: "https://refactoring.fm/p/making-ai-agents-work-in-the-real"
gmail_thread: "19bdf93c61d29d62"
---

## Summary

Luca Rossi's primer, written with input from the AWS Amazon Nova team, on why agents that look flawless in demos fall apart in production. He places AI systems on an autonomy spectrum (chatbots respond, copilots assist with a human approving, agents act on their own), breaks an agent into three required parts (model, tools, orchestrator, with memory treated as a tool or orchestrator concern rather than a fourth layer), and surveys where agents pay off today: narrow workflow automation and UI automation of legacy systems that have no usable API. The second half is a production checklist: compounding errors, testing and observability for non-deterministic systems, scale concerns (auth, security, escalation, latency and cost) and a bias to buy non-core agent infrastructure.

## Key takeaways

- Per-step reliability multiplies: at 95% per step, a 20-step agent workflow succeeds only about 36% of the time, which is why short happy-path demos mislead; keep workflows short and make each step easy.
- Human-in-the-loop heuristic: let the agent proceed on reversible, low-cost actions; require approval for irreversible or high-stakes ones (moving money, deleting data, external communication), and build escalation paths from day one.
- Make task success rate the headline metric and iterate on it with evals.
- Log every step's inputs, outputs and latency so a run can be traced from trigger to completion; non-deterministic failures are otherwise hard to reproduce.
- Agents that work today are narrow and bounded (CRM updates, invoice processing, onboarding, phone screening, browser automation of legacy UIs), with a clear human baseline to beat; open-ended, long-running or high-stakes customer-facing agents are not reliable yet.
- Cited numbers: McKinsey found about eight in ten companies use gen AI but roughly as many see no material impact, with 90% of function-specific use cases stuck in pilot; a Gartner poll put autonomous agent deployment at about 15% of tech leaders; PwC found 64% of agent deployments target workflow automation.
- An agent is a system: a better model doesn't fix flaky tools or an orchestrator that can't recover from errors.

## Links

- [Seizing the agentic AI advantage (McKinsey)](https://www.mckinsey.com/capabilities/quantumblack/our-insights/seizing-the-agentic-ai-advantage) — The report behind the "gen AI paradox": broad adoption of gen AI with little bottom-line impact and most use cases stuck in pilots, with agents pitched as the way out. (not read: fetch limit)
- [PwC's AI Agent Survey](https://www.pwc.com/us/en/tech-effect/ai-analytics/ai-agent-survey.html) — Survey of executives on agent adoption, cited for the figure that most deployments focus on workflow automation. (not read: fetch limit)
- [Amazon Nova](https://aws.amazon.com/nova/) — AWS's family of foundation models and agent tooling, the article's partner; Nova Act is its managed browser-automation agent service, claimed at 90%+ reliability on early enterprise workflows versus an industry 60-70%. (not read: fetch limit)

## Packages and tools

- [Amazon Nova Act](https://aws.amazon.com/nova/) — Managed AWS service for agents that automate browser workflows (QA, form filling, data extraction). · area: ai-llm
- [LangSmith](https://www.langchain.com/langsmith) — Tracing and evaluation platform for LLM apps and agents. · area: observability
- [Langfuse](https://github.com/langfuse/langfuse) — Open-source LLM observability, tracing and evals. · area: observability
- [LangChain](https://www.npmjs.com/package/langchain) — Framework for building LLM apps and custom agents. · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Python framework for multi-agent "crews" built from scratch. · area: ai-llm
- [n8n](https://github.com/n8n-io/n8n) — Workflow automation platform with AI agent nodes, low/no-code. · area: devops-infra
- [Lindy](https://www.lindy.ai/) — No-code platform for building AI agents for business workflows. · area: ai-llm
- [Zapier Agents](https://zapier.com/agents) — No-code agents on top of Zapier's app integrations. · area: ai-llm
- [Telli](https://www.telli.com/) — Voice AI agent platform, used by Zenjob for a phone-screening agent. · area: ai-llm
- [Retool](https://retool.com/) — Internal-tool builder where Zenjob surfaced the screening agent to operators. · area: frontend-ui

## Worth learning next

- Designing approval gates and escalation in a Node.js agent loop: classify tool calls by reversibility and route risky ones to a human queue.
- Agent tracing with OpenTelemetry-style spans per step (inputs, outputs, latency, cost) and computing task success rate from traces.
- Measuring per-step reliability with evals to decide how many steps a workflow can safely have.

## Source

- Issue on the web: https://refactoring.fm/p/making-ai-agents-work-in-the-real
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bdf93c61d29d62)
