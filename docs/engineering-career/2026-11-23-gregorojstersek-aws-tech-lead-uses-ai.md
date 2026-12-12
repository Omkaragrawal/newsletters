---
title: "How AWS's Tech Lead Works and Uses AI"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-11-23
topic: engineering-career
tags: [tech-lead, leadership, ai-adoption, coding-agents]
link: "https://newsletter.eng-leadership.com/p/how-awss-tech-lead-works-and-uses"
gmail_thread: "1a204b0d8e3c34d9"
---

## Summary

A case study (from the book The Multiplier Mindset) of an AWS tech lead who owns internal MCP tools. It covers what makes her effective as a lead without formal authority, how she multiplies her team through sponsorship and written mechanisms, and how her use of AI for code shifted from agent-driven sprints to a context- and guardrail-first approach.

## Key takeaways

- Three success factors: deep product/business understanding, emotional intelligence as the "operational layer" of leadership, and thinking big about direction.
- Multiply others by deliberately not solving problems yourself when someone else can grow into them; then coach, sponsor and make their work visible to decision makers.
- Use written mechanisms to reduce friction: a doc for every proposal, a shared roadmap with owners and dates, a weekly cross-team summary; define a "path to green" in conflicts.
- Agent-driven sprint planning felt efficient but shifted load onto reviewers; context and guidelines are what make AI-generated code good.
- Bottom-up AI learning communities (demos, workshops, sharing failures) work better than top-down adoption mandates.
- Store docs and API specs where agents can retrieve them via RAG to cut token spend.

## Links

- [Working Backwards](https://www.allthingsdistributed.com/2006/11/working_backwards.html) — Werner Vogels' 2006 post on Amazon's process of starting from the customer and working back to the least technology needed, defining a product through a press release, an FAQ, the customer experience and a user manual before building; she uses these documents to align teams.

## Packages and tools

- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol for connecting AI assistants and agents to external tools and data sources; the tech lead runs several internal MCP servers in AWS Customer Experience, including one that generates UIs · area: ai-llm
- [Amazon Q Developer](https://aws.amazon.com/q/developer/) — AWS's AI coding assistant, through which teams first used her UI-generating MCP tool · area: ai-llm
- [Kiro](https://kiro.dev/) — AWS's agentic IDE built around spec-driven development; teams later used her MCP tool through it · area: ai-llm
- [Amazon Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) — AWS service for deploying and running AI agents; the subject of one of her AI learning series workshops · area: ai-llm
- [AWS Resource Explorer](https://aws.amazon.com/resourceexplorer/) — AWS service for searching resources across Regions and accounts; she was tech lead for its console along with Tag Editor and Resource Groups · area: devops-infra

## Worth learning next

- Writing design docs and PRFAQ-style "working backwards" proposals as a backend lead.
- Setting team-level coding-agent guidelines (context files, review rules, guardrails).

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-awss-tech-lead-works-and-uses
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a204b0d8e3c34d9)
