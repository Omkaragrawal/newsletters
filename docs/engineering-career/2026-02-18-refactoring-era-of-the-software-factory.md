---
title: "The Era of the Software Factory"
source: "Refactoring"
date: 2026-02-18
topic: engineering-career
tags: [ci-cd, ai-adoption, developer-productivity, feedback-loops, engineering-leadership]
link: "https://refactoring.fm/p/the-era-of-the-software-factory"
gmail_thread: "19c6fc8682299a1e"
---

## Summary

Luca Rossi and CircleCI CTO Rob Zuber read CircleCI's State of Software Delivery 2026 (28M+ CI workflows) as evidence that AI has made writing code cheap while testing, review, integration and deploy have not kept up. Feature-branch activity is up 59% year on year, but main-branch activity is down 7% and build success has dropped to 70.8%, a five-year low. The gap between elite and median teams is widening, and the deciding factor is the delivery infrastructure teams already had, not access to AI tools. The piece proposes treating delivery as a "software factory" run like a control system.

## Key takeaways

- Teams with CI pipelines under 15 minutes in 2023 are 5x more likely to be in the 99th percentile today: fast feedback built for humans is what makes AI-written code shippable.
- Elite teams have a median pipeline time under 3 minutes; average is 11 minutes, struggling teams over 25. Median time back to green after a failure is ~72 minutes (up 13%), and 25% worse on feature branches.
- The top 5% of teams nearly doubled throughput year on year while the bottom half stayed flat; 81% use AI, so tooling access is not the difference.
- Control-system model: setpoint (target quality and speed), sensors (tests, CI, production monitoring), actuators (developers and agents), feedback loop (did the build pass, did the deploy break anything). Unleashing agents without sensors gives more code and more breakage.
- When code gets cheap, prototype instead of researching: an overnight throwaway prototype (~$100 of compute) can beat weeks of user research.
- Where to start: audit push-to-verdict time (over 10 minutes, fix that first), make rollback under 5 minutes, kill flaky tests; share AI practices as a team (version-controlled CLAUDE.md, shared learning docs, weekly show-and-tell); make experiments cheap and decide weekly, not after a three-month pilot.
- 30% of developers say they have little or no trust in AI-generated code, which is a team-practice problem more than a model problem.

## Links

- [How to Build Product Development Teams — with Rob Zuber](https://refactoring.fm/p/how-to-build-product-development) — Refactoring podcast episode with CircleCI's CTO on how software gets shipped, what AI changes, building effective engineering groups, and standardisation versus flexibility; the detailed write-up is for paid readers.
- [CircleCI](https://circleci.com/) — CI/CD platform whose workflow data underpins the report.
- [State of Software Delivery 2026 data explorer](https://circleci.com/software-delivery-data-explorer/) — Interactive benchmark built from tens of millions of CircleCI workflows; filter by team size, industry and region and compare your own metrics with median and top-5% teams.
- [Welcome to Gas Town](https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04) — Steve Yegge's system of many coding agents working in parallel under higher-level planning agents; the newsletter calls it chaotic and token-hungry but directionally right, while noting it still only speeds up coding. (not read: failed)
- [What's good for humans is good for AI](https://refactoring.fm/p/whats-good-for-humans-is-good-for) — Earlier Refactoring piece arguing there is no special recipe for AI-friendly work: the practices that help human engineers are the ones that get value out of AI.
- [Compound Engineering: How Every Codes With Agents](https://every.to/chain-of-thought/compound-engineering-how-every-codes-with-agents) — Every's plan, work, review, compound loop where each task leaves the system easier to build on, plus their plugin and a staged path for adopting coding agents.
- [Facilitating AI adoption at Imprint](https://lethain.com/company-ai-adoption/) — Will Larson's notes on 18 months of driving internal LLM and agent adoption: centralised prompts, standard platforms, metrics, internal agent architecture, and pairing product engineers with domain experts.
- [Inside a five-year-old startup's rapid AI makeover](https://newsletter.pragmaticengineer.com/p/ai-first-makeover-craft) — How Craft Docs built Craft Agents, an open-source visual tool for working with agents, and got engineering, support, marketing and HR using it.

## Packages and tools

- [CircleCI](https://circleci.com/) — Hosted CI/CD platform; source of the State of Software Delivery data. · area: devops-infra
- [Gas Town](https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04) — Steve Yegge's multi-agent coding orchestration setup. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent whose CLAUDE.md instructions the piece suggests versioning as a shared team artifact. · area: ai-llm

## Worth learning next

- Measure your own pipeline: push-to-verdict time, flaky-test rate and time to recover a red main build, then cut the slowest stage (test parallelism, build caching in Docker/CI).
- Fast rollback for Node.js services on Kubernetes (deployment revisions, feature flags) so mistakes stay cheap.
- A shared, version-controlled agent instruction file and review checklist for your team's coding agents.

## Source

- Issue on the web: https://refactoring.fm/p/the-era-of-the-software-factory
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c6fc8682299a1e)
