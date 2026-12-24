---
title: "“I miss Fable.”"
source: "The New Stack"
date: 2026-06-20
topic: ai-engineering
tags: [open-weight-models, vendor-lock-in, mcp, agent-identity, weekly-digest]
link: "https://thenewstack.io/losing-fable-open-weight-glm/"
gmail_thread: "19ee51e1769f90ef"
---

## Summary

The New Stack's weekly update, issue 525. The lead essay by Matt Burns uses Claude Fable being taken offline three days after launch by a U.S. government letter to argue that access to a hosted model is not ownership, and that open-weight models such as Z.ai's GLM-5.2, released the same week, are the hedge. Essential reads cover Vercel's eve agent framework (an agent is a directory of files), AWS's Kiro iOS app for supervising coding agents, AWS Context (a knowledge-graph service for agents), open-weight models becoming enterprises' second source during the Fable ban, Cursor, GitLab and Zed each rebuilding code hosting for agents, an enterprise authorisation layer for MCP, and agent identity. Webinars, an ebook promo and course plugs are left out.

## Key takeaways

- A hosted model can vanish overnight (pulled by its lab, repriced or blocked by regulators), so production AI features need a fallback model, ideally open weights you can run yourself.
- Keep model access behind your own abstraction (gateway or provider interface) so switching to a second source is a config change, not a rewrite; enterprises with open-weight coding models in place switched within days.
- Vercel's eve treats each agent as a directory of files mapped to capabilities and bundles the production infrastructure, applying file-based routing ideas to agents.
- Code hosting is being rethought for agent load: Cursor's Origin, GitLab's Project Switch and Zed's DeltaDB take different approaches as GitHub struggles with agent-driven traffic.
- MCP is getting enterprise authorisation so agents' tool access can be governed by the organisation's identity provider rather than per-server tokens; agent identity (agents far outnumbering humans) is becoming its own IAM problem.

## Links

### Lead story

- [Losing Fable made the best case yet for AI models you can run yourself](https://thenewstack.io/losing-fable-open-weight-glm/) — Matt Burns on why open, ownable models matter after a government directive took Fable offline. (not read: fetch limit)

### TNS essential reads

- [Vercel launches eve, an open-source framework that treats agents as directories](https://thenewstack.io/vercel-launches-eve-an-open-source-framework-that-treats-agents-as-directories/) — Each agent is a folder of files, with deployment infrastructure bundled in. (not read: fetch limit)
- Kiro goes mobile: AWS brings agentic coding supervision to the iPhone — An iOS app to monitor, steer and approve Kiro coding sessions away from the desk. (not read: link not resolved)
- "A data lake of nuance for AI agents to swim in": AWS Context gets shipshape on reasoning — AWS Context, a knowledge-graph service giving agents governed access to enterprise data relationships, rules and domain knowledge. (not read: link not resolved)
- Fable 5 ban: 4 open models responded before Anthropic could restore access — Open-weight coding models from Cohere, Moonshot and Zhipu became the instant second source. (not read: link not resolved)
- [Cursor, GitLab and Zed agree GitHub is breaking. They disagree on how to rebuild it.](https://thenewstack.io/cursor-origin-github-disruption/) — Three competing designs for agent-era code hosting. (not read: fetch limit)
- [MCP gets its missing enterprise authorization layer](https://thenewstack.io/mcp-gets-its-missing-enterprise-authorization-layer/) — How enterprise identity providers can now govern which tools agents reach over MCP. (not read: fetch limit)
- The agentic identity crisis: Why your security isn't ready for the AI revolution — Agents outnumber humans 144 to 1, and the case for agent IAM. (not read: link not resolved)

### TNS Makers

- JetBrains is selling independence as the rest of AI coding picks sides — Podcast with JetBrains' Mikhail Vink on staying vendor-neutral after the Cursor and Windsurf deals. (not read: link not resolved)

## Packages and tools

- [eve](https://vercel.com/blog/introducing-eve) — Vercel's open-source agent framework where an agent is a directory of files. · area: ai-llm
- [Kiro](https://kiro.dev/) — AWS's agentic IDE, now with an iOS companion app. · area: ai-llm

## Worth learning next

- A provider-agnostic LLM gateway in Node.js with fallback to a self-hosted open-weight model.
- OAuth-based authorisation for MCP servers and how it maps to an enterprise IdP.

## Source

- Issue on the web: https://thenewstack.io/losing-fable-open-weight-glm/
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ee51e1769f90ef)
