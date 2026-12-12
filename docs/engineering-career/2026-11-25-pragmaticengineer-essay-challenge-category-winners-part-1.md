---
title: "The Pragmatic Engineer Essay Challenge: Category Winners (Part 1)"
source: "The Pragmatic Engineer"
date: 2026-11-25
topic: engineering-career
tags: [ai-coding, code-review, engineering-management, coding-agents]
link: "https://newsletter.pragmaticengineer.com/p/the-pragmatic-engineer-essay-challenge"
gmail_thread: "1a20f026b75dfb55"
---

## Summary

Excerpts from winning and runner-up essays in an essay competition on how building software changed once AI models could write most of the code. Part one covers three categories: what happened inside startups and mid-sized companies, what solo builders and tiny teams can now ship, and reflections on what engineering skill still means. The essays are practitioner accounts with before/after data on PR rates, review practices and team structure.

## Key takeaways

- An EM's account: once code review became optional, reviewers dropped from two to zero within months and the codebase filled with bugs and duplication; review also carries peer pressure that forces authors to understand their own code.
- Several leaders argue EMs must get hands-on again to judge AI-era workflows and quality, while protecting no-meeting days; one went from about 1 PR a week to 20+ running 6-8 parallel agent sessions.
- Engineers are shifting from "rowing" (one task, crafting code) to "steering" (many workstreams, constant judgement), which is mentally taxing; CI, review and verification become the bottlenecks rather than writing code.
- "Software machinist" framing: build tooling (deep review agents, CI changes) and inspect samples rather than hand-reviewing every line, except for safety-critical or performance-critical systems.
- Small teams describe a split between a few people maintaining the "agentic factory" (CI, data-fetching patterns, design system, dev environments, scheduled agents) and everyone else turning loose specs into features in planning mode.
- A solo builder's extreme workflow (no specs, no reviews, product-level understanding only) shows what is possible without coordination overhead, and why it does not transfer directly to multi-person orgs.

## Links

### Category 1: what happens when AI writes all the code

