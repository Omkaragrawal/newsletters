---
title: "The revised rules of engineering management with Will Larson"
source: "The Pragmatic Engineer"
date: 2026-10-21
topic: engineering-career
tags: [engineering-management, leadership, career-growth, tech-lead, staff-engineer]
link: "https://newsletter.pragmaticengineer.com/p/the-revised-rules-of-engineering"
gmail_thread: "1a15f6d847ef5702"
---

## Summary

A podcast episode with Will Larson (CTO of Imprint, formerly at Carta, Calm, Stripe, Uber, Yahoo and Digg) on how the unwritten rules of engineering management have changed since the 2010s. He argues that management practice in the zero-interest-rate (ZIRP) era centred on hiring and retention, so managers were told to stay out of technical decisions and to solve problems with process or headcount. Today managers are expected to be hands-on technologists, managers have larger teams, and tech lead managers are in demand. He also tells inside stories from Digg's v4 rewrite and Yahoo's server "black market," and gives middle managers a blunt message: re-skill or retire.

## Key takeaways

- The Digg v4 rewrite shipped against a hard deadline with serious performance problems; the root cause was Python memory leaks from developers new to the language. Larson thinks Digg would have declined anyway because of Facebook, Reddit and Google algorithm changes.
- Incentives drive behaviour: making a cofounder approve every server purchase at Yahoo created an internal server-trading market and kept old, power-hungry machines running.
- "Hiring is the least interesting way to solve every problem." In the 2010s managers were discouraged from technical solutions and fell back on process, scheduling and headcount.
- Putting the highest-paid engineers on no on-call rotation helped retention but hurt reliability, because teams stopped feeling the pain of their own outages.
- At Staff+ levels, putting business problems ahead of "interesting" problems is now the baseline expectation.
- Engineering managers now often run 12-14 reports instead of 4-8, and tech lead managers (builders who can handle, but do not seek, bureaucratic work) are in high demand. "Never make a technical decision again" is outdated advice.
- Engineering executives need to be both technologists (what to build and whether choices make sense) and bureaucrats (incentives, process, functions outside their expertise).

## Links

### Takeaways from the conversation

