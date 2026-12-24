---
title: "When AI writes almost all code, what happens to software engineering?"
source: "The Pragmatic Engineer"
date: 2026-01-06
topic: engineering-career
tags: [ai-coding, future-of-software-engineering, career-growth, product-thinking, testing, technical-debt]
link: "https://newsletter.pragmaticengineer.com/p/when-ai-writes-almost-all-code-what"
gmail_thread: "19b946c8fbaba660"
---

## Summary

Gergely Orosz opens 2026 by arguing that the late-2025 model releases (Gemini 3, Opus 4.5, GPT-5.2) tipped coding agents into writing most of the code for many engineers, citing "a-ha" posts from Jaana Dogan, Thorsten Ball, Malte Ubl, DHH, Adam Wathan, Andrej Karpathy and Boris Cherny, plus his own experience shipping production changes from his phone. Assuming AI writes 90%+ of code for many teams this year, he sorts the consequences into the bad (expertise in one language, prototyping and ticket implementation lose value), the good (tech-lead skills, testing, architecture, reliability and product sense gain value) and the ugly (more and sloppier code, weaker teams hurt sooner, juniors expected to act senior, blurrier work-life boundaries). He ends with product management and engineering overlapping more rather than one replacing the other.

## Key takeaways

- Writing code was only about 16% of a developer's week (Atlassian's 2025 DevEx survey), so even AI writing all of it frees a fraction of the job; the rest (specs, review, design, coordination) gains weight.
- The person who writes the "perfect ticket" needs both functional requirements and nonfunctional ones (performance, reliability, accessibility); nonfunctional specs are where engineering knowledge becomes the bottleneck, so tech-lead skills become an entry-level expectation.
- Agents need fast verification loops: compile, static analysis and automated tests in CI. Prompt for the tests you want and check they exist; test-suite speed and pruning become everyone's job.
- Early data says speed is up but quality is down: Cortex's 2026 benchmark reports roughly 20% more PRs per author, 23.5% more incidents per PR and about 30% higher change failure rates.
- Declining value: being a polyglot or a single-stack specialist, prototyping, implementing well-defined tickets, and manual refactoring. Rising value: architecture decisions (boundaries, testability), tech-debt tracking, and building for reliability, performance, scale and security.
- Weak practices (no tests, poor observability, no coding guidelines) hurt sooner because regressions reach production faster; accountability for prompted code still sits with engineers.
- Expect "product engineers" (WorkOS runs about one PM per 80 engineers) and PMs who build prototypes themselves; the two roles overlap more.

## Links

### A-ha moments