- [An engineering manager's crazy year](https://www.manager.dev/newsletter/an-engineering-manager-s-crazy-year) — Winning essay by Anton Zaides, an engineering manager at HoneyBook, on rebuilding his team's workflow three times in a year: classic engineering, then vibe coding, then an in-house AI assistant. Dropping code reviews hurt quality and the team moved off its internal AI tooling to a single-repo setup, which he uses to argue that managers must stay hands-on with code.
- [Machinists, not tailors](https://pauldambra.dev/2026/10/machinists-not-tailors.html) — Paul D'Ambra argues engineers are becoming "software machinists" who build tooling and verify agent output at scale, acting as tech leads of agent teams, and predicts code review and CI will be the next bottleneck.
- [Enjoying software engineering in the age of AI](https://kirahowe.com/2026/oct/20/enjoying-software-engineering-in-the-age-of-ai) — Kira Howe describes going from resenting AI tools to enjoying them, arguing AI amplifies a team's existing habits and that the fixes were classic practices: smaller changes, clear ownership, faster CI and sending unclear AI output back to its author.
- [Development evolutions at Devolutions](https://devolutions.net/blog/development-evolutions-at-devolutions/) — Devolutions' CTO Marc-André Moreau describes the company's AI-driven shift, centred on migrating Remote Desktop Manager's Windows UI to Avalonia in about a year instead of the three estimated, plus AI code review, agent-skill hackathons and the cost and headcount side.
- [The heart is not flat](https://treatwell.engineering/the-heart-is-not-flat-39ac9a8ce036) — Carlo Beschi lists 16 ways AI changed how Treatwell's roughly 100 engineers build software, from faster migrations and prototyping and blurred roles to new review and delivery bottlenecks, burnout worries and letting practices emerge before standardising tools.
- [From rowing to steering: one year of AI-assisted engineering](https://www.xeo360.com/blog/from-rowing-to-steering-one-year-of-ai-assisted-engineering) — XEO 360's CTO Bruno Felix looks back on a year in which AI made code cheap but review, CI and planning harder, causing duplication, bloated dependencies and more hotfixes, and on the fixes that helped: architecture checks, stricter linting, curated tests and evals.
- [Rebuilding our deterministic tax engine for an AI-native world](https://www.getsphere.com/blog/tax-engine) — David Nisenbaum explains how Sphere replaced its tax engine's old data model with a modular pipeline in four weeks using agents, engineers and tax experts, checking changes with a shadow replayer that diffs production-like requests.
- [A year of contrasts: how software engineering is changing at Pulumi](https://leviblackstone.com/writing/a-year-of-contrasts/) — Levi Blackstone describes six months of not writing code by hand at Pulumi, contrasting a fast AI-built policy feature with a prototype that was slow to harden, and how bottlenecks moved to testing, builds and review.
- [Gradually, then suddenly: from "learn to code" to "coding is solved" and back again](https://www.linkedin.com/pulse/gradually-suddenly-from-learn-code-coding-solved-back-marcell-dietl-hx3ce) — Shout-out essay by Marcell Dietl on why non-functional requirements still need engineers (summary from the article)
- [What a small team with old code can do with AI (and what it can't, yet)](https://medium.com/@theengineeringcriterion/what-a-small-team-with-old-code-can-do-with-ai-and-what-it-cant-yet-23a273537fb7) — Shout-out essay by Ygor Cardoso on applying AI to a legacy codebase with a small team (summary from the article)
- [AI transformed the work at Homie](https://abdulosman.com/writing/how-we-use-ai-at-work/) — Shout-out essay by Abdul Osman on rewriting Homie's backend with AI (summary from the article)
- [The return of a software engineer](https://theknowledgeworker.substack.com/p/the-return-of-a-software-engineer) — Victor Zhang's essay on moving from finance back into software, describing how Claude Code changed his work, how a Swiss PDF software company struggled to adopt AI because of its culture and staff fears, and the products he has since built.
- [10x what?](https://kmaliszewski9.github.io/ai/2026/10/21/10x-what.html) — A Coralogix backend engineer asks whether agents really deliver 10x, drawing on his own agent-driven workflow and a 40-person internal survey, and concludes the gains come from long-postponed projects while the costs are context-switching and comprehension debt.

### Category 2: solo builders and tiny teams

- [I'm a 100x engineer now!](https://veszelovszki.com/a/tpe/) — Winning essay by David Veszelovszki, who says AI made him roughly 100x faster building the Cmdr macOS file manager, so he spends his time on product and quality while agents write code behind automated checks instead of his reviews. He argues humans should own all user-facing content and is candid about the risks of broad agent access and lost sleep.
- [Sourcegraph public snapshot](https://github.com/sourcegraph/sourcegraph-public-snapshot) — The archived public Sourcegraph repository David used as a lines-of-code baseline (summary from the article)
- [Cmdr language and commit graph](https://gitstrata.com/github.com/vdavid/cmdr) — A git strata view of the Cmdr repository, a browser-based tool that charts how a public Git repo's code has grown over its history, broken down by programming language.
- [Cmdr changelog](https://getcmdr.com/changelog/) — The release-by-release changelog of Cmdr, a file manager in open beta, listing features such as folder sync, content comparison, custom themes, archive support and faster SMB copies, plus progress on Windows and Linux ports.
- [The AI vampire](https://steve-yegge.medium.com/the-ai-vampire-eda6e4f07163) — Steve Yegge argues that AI coding tools make engineers far more productive but companies capture the gains and burn people out, and suggests protecting yourself by capping intense AI-assisted work at three to four hours a day.
- [Cmdr issues closed on 1 October](https://github.com/vdavid/cmdr/issues?q=is:issue+state:closed+closed:2026-10-01) — The 42 GitHub issues David closed in a single day (summary from the article)
- [State of engineering 2026](https://mayhul.com/posts/state-of-engineering-2026/) — Mayhul Arora describes how Heartbeat's small team lets AI agents write nearly all code, invests heavily in linting, tooling and CI to keep that output reliable, and finds planning and architectural judgment are now the hard part.
- [How software engineering is changing](https://joshuawarren.com/blog/how-software-engineering-is-changing/) — Runner-up essay by Joshua Warren on running an AI-native "software factory" at Blend Supply (summary from the article)
- [Sure-why-not-driven development](https://drippa.ai/writing/sure-why-not-driven-development) — Shout-out essay by Marius Maaland on a three-person startup where all code is AI-generated (summary from the article)
- [Building Bencher in 2026: open source, bootstrapped and agent-pilled](https://bencher.dev/learn/engineering/building-bencher-ai-agents-2026/) — Shout-out essay by Everett Pompeii on building the Bencher benchmarking platform with agents (summary from the article)
- [I don't miss coding. I missed building](https://parentnode.substack.com/p/i-dont-miss-coding-i-missed-building) — Shout-out essay by Leslie Nguyen on building a personal finance app (summary from the article)
- [I am the bottleneck. We are](https://bluemind-software.ro/en/i-am-the-bottleneck-we-are/) — Shout-out essay by Bogdan Deaky arguing requirements, not code, are now the bottleneck (summary from the article)
- [Two years of change: how AI reshaped software engineering at a small company](https://cucumbersome.net/two-years-of-change-how-ai-reshaped-software-engineering-at-a-small-company) — Shout-out essay by Michal Gutowski on solo development at a bootstrapped company (summary from the article)
- [Great product engineering in the AI era](https://aniravi.com/posts/great-product-engineering-in-the-ai-era/) — Shout-out essay by Anirudh Ravichandra on choosing the right tools as a product engineer (summary from the article)
- [Building an in-browser MMO trading card game alone](https://battlerlegacytcg.com/blog/building_a_browser_mmo_tcg_alone) — Shout-out essay by Elijah Lee on building an Elixir-based multiplayer game solo (summary from the article)
- [Engineering with concept art](https://www.wrot.pub/1361f396f268469984f71bbe521215e7) — Shout-out essay by Caer Mistral Sanders on building custom tooling as a solo founder (summary from the article)
- [How I vibe coded a communication app for my nonverbal child](https://extelligence.substack.com/p/how-software-is-changing) — Shout-out essay by Andrew Peterson on building an app for his son (summary from the article)

### Category 3: reflections on AI

- [The new core skills](https://blog.jacobstechtavern.com/p/the-new-core-skills) — Winning essay by Jacob Bartlett, an iOS engineer at Granola, on a year of running parallel coding agents with verification steps. He argues code is cheap and cognition is the bottleneck, so the key skills are system design, judging what to delegate and managing "knowledge debt".
- [How software engineering is changing](https://www.dfilipes.dev/posts/how-software-engineering-is-changing/) — Runner-up essay by Daniel Silva on AI as a tool that still needs human taste and practice (summary from the article)
- [A fountain of slop](https://bencohen.substack.com/p/a-fountain-of-slop) — Runner-up essay by Ben Cohen on software engineering as identity and what has not changed (summary from the article)
- [How software engineering is changing at F-Secure](https://oliinyk.dev/blog/how-software-engineering-is-changing-at-f-secure/) — Runner-up essay by Max Oliinyk on starting a career as a new grad with AI tools (summary from the article)
- [Fawziyah A: essay on AI and early-career engineers](https://fawziyahcodes.com/essays/ai-dead/) — Runner-up essay by Fawziyah A on reasons for hope and learning faster with AI early in a career (summary from the article)
- [How software engineering at Hinge has changed](https://www.bitlog.com/2026/10/23/how-software-engineering-at-hinge-has-changed/) — Shout-out essay by Jacob Voytko on engineering changes at Hinge (summary from the article)
- [What AI mustn't take from us](https://jachymdvorak.substack.com/p/what-ai-mustnt-take-from-us) — Shout-out essay by Jachym Dvorak on engineering practices worth protecting (summary from the article)
- [Software engineering in the LLM funhouse](https://engineeringmaturity.substack.com/p/software-engineering-in-the-llm-funhouse) — Shout-out essay by Robert Lopez on going back to first principles (summary from the article)
- [How checking the math I didn't write is going](https://blog.siawayforward.com/posts/ai-changing-engineering-landscape/) — Shout-out essay by Sia Seko on how data engineering work is changing (summary from the article)
- [Back to coding after AI](https://vlzda.wtf/2026/10/22/back-to-coding-after-ai/) — Shout-out essay by Vitor Louzada on returning to coding (summary from the article)
- [In a world of clankers, be a connoisseur](https://www.linkedin.com/pulse/world-clankers-connoisseur-duncan-macquarrie-ezk6e) — Shout-out essay by Duncan MacQuarrie on the hidden costs of AI adoption (summary from the article)
- [The times they are a-changin': software engineering in the age of agents](https://docs.google.com/document/d/1yF7eeLRlySOxQg3YNuJTjiKZ0jzujk1OaRwESb9LZwI/edit) — Shout-out essay by Emma Gaubert on broadening engineering skills (summary from the article)
- [On the impact of artificial intelligence on my job and engineering identity](https://tinybigtheory.substack.com/p/on-the-impact-of-artificial-intelligence) — Shout-out essay by Jakub Niemiec on AI's downsides for engineers (summary from the article)
- [5 new types of failures in AI-native development](https://carlyrector.substack.com/p/5-new-types-of-failures-in-ai-native) — Shout-out essay by Carly Rector on failure modes from leading AI-native projects (summary from the article)
- [Building a ladder of love (and trust)](https://x.com/maanas/status/2114720498105954689) — Shout-out post by Maanas Sathaye on gradually trusting agents with larger work (summary from the article)
- [Outsource the work, not the thinking](https://docs.google.com/document/d/1njy8qEX57V3ExOzG4lLO1aIbvQx6m9pnX4I6c6ll13Y/edit) — Shout-out essay by Sara Spagnoletto on opening many more PRs with Antigravity while keeping the thinking human (summary from the article)
- [The work is changing](https://christinacodes.dev/writing/the-work-is-changing/) — Shout-out essay by Christina Martinez on non-engineers shipping code (summary from the article)
- [Claude, the new kid in town](https://davekiss.com/blog/claude-the-new-kid-in-town/) — Shout-out essay by Dave Kiss on how Claude changed engineering at Mux (summary from the article)

## Packages and tools

- [Eve](https://vercel.com/eve) — Vercel tool that Anton Zaides' team switched to · area: ai-llm
- [Weave](https://weaveos.com/) — Engineering analytics tool used for the output charts in Anton Zaides' essay · area: observability
- [Cmdr](https://getcmdr.com/) — David Veszelovszki's macOS file manager, built mostly by agents · area: utilities
- [Prvw](https://getprvw.com) — Another of David Veszelovszki's agent-built projects · area: utilities
- [mtp-rs](https://github.com/vdavid/mtp-rs) — Rust library for the Media Transfer Protocol by David Veszelovszki · area: utilities
- [smb2](https://github.com/vdavid/smb2) — SMB2 client library project by David Veszelovszki · area: http-networking
- [gitstrata](https://gitstrata.com/github.com/vdavid/gitstrata) — Tool that charts a repository's commit and language history · area: devops-infra
- [Oh My Pi](https://github.com/can1357/oh-my-pi) — Agent harness that Joshua Warren built his software factory on · area: ai-llm
- [Bencher](https://bencher.dev/) — Open-source continuous benchmarking platform · area: testing
- [Codas](https://www.codas.dev/) — Markdown-like data format Caer Mistral Sanders built · area: utilities
- [Wrot](https://www.wrot.pub/) — Writing and publishing tool built by Caer Mistral Sanders · area: utilities
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent, the most common tool across the essays · area: ai-llm
- [GitHub Copilot](https://github.com/features/copilot) — AI coding assistant named in several essays · area: ai-llm
- [Google Antigravity](https://antigravity.google/) — Google's agentic coding IDE, used in Sara Spagnoletto's essay · area: ai-llm
- [Lovable](https://lovable.dev/) — AI app builder named in the solo-builder essays · area: ai-llm
- [Google AI Studio](https://aistudio.google.com/) — Google's browser tool for prototyping with Gemini models · area: ai-llm
- [Figma](https://www.figma.com/) — Design tool named in the essays · area: frontend-ui
- [Elixir](https://elixir-lang.org/) — Functional language Elijah Lee built his MMO card game in · area: runtime
- [Flutter](https://flutter.dev/) — Cross-platform UI toolkit named in the essays · area: frontend-ui

## Worth learning next

- Designing a review and verification process for agent-written code on a backend team (who reviews, what is automated).
- Running parallel coding-agent sessions safely: separate checkouts, verification steps, CI gates.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pragmatic-engineer-essay-challenge
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a20f026b75dfb55)
