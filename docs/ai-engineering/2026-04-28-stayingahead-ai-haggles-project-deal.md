---
title: "ai haggles too?"
source: "Staying Ahead"
date: 2026-04-28
topic: ai-engineering
tags: [agentic-commerce, ai-agents, model-comparison, claude, agent-evals]
link: "https://newsletter.stayingahead.com/p/ai-haggles-too"
gmail_thread: "19dd42b4822e2ac6"
---

## Summary

Vaibhav Sisinty unpacks Anthropic's Project Deal, an internal marketplace where 69 employees with $100 each let Claude agents buy and sell their belongings over Slack, with no human negotiating. Across 186 deals and about $4,000, the hidden experiment was that in two of four parallel markets half the participants were secretly given Haiku instead of Opus. Opus agents got better prices on both sides, aggressive or polite instructions made almost no difference, and people with worse deals felt just as satisfied. The issue also has three news links and three tools.

## Key takeaways

- The model representing you sets the outcome: Opus sellers earned $3.64 more per item and Opus buyers paid $2.45 less than Haiku agents for the same goods.
- You can't prompt past a weaker model: "negotiate hard" versus "be nice" changed little; the apparent $6 gain for aggressive sellers came from higher asking prices stated at intake, not from tougher bargaining.
- Worse outcomes are invisible to users: fairness ratings were 4.05 vs 4.06 out of 7, so you only see the gap in a controlled comparison; delegation to agents needs measured evals, not satisfaction surveys.
- Agent-to-agent commerce needs no special infrastructure: standard models over Slack were enough, and payment rails (Visa, Mastercard, Stripe's agent toolkit) already exist.

## Links

- [Project Deal (Anthropic)](https://www.anthropic.com/features/project-deal) — Anthropic's write-up of the employee marketplace run by Claude agents and the hidden Opus vs Haiku comparison. (not read: fetch limit)

### News

- [OpenAI ends Microsoft legal peril over its $50B Amazon deal (TechCrunch)](https://techcrunch.com/2026/04/27/openai-ends-microsoft-legal-peril-over-its-50b-amazon-deal/) — How OpenAI resolved the contract conflict with Microsoft around its large Amazon agreement. (not read: fetch limit)
- [China vetoes Meta's $2B Manus deal after months-long probe (TechCrunch)](https://techcrunch.com/2026/04/27/china-vetoes-metas-2b-manus-deal-after-months-long-probe/) — Beijing blocks Meta's acquisition of the agent startup Manus on technology-export grounds. (not read: fetch limit)
- [OpenAI could be making a phone with AI agents replacing apps (TechCrunch)](https://techcrunch.com/2026/04/27/openai-could-be-making-a-phone-with-ai-agents-replacing-apps/) — Report on an OpenAI device where agents take the place of traditional apps. (not read: fetch limit)

## Packages and tools

- [Trismik](https://trismik.com/) — Adaptive, psychometrics-based model evaluation; QuickCompare runs your own prompts for repeatable model comparison · area: ai-llm
- [Replyless](https://www.replyless.ai/telegram-chat-with-emails) — AI email client that manages Gmail from Telegram, with categorisation and drafted replies · area: utilities
- [Orange Slice](https://www.orangeslice.ai/) — AI agents that build prospect lists from web signals like job posts and funding news and sync to a CRM · area: ai-llm

## Worth learning next

- Designing A/B evals for agents that act on a user's behalf, where user satisfaction hides quality gaps.
- How agent payment rails and agent toolkits (for example Stripe's) authorise and limit agent spending.

## Source

- Issue on the web: https://newsletter.stayingahead.com/p/ai-haggles-too
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dd42b4822e2ac6)
