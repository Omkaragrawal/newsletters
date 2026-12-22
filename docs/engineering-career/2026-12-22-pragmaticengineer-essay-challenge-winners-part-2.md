---
title: "The Pragmatic Engineer essay challenge: category winners and essays worth reading (Part 2)"
source: "The Pragmatic Engineer"
date: 2026-12-22
topic: engineering-career
tags: [software-factory, coding-agents, guardrails, ai-adoption, engineering-culture, code-review]
link: "https://newsletter.pragmaticengineer.com/p/essay-challenge-part-2"
gmail_thread: "1a29e696582c5c02"
---

## Summary

The second roundup of reader essays on how engineering changed with AI covers three categories: building software factories, organizational change from the inside, and reflections from veteran engineers, with excerpts from each winner and links to about 40 more essays. Cate Huston (Twill) argues output is no longer the problem and treats about a third of output as guardrails; Brittany Ellich (Bluesky, ex-GitHub) argues for broadening skills and smaller teams but calls being "AI-pilled" exhausting; Adam Tornhill (CodeScene) explains why he dropped TDD for agent-written high-level tests and deterministic code-health checks. The closing themes: 2026 was the year of learning to use agents, roles are blurring, documentation is up, and top-down AI mandates were rare.

## Key takeaways

- After fixing a bug, ask how to make the whole class of bug impossible: humans rarely repeat a mistake, agents repeat it endlessly, so one minor bug now spawns several graduated guardrails, around a third of all output.
- Review the tests, not the code: have the agent write high-level acceptance tests first and spend most human review time on those, then enforce maintainability with deterministic linters and code-health checks rather than trusting the model.
- For bug fixes, require a failing reproduction test first; agents have been seen deleting failing tests or changing assertions to match the bug.
- Meta's internal data (via Reuters): code changes up 220%, user-facing changes up only 36%, major incidents up 40% and firefighting time up 70%, so raw output doesn't equal value.
- Agentic coding brings decision fatigue; one rule that works is one unattended long-running maintenance agent plus only one focus task at a time.
- Faster code writing moves the bottleneck to review and QA: Framer froze hiring yet saw PR turnaround rise, and Broadwise had to automate QA and hire more QA engineers.
- Split AI-era running costs into base (platform) and velocity (output-driven) costs, and check monthly that velocity costs buy real delivery.

## Links

### Winners