- [Digg V4](https://lethain.com/digg-v4/) — Larson's own account of the Digg v4 rewrite launch: it broke repeatedly and needed weeks of emergency fixes (including rewriting the MyNews feature on Redis and chasing a Python mutable-default-argument bug). He still thinks launching was right given the company's position, but regrets how recklessly it was done.
- [ZIRP explains the world](https://www.readmargins.com/p/zirp-explains-the-world) — A 2020 Margins essay by Ranjan Roy arguing that near-zero interest rates push investors toward riskier bets such as venture-backed startups, which in turn props up money-losing, subsidised-growth business models.
- [Tech lead managers are a career trap](https://lethain.com/tech-lead-managers/) — Larson argues the tech lead manager role is harder to do well than plain people management, because splitting time between managing and hands-on work tends to produce micromanagement and neglected duties, so he advises new managers not to start there.

### In this episode

- [The Engineering Executive's Primer](https://lethain.com/eng-execs-primer/) — Larson's announcement of his O'Reilly book drawn from his time leading engineering at Calm, covering working with CEOs, measuring engineering, board reporting and planning.
- [Staff Engineer](https://www.amazon.com/Staff-Engineer-Leadership-beyond-management/dp/1736417916) — Larson's book on the Staff+ engineering track and how senior engineers lead without managing (summary from the article)
- [An Elegant Puzzle](https://www.amazon.com/dp/1732265186) — Larson's book on the systems and practices of engineering management (summary from the article)
- [Crafting Engineering Strategy](https://craftingengstrategy.com/) — The site for Larson's book on engineering decision-making, which walks through how to write a strategy, refinement tools like systems modelling and Wardley maps, and case studies including several on adopting LLMs.

### Mentions during the episode

- [Apple IIc](https://en.wikipedia.org/wiki/Apple_IIc) — Wikipedia's article on Apple's compact 1984 Apple II model, which built the floppy drive and expansion features onto the motherboard, sold below expectations partly over software compatibility, and was replaced by the IIc Plus in 1988.
- [Multi-user dungeon](https://en.wikipedia.org/wiki/Multi-user_dungeon) — Wikipedia's history of MUDs, the mostly text-based multiplayer worlds that grew from Colossal Cave Adventure and Zork through the Essex MUD, AberMUD, LPMud and DikuMUD, with their main styles and their influence on later MMORPGs.
- [mIRC](https://en.wikipedia.org/wiki/MIRC) — Wikipedia's entry on mIRC, the trialware Windows IRC client first released in 1995, covering its scripting language, DCC file sharing, version history and the abusive-script security problems that led to changes in version 6.17.
- [JET Programme](https://jetprogramusa.org) — The US site for the Japan Exchange and Teaching Programme, the government-run exchange founded in 1987 that places participants in Japanese schools and offices, with application timelines, events with coordinators and alumni, and FAQs.
- [Yahoo Search BOSS](https://en.wikipedia.org/wiki/Yahoo_Search_BOSS) — Wikipedia entry on Yahoo's 2008 developer platform that exposed the Yahoo Search index as an API and later as hosted search; it was shut down in 2016.
- [Digg](https://en.wikipedia.org/wiki/Digg) — Wikipedia's history of Digg, the social news site launched in 2004 that lost much of its audience after its 2010 redesign, was sold off in 2012 and was later bought back by Kevin Rose and Alexis Ohanian and relaunched as an AI-driven aggregator.
- [The Phoenix Project](https://www.amazon.com/dp/0988262592) — The DevOps novel about fixing a failing IT organisation, mentioned in the discussion of operations culture (summary from the article)
- [Site Reliability Engineering](https://www.google.com/books/edition/_/iXnw0QEACAAJ) — Google's book on how it runs production systems, referenced in the on-call and reliability discussion (summary from the article)
- [The Mythical Man-Month](https://www.amazon.com/dp/B0722G5TKZ) — Fred Brooks' essays on software project management, including why adding people to a late project makes it later (summary from the article)
- [Revised rules of engineering leadership](https://lethain.com/revised-rules-of-engineering-leadership) — Larson's 2026 post that this episode is built on: individuals can now drive large migrations, durable teams with domain context matter more, and leaders must make fast, binding decisions to benefit from AI. He cites Imprint going from about 6 to 200-400 deploys a week.
- [Parkinson's law](https://en.wikipedia.org/wiki/Parkinson%27s_Law) — Wikipedia's article on C. Northcote Parkinson's 1955 observations that work expands to fill the time allotted and that bureaucracies grow regardless of workload, with later corollaries, his Admiralty and Colonial Office examples and his tongue-in-cheek theory of committee size.
- [Seeing Like a State](https://www.amazon.com/dp/0300078153) — James C. Scott's book on how centralised schemes to make systems legible tend to fail, cited when discussing process and measurement (summary from the article)
- [Salary Negotiation: Make More Money, Be More Valued](https://www.kalzumeus.com/2012/01/23/salary-negotiation) — Patrick McKenzie's 2012 essay urging engineers to negotiate: wait until the employer wants to hire you, avoid naming a number first, and trade across the whole package rather than base pay alone.
- [How to become a tech influencer](https://lethain.com/tech-influencer) — Larson argues that few people truly shape the industry through writing, so a handful of strong pieces with a plan for distribution beats prolific output, and follower counts are a weak measure of influence.
- [Being Glue](https://www.noidea.dog/glue) — Tanya Reilly's talk and post on "glue work" (onboarding, reviews, unblocking others) that keeps projects moving but often goes unrewarded, with advice on sharing it deliberately and making its impact visible.
- [Thinking in Systems](https://www.amazon.com/Thinking-Systems-Donella-H-Meadows/dp/1603580557) — Donella Meadows' primer on systems thinking, stocks and flows, which Larson recommends (summary from the article)
- [Practical TLA+](https://www.amazon.com/Practical-TLA-Planning-Driven-Development-ebook/dp/B07FMHX7M2) — Hillel Wayne's book on using the TLA+ specification language to plan and verify designs (summary from the article)

## Packages and tools

- [Linear](https://linear.app) — Issue tracking and project planning tool, mentioned as part of the modern engineering tooling stack · area: utilities
- [Jira](https://www.atlassian.com/software/jira) — Atlassian's issue and project tracker, mentioned in the discussion of process and planning · area: utilities
- [Slack AI agents](https://slack.com/ai-agents) — Slack's agent features for running AI assistants inside workspaces, mentioned as part of how work is changing · area: ai-llm
- [Python](https://www.python.org/) — The language Digg v4 was rewritten in; memory leaks from developers new to it caused the launch's performance problems · area: runtime

## Worth learning next

- Designing on-call and automated incident mitigation for services you own (Kubernetes alerting and runbooks)
- Staying technical as a lead: reviewing system design decisions on Node.js and Kafka services

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-revised-rules-of-engineering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a15f6d847ef5702)
