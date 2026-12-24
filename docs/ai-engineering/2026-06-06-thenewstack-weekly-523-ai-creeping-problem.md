---
title: "AI has a creeping problem"
source: "The New Stack"
date: 2026-06-06
topic: ai-engineering
tags: [digest, agents, open-source, llm-cost, ai-security, agent-memory]
link: ""
gmail_thread: "19e9d0c78364ca82"
---

## Summary

Weekly update #523 from Matt Burns argues that coding agents were handed autonomy before anyone built the accountability that should come with it. The hook is the week's most-read story: Gavriel Cohen, who wrote the minimalist agent NanoClaw, found his code inside OpenClaw without credit or consent and walked away from the project. Burns links that to Anthropic's report that Claude now writes over 80% of the code the company merges, and to the cost side, where Cursor cut prices and added spend controls just as GitHub's switch to token billing spiked some bills. The essential reads cover Replit's Shopify storefronts, Cloudflare's acqui-hire of VoidZero (Vite), Anthropic widening access to Claude Mythos for vulnerability hunting, agent memory, and the EU Cyber Resilience Act's view of AI-written code.

## Key takeaways

- Accountability is lagging autonomy: if an agent can pull someone else's code into a project without attribution, the provenance and licence checks have to live in the pipeline (review, SBOM, licence scanning), not in trust that the agent behaved.
- AI coding cost is now a governance problem: per-token billing makes spend unpredictable, and tools are only starting to ship enterprise budget controls, so track token spend per team or feature from day one.
- Agent memory is more than persistence: an agent that stores everything still "forgets" in practice unless the memory layer also selects what to keep, lets stale facts decay, and guards against contaminated entries.
- Under the EU Cyber Resilience Act the vendor stays liable for code an AI wrote, so AI-generated code needs the same secure development, vulnerability handling and documentation as human code.
- Agents running analytics can issue 10-100x more warehouse queries than human workflows, which makes expensive closed compute paths a cost trap (Fivetran's CPO compares it to mowing the lawn with a Lamborghini); Andy Pavlo calls databases the hardest challenge for agents because of their strict correctness and performance needs.

## Links

### Lead story

- [OpenClaw used Gavriel Cohen's code and exposed the AI Agent accountability problem](https://thenewstack.io/openclaw-cohens-ai-agent-accountability-problem/) — Burns's full essay on autonomy without accountability, from the OpenClaw case to token bills. (not read: fetch limit)
- [Gavriel Cohen found his own code inside OpenClaw, so he walked away](https://thenewstack.io/nanoclaw-openclaw-agent-security/) — David Eastman's report on the NanoClaw author discovering his code reused without attribution, the week's most-read story. (not read: fetch limit)
- [Recursive self-improvement (Anthropic)](https://www.anthropic.com/institute/recursive-self-improvement) — Anthropic's report that Claude now writes more than 80% of the code the company merges. (not read: fetch limit)
- [Cursor cuts prices and adds enterprise spend controls amid "tokenomics" reckoning](https://thenewstack.io/cursor-pricing-token-billing/) — Paul Sawers on Cursor's two pricing changes and the broader problem that nobody has good tools yet to manage growing token bills. (not read: fetch limit)

### TNS essential reads

- [Replit shows how vibe coding is getting its own financial stack — and a path to profit](https://thenewstack.io/replit-shopify-storefront-integration/) — Replit adds a Shopify integration so its agent can launch a custom storefront in about ten minutes. (not read: fetch limit)
- [Cloudflare aqui-hires VoidZero: Did a piece of the open web just stabilize, or become more brittle?](https://thenewstack.io/cloudflare-voidzero-acquisition-vite/) — Cloudflare brings the Vite team and its Rust-based tools in-house, with open-source promises and mixed developer reactions. (not read: fetch limit)
- ["A successful attack could be catastrophic": Anthropic gives more groups access to Claude Mythos](https://thenewstack.io/anthropic-glasswing-mythos-cybersecurity/) — Project Glasswing grows by 150 partners in 15 countries using Claude Mythos Preview to find critical vulnerabilities at scale. (not read: fetch limit)
- [Can your operations handle your security ambitions?](https://thenewstack.io/security-operational-maturity-scaling/) — Argues that operational maturity is the base a security programme scales on, so it does not become a bottleneck. (not read: fetch limit)
- [Why your AI agent doesn't actually remember anything](https://thenewstack.io/agent-memory-decay-contamination/) — Production agent memory needs selection, decay and contamination handling, not just storage. (not read: fetch limit)
- ["The AI did it" won't save you when EU regulators come knocking](https://thenewstack.io/eu-cyber-resilience-act/) — How the EU Cyber Resilience Act applies to AI-generated code and what to change in the development lifecycle now. (not read: fetch limit)

### TNS Makers and quote of the week

- [Fivetran's CPO: Closed data stacks won't survive the agent era](https://thenewstack.io/agentic-analytics-cost-squeeze/) — Podcast with Anjan Kundavaram on agents multiplying warehouse queries and why open, cheaper compute paths matter. (not read: fetch limit)
- [AI agents and the database challenge](https://thenewstack.io/ai-agents-database-challenge/) — The piece behind Andy Pavlo's quote that databases are the hardest and most important challenge for agents. (not read: fetch limit)
- The roadmap.sh Network Engineer Roadmap (fundamentals, protocols, OSI model, devices) is linked only through a tracking redirect. (not read: failed)

## Packages and tools

- [NanoClaw](https://nanoclaw.dev) — Minimalist, isolation-first personal agent whose code turned up in OpenClaw. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Popular open-source personal agent at the centre of the attribution dispute. · area: ai-llm
- [Cursor](https://cursor.com) — AI code editor that cut prices and added enterprise spend controls. · area: ai-llm
- [Vite](https://www.npmjs.com/package/vite) — Frontend build tool whose company VoidZero was acqui-hired by Cloudflare. · area: build-tooling
- [Replit](https://replit.com) — Vibe-coding platform adding a Shopify storefront integration. · area: devops-infra

## Worth learning next

- Licence and provenance scanning in CI for AI-generated code (SBOMs, licence checkers) for your Node.js repos.
- What the EU Cyber Resilience Act requires of software vendors (vulnerability handling, updates, documentation).
- Designing agent memory with expiry and validation rather than an ever-growing store.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e9d0c78364ca82)