- [Escaping the no-code platform by building a software factory](https://cate.blog/2026/10/27/escaping-the-no-code-platform-by-building-a-software-factory/) — Cate Huston on building a small team's software factory, guardrails as about a third of output, CI spend exceeding AI spend, and retrofitting factories for existing teams. (not read: from issue text)
- [Working with clay: from GitHub to Bluesky in the year AI took over my workflow](https://brittany-ellich.offprint.app/a/3mypjxxufes23-working-with-clay) — Brittany Ellich on learning trust and safety work with AI, why large teams make less sense, and the exhaustion of constant re-tooling. (not read: from issue text)
- [Tales of an old programmer in a changing software field](https://adamtornhill.substack.com/p/tales-of-an-old-programmer-in-a-changing) — Adam Tornhill on leaving TDD, high-level tests as the human/agent boundary, uncertainty deciding agent autonomy, decision fatigue, and merge conflicts as an architecture smell. (not read: from issue text)

### Building the software factory

- [Speed without the Scale](https://www.aarden.com/blog/speed-without-the-scale) — How a 12-person team with four engineers ships 300+ PRs a month: monorepo, infrastructure choices and agentic code review. (not read: from issue text)
- [When code is cheap, judgement becomes the job](https://swizec.com/blog/when-code-is-cheap-judgement-becomes-the-job) — Swizec Teller on AI writing 97% of his code, review as the main job and tooling for auto-review and auto-merge. (not read: from issue text)
- [Brownfield engineering with AI agents at Dolby OptiView](https://l1minal.substack.com/p/brownfield-engineering-with-ai-agents) — A mature team on a video player SDK using two agents to write competing plans, with engineers approving every change. (not read: from issue text)
- [Learnings from building productivity tools at Aviator](https://www.aviator.co/blog/dev-productivity-tools-ai/) — A five-person company's factory, including a failed spec-driven multiplayer product. (not read: from issue text)
- [How software engineering is changing at Headstart](https://substack.com/home/post/p-222190218) — An AI-native services firm with 90%+ AI-written code that still finds human review better than AI review. (not read: from issue text)
- [We don't need more dashboards](https://adilet.fyi/blog/software-changes) — A 17-person startup's factory "Ada" and why they built their own support ticket system. (not read: from issue text)
- [CI as the bottleneck at 2,000 PRs per week](https://effortless.sh/solving-the-halting-problem/) — When agent output makes CI the constraint. (not read: from issue text)
- [The reality of factories at very small startups](https://www.connsulting.io/blog/the-evolution-of-software-engineering) — Observations from 3 to 7 engineer startups, including fewer human code reviews. (not read: from issue text)
- [Designers pushing pull requests at DocuSign](https://medium.com/@abhishekchaturvedi_74630/do-i-still-need-to-understand-the-code-de0d2f0ef146) — An internal cloud coding agent that let designers send 80 PRs on a fix-it day. (not read: from issue text)
- [Non-engineers authoring Claude Code Skills](https://miro.com/blog/build-the-builder/) — Miro building tools so non-engineers can create Skills. (not read: from issue text)
- [AI adoption at Gradient Labs](https://gradient-labs.ai/blog/trust-the-team-not-the-process-how-ai-adoption-evolved) — AI use spreading without a mandate at a startup serving regulated industries. (not read: from issue text)
- [AI tools on a budget](https://medium.com/@manolov.vasil/how-software-engineering-is-changing-4e545fc95083) — Building AI tooling for about $30 a month. (not read: from issue text)
- [Five ways to review less and verify more](https://makimo.com/blog/how-i-learned-to-review-less-and-verify-more/) — Shifting from line-by-line review to verification. (not read: from issue text)
- [Determinism is the missing piece of AI-native software development](https://www.linkedin.com/pulse/determinism-missing-piece-ai-native-software-sinisha-djukic-ibfpf/) — A Bosch Digital GM on why deterministic checks matter around non-deterministic agents. (not read: from issue text)
- [How software engineering changed inside of Ren Systems](https://jangiacomelli.com/blog/how-is-software-engineering-changing/) — Codebase standardization, custom linting and AI code review. (not read: from issue text)

### Organizational change from the inside

- [How software engineering is changing at Framer](https://kurtextrem.de/posts/engineering-at-framer) — A hiring freeze after AI raised PR volume, followed by more complex PRs and slower turnaround because review didn't speed up. (not read: from issue text)
- [How software engineering is changing at Mercedes-Benz](https://paulo-aragao.com/post/ai-software-engineering-mercedes-benz/) — Responsible AI practices, plus FOMO, isolation and documentation overload. (not read: from issue text)
- [The game hasn't changed, even if the way we play has](https://arthurshi.bearblog.dev/the-game-hasnt-changed-even-if-the-way-we-play-has/) — The case for adding friction after a run of incidents in an AI-native startup. (not read: from issue text)
- [A good day's work looks different now](https://junaid.foo/posts/good-days-work) — A dbt Labs engineer on a founder mandate of no hand-written code in new systems, and the rough transition. (not read: from issue text)
- [How software engineering is changing at machtfit](https://medium.com/@diptigautam/how-software-engineering-is-changing-at-machtfit-e1f804ecbcc5) — The last skeptic on a seven-person team takes stock of what got better and worse. (not read: from issue text)
- [From leading a 100-person team to running a 4-person AI-native company](https://andyhartnett.com/blog/how-software-engineering-is-changing) — A former VP of Engineering moving to an AI-native startup. (not read: from issue text)
- [AI transformed not just coding, but also culture at Delivery Hero](https://www.linkedin.com/pulse/ai-transformed-just-coding-also-culture-sojjwal-kelkar-ijgef) — How engineering practices changed at the food delivery company. (not read: from issue text)
- [A 33-fold increase in developer speed at a Japanese company](https://qylog.vercel.app/writing/pe-essay-2026) — A C# payments module migrated to Java in a month instead of an estimated three years. (not read: from issue text)
- [Bringing 650 engineers into the "agentic era"](https://engleadership.substack.com/p/our-ai-transformation-journey-so) — VistaPrint's eight-week bootcamp and 200+ shared skills. (not read: from issue text)
- [A product company reorganizes itself around AI](https://barmac.dev/blog/how-software-engineering-is-changing/) — A Camunda engineer on reorganizing around AI. (not read: from issue text)
- [A company where designers also ship production code](https://www.ersin.nz/articles/travel-advisory-2026) — Designers shipping code at a roadworks coordination platform. (not read: from issue text)
- [AI is still no silver bullet at AI-native companies](https://victorgram.com/blog/still-no-silver-bullet) — Limits of AI at a travel booking startup. (not read: from issue text)
- [How fintech Clair is collaborating in the agentic world](https://getclair.com/about/news/clair-collaborating-agentic-world) — Collaboration practices at an HR tech company. (not read: from issue text)
- [Non-engineers building and running production tools](https://hellorumi.ai/blog/engineering-transformation-at-taleemabad) — Engineering transformation at an education nonprofit. (not read: from issue text)
- [The product-minded engineer](https://blog.pragmaticengineer.com/the-product-minded-engineer/) — Earlier Pragmatic Engineer post referenced by the Bluesky essay. (not read: from issue text)

### Reflections from veteran engineers

- [How software engineering is changing at Broadwise](https://docs.google.com/document/d/1VOyqjmzdD5Zub0IWyjhBCSB1z6h50mQWiposC0Vk7EM/edit) — Agents made engineers ship faster than QA could verify, so the company is automating QA and hiring more QA engineers. (not read: from issue text)
- [Two years of AI changed 20 years of habit](https://reflectoring.io/two-years-of-ai-changed-20-years-of-habits/) — An Atlassian principal engineer, including archiving all runbooks to start fresh. (not read: from issue text)
- [The impact of AI on a small team](https://docs.google.com/document/d/1_1OW7naRpTyTEDm8myfnuXtZFh8lDpS_uCm9-fxcLY0/edit) — A five-person team doing twice the work, with data on output and multitasking limits. (not read: from issue text)
- [How AI is changing software engineering at MEQ](https://helsachan.substack.com/p/working-at-meq-how-ai-is-changing) — Building a service in hours, fading traditional review and more isolated work. (not read: from issue text)
- [The puzzles were never the job](https://x.com/leo_guinan/status/2109375239914496122) — The argument that engineers' job is building systems that verify AI output. (not read: from issue text)
- [The death of a specialist](https://jordanterry.co.uk/the-death-of-aspecialist) — An Etsy engineer on LLMs reducing knowledge sharing between developers. (not read: from issue text)
- [The journey of a casual games engineer during the AI revolution](https://kobosoft.com/blog/the-journey-of-a-casual-games-engineer-during-the-ai-revolution) — Finishing an old side-project game in a few weeks. (not read: from issue text)

### Referenced

- [Mark Zuckerberg had a bold plan to replace Meta staff with AI (Reuters)](https://www.reuters.com/investigations/mark-zuckerberg-had-bold-plan-replace-meta-staff-with-ai-heres-how-it-imploded-2026-08-26/) — Source of the Meta data on code changes vs user-facing changes and incidents. (not read: from issue text)
- [Part 1 of the essay challenge](../engineering-career/2026-11-25-pragmaticengineer-essay-challenge-category-winners-part-1.md) — The first three categories, filed earlier.
- [How software engineering changed: a tale of two eras](../llm-usage/2026-11-03-pragmaticengineer-tale-of-two-eras.md) — The overall winning essay, filed earlier.
- [Antithesis deepdive](https://newsletter.pragmaticengineer.com/p/antithesis) — Earlier deepdive on Antithesis and its multiverse debugger, mentioned in the intro. (not read: from issue text)

## Packages and tools

- [CodeScene](https://codescene.com/) — Code health and behavioural code analysis tool; used via MCP for deterministic maintainability checks on agent-written code. · area: build-tooling
- [GitHub Copilot](https://github.com/features/copilot) — Model-agnostic coding assistant and agents mentioned in the Bluesky and Broadwise essays. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent whose Skills non-engineers author at Miro. · area: ai-llm

## Worth learning next

- Turn a recurring bug class in a Node.js service into a guardrail: a custom ESLint rule or a CI check, not just one regression test
- Acceptance-test-first workflows with coding agents (write the high-level tests, review them, let the agent implement)
- Measuring delivery, not output: DORA metrics and change failure rate as agent usage grows

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/essay-challenge-part-2
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29e696582c5c02)
