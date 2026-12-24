---
title: "How AI exposes bad developer habits, a Raspberry Pi weather station, solving age verification, and more!"
source: "DEV Community"
date: 2026-04-01
topic: engineering-career
tags: [dev-digest, ai-adoption, company-culture, benchmarks, agent-memory]
link: ""
gmail_thread: "19d46c8913187bab"
---

## Summary

The weekly DEV Community newsletter. It flags the next Weekend Challenge (April 16) and the WeCoded writing challenge, shares three partner posts (Midnight's privacy-focused blockchain network, a Snowflake Cortex Code cheat sheet for data engineers, and Ghost's free disposable Postgres databases for agent memory), then lists the editors' Top 7: AI exposing team culture, a critique of benchmark-driven development around Cursor's file-search claims, a Raspberry Pi weather station, age verification as shared infrastructure, learning AI in public, a zero-knowledge file transfer tool, and a team dispute over code comments. It closes with Google's ADK multi-agent education track and community wins.

## Key takeaways

- AI adoption doesn't create team problems so much as reveal them: weak decision-making and review culture show up faster when code is cheap.
- Optimising for a headline benchmark (as argued about Cursor's file-search numbers) can mislead; measure on your own workload before trusting a speed claim.
- Giving agents a real database (Ghost's instant, disposable Postgres) is one practical answer to "agents can think but can't remember".
- Privacy by architecture (zero-knowledge file transfer where the server can't read content) is stronger than privacy by policy.
- Separate personal working notes from shared code comments: comments in the repo should serve the team, not your thinking process.

## Links

### Partner updates

- [Midnight Network is Live](https://dev.to/devsofmidnight/midnight-network-is-live-1apj) — A privacy-focused blockchain network for apps that protect user data while staying compliant. (not read: fetch limit)
- [The Data Engineer's Cortex Code Cheat Sheet](https://dev.to/snowflake/the-data-engineers-cortex-code-cheat-sheet-3b60) — Using Snowflake's Cortex Code agent for dbt workflows, query optimisation, permissions debugging and Airflow. (not read: fetch limit)
- [Your Agent Can Think; It Can't Remember](https://dev.to/ghostbuild/your-agent-can-think-it-cant-remember-5e1o) — Ghost's free tool that gives AI agents instant, disposable Postgres databases to store and search across sessions. (not read: fetch limit)

### Top 7

- [AI Didn't Break Your Culture. It Exposed It.](https://dev.to/jonoherrington/ai-didnt-break-your-culture-it-exposed-it-2729) — An engineering leader on what AI reveals about a team's decision-making. (not read: fetch limit)
- [Benchmark Oriented Development is a Road to Nowhere](https://dev.to/dmtrkovalenko/benchmark-oriented-development-is-a-road-to-nowhere-1518) — Argues Cursor's viral file-search benchmarks are more illusion than progress. (not read: fetch limit)
- [Building a Weather Station Using an Old Raspberry Pi](https://dev.to/nandofm/building-a-weather-station-using-an-old-raspberry-pi-5333) — Hardware setup through temperature calibration problems. (not read: fetch limit)
- [We Solved HTTPS. Why Haven't We Solved Age Verification?](https://dev.to/kevinbridges/we-solved-https-why-havent-we-solved-age-verification-2g9o) — Treating age verification as shared infrastructure rather than a per-platform burden. (not read: fetch limit)
- [I'm Learning AI in Public, and I Think Developers Need to Chill a Bit](https://dev.to/jon_at_backboardio/im-learning-ai-in-public-and-i-think-developers-need-to-chill-a-bit-31d2) — Reflections on learning AI openly and making it accessible. (not read: fetch limit)
- [I Built a File Transfer Tool That Can't Spy on You Even if it Wanted To](https://dev.to/aliirz/i-built-a-file-transfer-tool-that-cant-spy-on-you-even-if-it-wanted-to-2p39) — Zero-knowledge file transfer where privacy is enforced by design. (not read: fetch limit)
- [I Was Asked to Delete My Comments Before Committing](https://dev.to/filozofer/i-was-asked-to-delete-my-comments-before-committing-5437) — A team conflict over comments and how the author now separates personal notes from shared code. (not read: fetch limit)
- [Top 7 Featured DEV Posts of the Week](https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-ba0) — The full roundup post. (not read: fetch limit)

### Learning

- [Build Multi-Agent Systems with ADK](https://dev.to/deved/build-multi-agent-systems) — DEV and Google AI's education track on ADK, the A2A protocol and deploying agents to Cloud Run. (not read: fetch limit)

## Packages and tools

- [Ghost](https://dev.to/ghostbuild/your-agent-can-think-it-cant-remember-5e1o) — Free tool that spins up disposable Postgres databases for AI agents. · area: databases-orms
- [Snowflake Cortex Code](https://dev.to/snowflake/the-data-engineers-cortex-code-cheat-sheet-3b60) — Snowflake's coding agent for data engineering work. · area: ai-llm
- [Google Agent Development Kit (ADK)](https://github.com/google/adk-python) — Google's framework for building multi-agent systems. · area: ai-llm

## Worth learning next

- Benchmarking your own services honestly: representative workloads, tail latency and coordinated omission.
- Postgres as agent memory: schema and retrieval patterns for agents you build in Node.js.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d46c8913187bab)
