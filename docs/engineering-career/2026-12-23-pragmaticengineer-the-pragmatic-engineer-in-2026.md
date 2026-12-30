---
title: "The Pragmatic Engineer in 2026"
source: "The Pragmatic Engineer"
date: 2026-12-23
topic: engineering-career
tags: [year-in-review, coding-agents, software-factory, ai-industry, career-growth]
link: "https://newsletter.pragmaticengineer.com/p/the-pragmatic-engineer-in-2026"
gmail_thread: "1a2a30427e780d05"
---

## Summary

Gergely Orosz's year-end wrap-up of 2026: the five most-read articles and his personal favourites, the most popular podcast episodes, the industry trends tracked week by week in The Pulse, and what the newsletter team did in its fifth year. The through-line is that agents turned out far more capable than expected: by December most engineers no longer type code by hand, code review is becoming optional, and teams are building "software factories" for generation, validation, bug fixing, deployment and monitoring, with no settled best practices yet.

## Key takeaways

- The year's defining shift: agents got good enough that hand-writing code is fading, so the engineering work moves to building and running the automation around code (software factories, validation, review substitutes), and there are no established best practices for it yet.
- AI cost became a leadership problem: "tokenmaxxing" in April was short-lived because token bills broke budgets, companies were cutting token spend by May, and by September several were moving to open models to cut AI spend sharply.
- Role demand is shifting: Forward Deployed Engineer listings grew about fourfold year on year, while specialised iOS, Android and frontend roles kept declining as AI makes it easier to work full stack.
- Infra assumptions broke: a drone strike took down AWS's Dubai and Bahrain regions in March, and in September AWS told customers data in me-south-1 was permanently lost, a first for AWS; there were also GPU and then CPU shortages at cloud providers. Multi-region and backup plans need revisiting.
- Security got worse: maintainers were flooded with AI-generated vulnerability reports, breaches became common enough to call for rethinking software security (Railway's postmortem, a two-week attack on Perplexity, a week-long HashiCorp outage after a breach).
- Fundamentals still matter: the list deliberately includes distributed systems (Kleppmann), performance (Muratori), resilience (Sam Newman) and formal methods (Hillel Wayne) next to the AI-era episodes.

## Links

### Most popular articles

- [When AI writes almost all code, what happens to software engineering?](https://newsletter.pragmaticengineer.com/p/when-ai-writes-almost-all-code-what) — January piece, the year's most read, on what engineering means once agents write most code; a year later human engineering still looks important. (not read: from issue text)
- [Why is Meta destroying its engineering organization?](https://newsletter.pragmaticengineer.com/p/why-is-meta-destroying-its-engineering) — Meta's layoffs in its best business year, moving 20-30% of engineers to AI training, and underfunded infra teams. (not read: from issue text)
- Meta's most embarrassing outage — Coverage of the outage linked to underfunded infrastructure teams. (not read: from issue text; redirect-only link)
- Meta's wave of resignations — Coverage of the self-inflicted departures that followed. (not read: from issue text; redirect-only link)
- [Inside OpenAI's agentic software factory](https://newsletter.pragmaticengineer.com/p/openai-software-factory) — How Codex took over work inside OpenAI and the engineering challenges at a billion users. (not read: from issue text)
- [Are AI agents actually slowing us down?](https://newsletter.pragmaticengineer.com/p/are-ai-agents-actually-slowing-us) — Regressions and outages possibly tied to over-eager AI use at Anthropic, Amazon and other big companies. (not read: from issue text)
- [How Codex is built](https://newsletter.pragmaticengineer.com/p/how-codex-is-built) — How OpenAI's Codex team builds and uses its coding agent. (not read: from issue text)

### Personal favourites

- [What's a 'software factory' anyway?](https://newsletter.pragmaticengineer.com/p/what-is-a-software-factory) — Pins down what the term means and what it doesn't. (not read: from issue text)
- [The state of the tech industry in 2026](https://newsletter.pragmaticengineer.com/p/the-state-of-the-tech-industry-in) — What changed and what stayed the same, such as teams, planning and non-engineers still not shipping to production at most places. (not read: from issue text)
- How software engineering is changing: a tale of two eras — Essay challenge winner Neil Kakkar on shipping nearly 10x more to production and the costs of that pace. (not read: from issue text; redirect-only link)
- Inference engineering for software engineers — Concepts, trade-offs and practices of inference engineering as a likely part of the full-stack toolset. (not read: from issue text; redirect-only link)
- [Software engineering at a proprietary trading company: Optiver](https://newsletter.pragmaticengineer.com/p/optiver) — A firm with no VC money or external customers that builds custom hardware and software, and hit the same AI inflection point with Opus 4.5. (not read: from issue text)
- [What is happening with code reviews?](https://newsletter.pragmaticengineer.com/p/what-is-happening-with-code-reviews) — Review is fading because humans can't keep up with AI-generated volume; asks what reviews were for and how to get those benefits otherwise. (not read: from issue text)

### Podcast: most popular episodes

- The Pragmatic Engineer podcast page — Index of all episodes. (not read: from issue text; redirect-only link)
- [Building Claude Code with Boris Cherny](https://newsletter.pragmaticengineer.com/p/building-claude-code-with-boris-cherny) — The story and design decisions behind Claude Code. (not read: from issue text)
- [The creator of Clawd: "I ship code I don't read"](https://newsletter.pragmaticengineer.com/p/the-creator-of-clawd-i-ship-code) — Peter Steinberger on how agents changed his way of building compared with PSPDFKit. (not read: from issue text)
- [Software engineering after code becomes cheap with Satya Nadella](https://newsletter.pragmaticengineer.com/p/software-engineering-after-code-becomes) — Microsoft's CEO on the next generation of software engineering and why every company should build a software factory. (not read: from issue text)
- DHH's new way of writing code — David Heinemeier Hansson going from AI sceptic to building with agents. (not read: from issue text; redirect-only link)
- Designing Data-intensive Applications with Martin Kleppmann — Distributed systems fundamentals. (not read: from issue text; redirect-only link)
- [AI Skills with Matt Pocock](https://newsletter.pragmaticengineer.com/p/ai-skills-with-matt-pocock) — The author of popular agent skills on why fundamentals matter more now. (not read: from issue text)
- [The third golden age of software engineering, with Grady Booch](https://newsletter.pragmaticengineer.com/p/the-third-golden-age-of-software) — Change on this scale has happened at least twice before and felt existential then too. (not read: from issue text)
- [Building Pi, and what makes self-modifying software so fascinating](https://newsletter.pragmaticengineer.com/p/building-pi-and-what-makes-self-modifying) — A self-modifying agent harness as a new primitive. (not read: from issue text)
- [Building OpenCode with Dax Raad](https://newsletter.pragmaticengineer.com/p/opencode) — Design decisions behind the leading open-source coding harness. (not read: from issue text)
- [How Anthropic builds software in 2026 with Katelyn Lesse](https://newsletter.pragmaticengineer.com/p/how-anthropic-builds-software-in) — The API rewrite from Python to Rust, and how code review and on-call work there. (not read: from issue text)

### Podcast: more episodes

- [TypeScript, C# and Turbo Pascal with Anders Hejlsberg](https://newsletter.pragmaticengineer.com/p/typescript-c-and-turbo-pascal-with) — Language design history. (not read: from issue text)
- [Kubernetes and retiring at the top with Kelsey Hightower](https://newsletter.pragmaticengineer.com/p/kubernetes-and-retiring-at-the-top) — Including deciding when to stop working for others. (not read: from issue text)
- [Building Codex with Tibo Sottiaux](https://newsletter.pragmaticengineer.com/p/building-codex-with-tibo-sottiaux) — Building OpenAI's coding agent. (not read: from issue text)
- [The programming language after Kotlin](https://newsletter.pragmaticengineer.com/p/the-programming-language-after-kotlin) — With Kotlin's creator Andrey Breslav. (not read: from issue text)
- [The revised rules of engineering management with Will Larson](https://newsletter.pragmaticengineer.com/p/the-revised-rules-of-engineering) — How management rules change in the AI era. (not read: from issue text)
- [From IDEs to AI Agents with Steve Yegge](https://newsletter.pragmaticengineer.com/p/from-ides-to-ai-agents-with-steve) — The move from IDEs to agents. (not read: from issue text)
- [Stop being skeptical about AI for development with Charity Majors](https://newsletter.pragmaticengineer.com/p/stop-being-skeptical-about-ai-for) — The case for engaging with AI tooling. (not read: from issue text)
- [Scaling Uber with Thuan Pham](https://newsletter.pragmaticengineer.com/p/scaling-uber-with-thuan-pham-ubers) — Uber's first CTO on scaling. (not read: from issue text)
- [How AWS S3 is built](https://newsletter.pragmaticengineer.com/p/how-aws-s3-is-built) — With Mai-Lan Tomsen Bukovec, who has run S3 for over a decade. (not read: from issue text)
- [How Kent Beck shapes the software engineering industry](https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software) — Kent Beck's own story in detail. (not read: from issue text)
- [Context engineering with Dex Horthy](https://newsletter.pragmaticengineer.com/p/context-engineering-with-dex-horthy) — Managing what goes into an agent's context. (not read: from issue text)
- [Building resilient systems with Sam Newman](https://newsletter.pragmaticengineer.com/p/building-resilient-systems-with-sam) — Resilience fundamentals. (not read: from issue text)
- [Why Rust is different, with Alice Ryhl](https://newsletter.pragmaticengineer.com/p/why-rust-is-different-with-alice) — What sets Rust apart. (not read: from issue text)
- [Formal methods with Hillel Wayne](https://newsletter.pragmaticengineer.com/p/formal-methods-with-hillel-wayne) — Specifying and checking designs. (not read: from issue text)
- [Mitchell Hashimoto's new way of writing code](https://newsletter.pragmaticengineer.com/p/mitchell-hashimoto) — Episode with Mitchell Hashimoto. (not read: from issue text)
- [Building AI agents with Angie Jones](https://newsletter.pragmaticengineer.com/p/building-ai-agents-with-angie-jones) — Episode with Angie Jones. (not read: from issue text)
- [Why performant code matters, with Casey Muratori](https://newsletter.pragmaticengineer.com/p/why-performant-code-matters-but-gets) — Why performance still matters. (not read: from issue text)
- [Building WhatsApp with Jean Lee](https://newsletter.pragmaticengineer.com/p/building-whatsapp-with-jean-lee) — WhatsApp engineer #19. (not read: from issue text)
- [Tech interviews with NeetCode](https://newsletter.pragmaticengineer.com/p/tech-interviews-with-neetcode) — Interviewing in the AI era. (not read: from issue text)
- [From Chrome DevTools to AI Engineering, with Addy Osmani](https://newsletter.pragmaticengineer.com/p/from-chrome-devtools-to-ai-engineering) — Episode with Addy Osmani. (not read: from issue text)
- [Design Engineering with Maggie Appleton](https://newsletter.pragmaticengineer.com/p/design-engineering-with-maggie-appleton) — Episode with Maggie Appleton. (not read: from issue text)
- [Software engineering at Google & CS education with Titus Winters](https://newsletter.pragmaticengineer.com/p/software-engineering-at-google-and) — Episode with Titus Winters. (not read: from issue text)
- [Scaling Slack and GitHub with Maude Lemaire](https://newsletter.pragmaticengineer.com/p/scaling-slack-and-github-with-maude) — Episode with Maude Lemaire. (not read: from issue text)
- [Distributed databases with Peter Mattis](https://newsletter.pragmaticengineer.com/p/distributed-databases-with-peter) — CockroachDB co-founder. (not read: from issue text)
- [CI/CD with Robert Erez](https://newsletter.pragmaticengineer.com/p/cicd-with-robert-erez) — Octopus Deploy. (not read: from issue text)
- [Building a bare-metal cloud provider with 48 people: Railway](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider) — Episode with Railway's Jake Cooper. (not read: from issue text)
- Uday Kiran Medisetty (Uber) — Episode with an Uber engineer. (not read: from issue text; redirect-only link)
- Harjot Gill (CodeRabbit) — Episode on AI code review. (not read: from issue text; redirect-only link)
- The Ramp team — Episode with Ramp engineers. (not read: from issue text; redirect-only link)
- [The Pragmatic Engineer AMA](https://newsletter.pragmaticengineer.com/p/the-pragmatic-engineer-ama) — The first podcast AMA. (not read: from issue text)

### The tech industry in 2026

- The Pulse — The weekly news column used to track the year's trends. (not read: from issue text; redirect-only link)
- Long-running agents — January coverage of companies experimenting with long-running agents. (not read: from issue text; redirect-only link)
- [What can we learn from Bun's rapid Rust rewrite with AI?](https://newsletter.pragmaticengineer.com/p/the-pulse-what-can-we-learn-from-07f) — Bun's fast Zig-to-Rust rewrite as an example of AI-driven migrations. (not read: from issue text)
- [We need to talk about migrations with AI](https://newsletter.pragmaticengineer.com/p/the-pulse-we-need-to-talk-about-migrations-b3d) — AI-led migrations at Asana, Airbnb and Uber. (not read: from issue text)
- Non-engineers building internal tools — How Ramp and Stripe let non-engineers build internal tools. (not read: from issue text; redirect-only link)
- ['Tokenmaxxing' as a weird new trend](https://newsletter.pragmaticengineer.com/p/the-pulse-tokenmaxxing-as-a-weird-6b2) — The April trend that died quickly. (not read: from issue text)
- Token spend broke budgets — Coverage of AI bills frustrating CFOs. (not read: from issue text; redirect-only link)
- Companies slashing token spend — May coverage of efforts to cut token costs. (not read: from issue text; redirect-only link)
- Moving to open models — September coverage of companies switching to open models to cut AI spend. (not read: from issue text; redirect-only link)
- [Is the FDE role becoming less desirable?](https://newsletter.pragmaticengineer.com/p/is-the-fde-role-becoming-less-desirable) — Why the Forward Deployed Engineer role draws eye rolls from experienced engineers. (not read: from issue text)
- FDE listings up fourfold — Data on FDE job listings growth. (not read: from issue text; redirect-only link)
- The FDE role (2025) — The original 2025 explainer predicting demand. (not read: from issue text; redirect-only link)
- Decline of native mobile and frontend roles — Demand data for specialised iOS, Android and frontend jobs. (not read: from issue text; redirect-only link)
- Export control suspends Anthropic's Fable model — June US order and what it says about government control over frontier AI. (not read: from issue text; redirect-only link)
- [Anthropic & Microsoft teaming up to stop capable open models?](https://newsletter.pragmaticengineer.com/p/the-pulse-anthropic-and-microsoft-3ae) — Lobbying to ban open models. (not read: from issue text)
- TRACE and SAFE AI bills — US lawmakers' proposed AI bills. (not read: from issue text; redirect-only link)
- NVIDIA CEO resignation and reinstatement — The government's apparent role. (not read: from issue text; redirect-only link)
- Drone strike takes down AWS Middle East regions — March outage of Dubai and Bahrain regions. (not read: from issue text; redirect-only link)
- Brief global outages — Knock-on outages at Vercel and banking services. (not read: from issue text; redirect-only link)
- AWS permanent data loss in me-south-1 — September notice that data in the Bahrain region was gone. (not read: from issue text; redirect-only link)
- [A new trend of CPU shortages](https://newsletter.pragmaticengineer.com/p/the-pulse-a-new-trend-of-cpu-shortages) — CPU capacity shortages at cloud providers. (not read: from issue text)
- AI-generated security reports overwhelm maintainers — January coverage. (not read: from issue text; redirect-only link)
- [Time to rethink software security because of AI?](https://newsletter.pragmaticengineer.com/p/the-pulse-time-to-rethink-software) — October piece on how common breaches had become. (not read: from issue text)
- [What can we learn from the Railway hack?](https://newsletter.pragmaticengineer.com/p/the-pulse-what-can-we-learn-from-132) — Lessons from Railway's detailed security postmortem. (not read: from issue text)
- Two-week attack on Perplexity — Lessons from the attack. (not read: from issue text; redirect-only link)
- HashiCorp week-long outage — Outage caused by a security breach. (not read: from issue text; redirect-only link)

### Five years of The Pragmatic Engineer

- Sessions from the 2026 Pragmatic Summit — Recorded talks from the February San Francisco event. (not read: from issue text; redirect-only link)
- [AI's impact on software engineers in 2026 (survey)](https://newsletter.pragmaticengineer.com/p/ai-impact-on-software-engineers-part-2) — Survey results from 900+ readers on AI usage and impact. (not read: from issue text)
- [AI Tooling for Software Engineers in 2026](https://newsletter.pragmaticengineer.com/p/ai-tooling-2026) — Survey results on AI tool choices. (not read: from issue text)
- [Essay challenge: category winners (Part 1)](https://newsletter.pragmaticengineer.com/p/the-pragmatic-engineer-essay-challenge) — 82 essays from engineers in 27 countries; Part 1 winners. (not read: from issue text)
- [Essay challenge: category winners (Part 2)](https://newsletter.pragmaticengineer.com/p/essay-challenge-part-2) — Remaining category winners. (not read: from issue text)
- [AI SRE: what is it, how could it change on-call – and does it work?](https://newsletter.pragmaticengineer.com/p/ai-sre) — Deep dive by the new team members. (not read: from issue text)
- [Inside Ramp's AI Transformation](https://newsletter.pragmaticengineer.com/p/inside-ramps-ai-transformation) — How Ramp reorganised around AI. (not read: from issue text)
- [State of the software engineering job market in 2026](https://newsletter.pragmaticengineer.com/p/state-of-the-job-market-2026) — Job market data. (not read: from issue text)
- [How will AI change operating systems? Part 2: Windows](https://newsletter.pragmaticengineer.com/p/windows-and-ai) — Deep dive on Windows. (not read: from issue text)
- [What is "loop engineering?"](https://newsletter.pragmaticengineer.com/p/what-is-loop-engineering) — One of the year's research deep dives. (not read: from issue text)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent; its build story is a top podcast episode. · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent, covered in two deep dives. · area: ai-llm
- [OpenCode](https://opencode.ai/) — Open-source coding agent harness. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Personal agent (formerly Clawd) wired to messaging, email and the computer; set off the "Claw-mania" of January. · area: ai-llm
- [Bun](https://bun.sh/) — JavaScript runtime whose rewrite from Zig to Rust with AI is the migration example. · area: runtime

## Worth learning next

- What a "software factory" looks like for a Node.js backend team: agent-driven code generation plus automated validation, tests and deploy gates replacing line-by-line review.
- Multi-region and backup strategy on AWS after a region suffered permanent data loss: what RPO/RTO you actually get.
- Inference engineering basics (batching, KV cache, cost per token) and when open models beat API spend.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pragmatic-engineer-in-2026
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a30427e780d05)
