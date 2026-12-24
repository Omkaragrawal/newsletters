---
title: "Week in Review: AI Slop in Bug Bounties"
source: "The New Stack"
date: 2026-01-23
topic: security
tags: [open-source, ai-coding, agent-skills, platform-engineering, ai-regulation, weekly-digest]
link: ""
gmail_thread: "19beb27e263399a0"
---

## Summary

Issue 504 of The New Stack's weekly digest leads with cURL ending its bug bounty program because AI-generated "slop" reports swamped the maintainers. Around it: a warning from Arcjet's CEO that AI-written code nobody fully understands will eventually cause a major failure, a podcast with the CloudBees CEO on why "modernisation as migration" burns money, and reader favourites on platform companies buying frontend framework teams, metrics discipline for enterprise AI, agents versus skills, two years of AI in dev workflows, 2026 AI law deadlines and the accountability gap platform teams face. Event and webinar promos (KubeCon reception, MFT trends, CI/CD, Argo, cloud cost) are left out. The email only has tracking links; article URLs were found by title. The web fetch budget ran out for most links, so most bullets are from the issue's own text.

## Key takeaways

- Paying for bug reports creates an incentive for fabricated, AI-generated submissions: cURL removed the bounty altogether because report quality collapsed and triage time was drowning the maintainers; if you run a disclosure programme, budget for triage and consider dropping cash rewards.
- Shipping code faster than you understand it is the risk: the warning is that a core component written by AI and never properly reviewed will be the root cause of a large, public failure, so review and testing of AI output have to scale with its volume.
- Big-bang platform migrations are expensive: a CloudBees survey found 57% of enterprises spent over $1M on migrations last year, with about $315K lost per project to overruns; deliver customer value incrementally and give developers tool choice inside guardrails instead.
- Agents and skills solve different problems: an agent is a model plus system prompt, tools and a loop that holds state for a multi-step task; a skill is a declarative package of know-how loaded only when needed, which reuses expertise and protects the context window. Most systems want one general agent pulling in specialised skills.
- Platform teams are asked about security, cost and compliance without the authority to act on them, an accountability gap that has to be fixed with clear ownership.

## Links

### Tech talk

- Arcjet's David Mytton on AI-written code and a coming "Challenger" disaster — Argues developers ship more AI-written code faster without understanding it, and agrees with Simon Willison that an unreviewed AI-written core component will cause a major failure. (not read: link not resolved)

### TNS Makers

- [CloudBees CEO: Why Migration Is a Mirage Costing You Millions](https://thenewstack.io/cloudbees-ceo-why-migration-is-a-mirage-costing-you-millions/) — Anuj Kapur says treating modernisation as wholesale migration drains budgets and morale; a CloudBees survey found 57% of enterprises spent over $1M on migrations and lost about $315K per project to overruns, and apps often outlive the executives who order their replacement. He recommends focusing on customer value, developer tool flexibility and light guardrails.

### Week in review

- [Drowning in AI slop reports, cURL ends bug bounties](https://thenewstack.io/drowning-in-ai-slop-reports-curl-ends-bug-bounties/) — Interview with Daniel Stenberg on closing cURL's bug bounty to remove the reward for made-up reports; quality fell so far that even reports that don't look AI-generated were worse. (not read: fetch limit)

### Reader favourites

- [Why platform companies keep buying frontend framework teams](https://thenewstack.io/why-platform-companies-keep-buying-frontend-framework-teams/) — Uses Cloudflare's purchase of the company behind Astro as the latest in a run of such deals and weighs the risks and rewards for framework users. (not read: fetch limit)
- [Why enterprise AI breaks without metrics discipline](https://thenewstack.io/why-enterprise-ai-breaks-without-metrics-discipline/) — Agentic AI testing is moving fast, but many companies can't show a consistent, trustworthy impact that justifies the spend without disciplined metrics. (not read: fetch limit)
- [AI agents or skills? Why the answer is 'both'](https://thenewstack.io/ai-agents-or-skills-why-the-answer-is-both/) — Defines an agent as a model with system prompt, tools and an agentic loop managing state, and a skill as a declarative bundle of procedural knowledge loaded progressively. Build an agent for orchestration, state, evals and firm scope; build a skill for reusable know-how, contributions from non-developers and saving context; combine them in most systems.
- [Lessons from 2 years of integrating AI into development workflows](https://thenewstack.io/lessons-from-2-years-of-integrating-ai-into-development-workflows/) — Says the real gain is reduced friction, such as understanding legacy code and adopting new technology, rather than raw code output. (not read: fetch limit)
- [A Field Guide to 2026 Federal, State and EU AI Laws](https://thenewstack.io/a-field-guide-to-2026-federal-state-and-eu-ai-laws/) — Lists the key 2026 compliance deadlines, the documentation each regime requires and how to prepare systems for it. (not read: fetch limit)
- [Caught in the Middle: The New Role of Platform Teams](https://thenewstack.io/caught-in-the-middle-the-new-role-of-platform-teams/) — Platform teams field questions from security, finance and compliance without the authority to act; explains the accountability gap and what needs to change. (not read: fetch limit)

## Packages and tools

- [curl](https://github.com/curl/curl) — Command-line tool and library for transferring data with URLs; its project ended its bug bounty over AI-generated reports. · area: http-networking
- [Astro](https://github.com/withastro/astro) — Content-focused web framework whose company was acquired by Cloudflare. · area: frontend-ui
- [Arcjet](https://arcjet.com/) — Developer security platform (bot protection, rate limiting) embedded in app code. · area: security
- [CloudBees](https://www.cloudbees.com/) — CI/CD and software delivery platform. · area: devops-infra

## Worth learning next

- How to run a vulnerability disclosure process that survives AI-generated noise: triage templates, reproduction requirements, rate limits on reporters.
- Review practices for AI-written code in a Node.js backend: tests that pin behaviour, ownership of every merged change, and limits on PR size.
- Agent skills (for example Claude Code skills) versus sub-agents, and when each keeps context small.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19beb27e263399a0)