- [Jaana Dogan on Claude Code](https://x.com/rakyll/status/2007239758158975130) — A Google principal engineer says Claude Code produced in an hour what her team had built over a year for distributed agent orchestration. (not read: failed)
- [Joy & Curiosity #68](https://registerspill.thorstenball.com/p/joy-and-curiosity-68) — Thorsten Ball reflects that typing code by hand now frustrates him and that what he loves about programming is learning, making computers do new things and sharing them, not the typing.
- [Malte Ubl's holiday projects post](https://www.linkedin.com/posts/malteubl_its-been-a-crazy-holiday-period-i-built-activity-7413979798030585856-Qpcs) — Vercel's CTO built two open-source projects (including a bash environment in TypeScript for agents) over the holidays and says the cost of software production is trending to zero. (not read: failed)
- [20 years of software engineering (Malte Ubl)](https://newsletter.pragmaticengineer.com/p/20-years-of-software-engineering) — Earlier interview: Ubl's 11 years at Google (Wiz, AMP, Core Web Vitals), treating management as a lateral move, and the value of broad experience; the rest is paywalled.
- [DHH on his AI stance flipping](https://x.com/dhh/status/2007503687745490976) — The Rails creator says better models turned him from refusing AI-written code to optimism. (not read: failed)
- [Adam Wathan on typing syntax by hand](https://x.com/adamwathan/status/2007490890059919371) — The Tailwind creator finds hand-typing precise syntax tedious now and his bottleneck is having enough ideas. (not read: failed)
- [Andrej Karpathy on the Dwarkesh podcast](https://www.dwarkesh.com/p/andrej-karpathy) — In October 2025 Karpathy found agents useful for boilerplate but poor on novel code like nanochat, preferred autocomplete, and said the industry overstated their ability.
- [Karpathy: "I've never felt this much behind as a programmer"](https://x.com/karpathy/status/2004607146781278521) — Two months later he describes a new programmable layer (agents, subagents, context, tools, MCP, skills, hooks) that engineers must master. (not read: failed)
- [Boris Cherny on 200 AI-written PRs](https://x.com/bcherny/status/2004626064187031831) — Claude Code's creator says he opened no IDE for a month and Opus 4.5 wrote every line of about 200 PRs. (not read: failed)
- [How Claude Code is built](https://newsletter.pragmaticengineer.com/p/how-claude-code-is-built) — Earlier deep dive: TypeScript, React with Ink for the terminal UI, Yoga layout and Bun packaging; 60-100 internal builds a day, about 90% of the code written by Claude Code, and PR throughput up 67%.

### Why now

- [Shipping at Inference-Speed](https://steipete.me/posts/2025/shipping-at-inference-speed) — Peter Steinberger mainly uses gpt-5.2-codex at high reasoning for big refactors and Opus for smaller edits, rarely reads generated code, picks TypeScript for web, Go for CLIs and Swift for macOS, and builds CLI-first so agents can verify output.
- [Simon Willison on GPT-5.2 and Opus 4.5](https://x.com/simonw/status/2007904766756880848) — Says the two November/December models crossed a capability line that opened harder coding problems. (not read: failed)
- [AI tools for software engineers, but without the hype](https://newsletter.pragmaticengineer.com/p/ai-tools-for-software-engineers-simon-willison) — The first Pragmatic Engineer podcast episode, with Simon Willison on practical LLM use. (not read: failed)
- [Anthropic CEO: AI will write 90% of code in 3 to 6 months](https://www.businessinsider.com/anthropic-ceo-ai-90-percent-code-3-to-6-months-2025-3) — Dario Amodei's March 2025 prediction, which Orosz says came true for Claude Code's own codebase by December. (not read: failed)
- [antirez on LLMs writing C](https://x.com/antirez/status/2007948928252105182) — Redis's creator observes LLMs are good at C too. (not read: failed)
- [Replit ad with Shaquille O'Neal](https://www.youtube.com/shorts/fbDJ6JXtoFQ) — Example of vibe-coding platforms marketing to non-developers. (not read: failed)

### The good, the ugly, PM vs engineering

- [State of Developer Experience 2025 (Atlassian)](https://www.atlassian.com/teams/software-development/state-of-developer-experience-2025) — Survey of 3,500 developers and managers: AI frees more time, but organisational inefficiencies have grown; the article quotes 16% of the week spent coding.
- [Linear deep dive](https://newsletter.pragmaticengineer.com/p/linear) — Linear's engineers choose their own tasks inside a few company-wide projects, work fully remote and are hired via a paid trial week.
- [Linear: the first hires](https://newsletter.pragmaticengineer.com/i/86186964/the-first-hires) — Section on Linear running without product managers in its early years. (not read: failed)
- [A guide to paying down tech debt](https://newsletter.pragmaticengineer.com/p/paying-down-tech-debt) — Pay down debt in proportion to the value it delivers now, make its cost visible with metrics, pair cleanup with user-facing work and avoid big rewrites without leadership backing.
- [Gergely's "vibe coding" meme](https://www.linkedin.com/posts/gergelyorosz_people-outside-tech-are-starting-to-realize-activity-7344168546744098816-AWez) — Writing code quickly is not the bottleneck to quality software. (not read: failed)
- [Michael Novati's GitHub activity before and after AI](https://www.linkedin.com/posts/michaelnovati_real-data-not-fake-news-before-ai-and-after-activity-7413741644547551232-U0VY) — Twice as many pull requests in 2025 with heavy AI use. (not read: failed)
- [The Coding Machine at Meta (podcast)](https://newsletter.pragmaticengineer.com/p/the-coding-machine-at-meta) — Episode with Michael Novati, the engineer behind Meta's "Coding Machine" archetype. (not read: failed)
- [Michael Novati's 2025 year in review](https://www.linkedin.com/posts/michaelnovati_2025-year-in-review-formation-platform-engineering-activity-7412705416805019650-B_xp) — 1,500+ features and 800+ bug fixes, 400-600 commits a month. (not read: failed)
- [AI is making engineering faster but not better (Cortex 2026 benchmark)](https://www.cortex.io/post/ai-is-making-engineering-faster-but-not-better-state-of-ai-benchmark-2026) — PRs per author up about 20% and deploys up, but incidents per PR up 23.5% and change failure rate up about 30%.
- [Donovan Dicks on mobile coding and work-life balance](https://www.linkedin.com/feed/update/urn:li:activity:7413221937377787904) — Worries that coding from phones erodes the last boundary between personal time and on-call work. (not read: failed)
- [Harvard AC215 course schedule](https://harvard-iacs.github.io/2025-AC215/schedule/) — Example of a university course teaching LLM application development. (not read: failed)
- [AI fakers in recruitment](https://newsletter.pragmaticengineer.com/p/ai-fakers) — Earlier piece on AI-generated applications and fake candidates clogging hiring. (not read: failed)
- [Karri Saarinen on PM and engineering](https://x.com/karrisaarinen/status/2007534281011155419) — Linear's CEO on how the two roles relate as AI writes code. (not read: failed)

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's agentic coding CLI, also usable from the web and mobile app connected to GitHub. · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent, powered by GPT-5.2 in this period. · area: ai-llm
- [GitHub Actions](https://github.com/features/actions) — CI that ran the tests on PRs the agent opened. · area: devops-infra
- [Lovable](https://lovable.dev) — Prompt-to-app builder aimed at non-developers. · area: ai-llm
- [Replit](https://replit.com) — Browser IDE and app builder with an AI agent. · area: ai-llm
- [Cursor](https://cursor.com) — AI code editor; its team auto-passes Linear tickets to the agent for one-shot implementations. · area: ai-llm

## Worth learning next

- Write tickets for agents that spell out nonfunctional requirements (latency budget, idempotency, retries, observability) for a Node.js service, and compare the output with and without them.
- Tighten the verification loop on your own repo: typecheck, lint and fast unit tests runnable in under a minute so an agent can self-check.
- Track change failure rate and incidents per PR on your team as AI usage grows.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/when-ai-writes-almost-all-code-what
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b946c8fbaba660)
