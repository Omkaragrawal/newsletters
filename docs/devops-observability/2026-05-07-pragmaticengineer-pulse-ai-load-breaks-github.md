---
title: "The Pulse: AI load breaks GitHub – why not other vendors?"
source: "The Pragmatic Engineer"
date: 2026-05-07
topic: devops-observability
tags: [reliability, incidents, scalability, capacity-planning, github, ai-agents]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-ai-load-breaks-github-why"
gmail_thread: "19e0388edbbdc499"
---

## Summary

A free excerpt from The Pulse on GitHub's reliability crisis in spring 2026. Third-party trackers put GitHub at roughly 86% uptime ("zero nines"), and late April added a data-integrity bug where merge-queue squash merges silently dropped commits in 2,092 pull requests, a six-hour Elasticsearch overload that hid PRs and issues, Actions outages and a Wiz-reported RCE reachable through `git push`. Mitchell Hashimoto announced Ghostty is leaving GitHub. GitHub's CTO blamed agent-driven load; Gergely shows the real increase was about 3.5x over two years and argues much of the pain is self-inflicted: late capacity planning (10x plan only in October 2025, revised to 30x in February 2026), a mid-flight migration to Azure, 18 years of tech debt and a large, coupled organisation. Other vendors (Vercel, Linear, Sentry, GitLab) absorbed similar AI growth without comparable outages.

## Key takeaways

- A data-integrity failure (lost commits from squash merges in a merge queue) is far worse than an availability dip: customers must find and repair the damage themselves, so treat integrity promises as the top reliability tier and communicate about them that way.
- A 3.5x load increase over two years should be manageable for stateless, horizontally scaled services; it hurts when a request fans out into stateful subsystems (git storage, mergeability, search, webhooks, background jobs), where cache misses turn into database load and retries amplify traffic.
- Capacity plans set a year ahead break when workload shape changes (agents open far more PRs and runs); Google prepared for 10x code volume a year earlier, GitHub started in October 2025 and had to revise to 30x by February 2026.
- Doing a large infrastructure migration (own data centres to Azure) while load spikes multiplies outage risk.
- Vendor status pages can understate pain; independent trackers that aggregate incidents gave a truer picture (about 2 to 3 hours of partial downtime a day over 90 days).
- Self-hosted forges (Forgejo), GitLab or Bitbucket are the practical fallbacks when a hosted platform stops being fit for daily work.

## Links

- [The Pulse: GitHub breaks](https://newsletter.pragmaticengineer.com/p/the-pulse-github-breaks) — The full paid issue this excerpt comes from. (not read: fetch limit)
- [Does GitHub still merit being the top git platform for AI-native development?](https://newsletter.pragmaticengineer.com/i/192229275/1-does-github-still-merit-top-git-platform-for-ai-native-development-status) — Earlier Pulse section that measured GitHub at about one nine of availability. (not read: fetch limit)
- [The Missing GitHub Status Page](https://mrshu.github.io/github-statuses/) — Third-party tracker that rebuilds GitHub's real uptime from incidents, showing about 85.5% over 90 days. (not read: fetch limit)
- [GitHub incident: merge queue squash merges](https://www.githubstatus.com/incidents/zsg1lk7w13cf) — Status entry for the 23 April bug where merge groups with several PRs produced incorrect squash commits that reverted earlier changes. (not read: fetch limit)
- [GitLab docs: squash and merge](https://docs.gitlab.com/user/project/merge_requests/squash_and_merge/) — Explains squash merging, which collapses a branch's commits into one commit on merge. (not read: fetch limit)
- [Post on GitHub emailing affected commits](https://x.com/davidxia_/status/2047642368724120043) — A user sharing GitHub's email listing the affected commits. (not read: failed)
- [Can Duruk on GitHub's response](https://x.com/can/status/2047823390342324572) — Modal engineer criticising GitHub for downplaying the integrity incident. (not read: failed)
- [Mario Zechner on the outage](https://x.com/badlogicgames/status/2048803113683788138) — Developer reaction to PRs and issues disappearing. (not read: failed)
- [David Cramer on the outage](https://x.com/zeeg/status/2048810616849355252) — Sentry co-founder's reaction to the outages. (not read: failed)
- [GitHub incident: issues and PRs missing (Elasticsearch)](https://www.githubstatus.com/incidents/ql942tw29yl6) — The six-hour 27 April incident where an overloaded search cluster hid PRs, issues and projects in the UI. (not read: fetch limit)
- [GitHub incident: some pull requests not showing](https://www.githubstatus.com/incidents/x69zbgdyfzg0) — 28 and 29 April incident with missing and incomplete pull requests. (not read: fetch limit)
- [GitHub incident: GitHub Actions problems](https://www.githubstatus.com/incidents/dbypmw7h77l5) — Actions degradation on 28 April. (not read: fetch limit)
- [Wiz: GitHub RCE vulnerability (CVE-2026-3854)](https://www.wiz.io/blog/github-rce-vulnerability-cve-2026-3854) — Critical flaw letting an attacker reach all repositories via a crafted `git push`; fixed on github.com in six hours, unpatched Enterprise Server stays exposed. (not read: fetch limit)
- [Ghostty is leaving GitHub](https://mitchellh.com/writing/ghostty-leaving-github) — Mitchell Hashimoto explains he logged an outage almost every working day and can no longer do serious work on GitHub. (not read: fetch limit)
- [An update on GitHub availability](https://github.blog/news-insights/company-news/an-update-on-github-availability/) — GitHub CTO's post blaming agent load, describing how one PR touches many subsystems, and the 10x then 30x capacity plans. (not read: fetch limit)
- [GitHub will prioritise migrating to Azure over feature development](https://thenewstack.io/github-will-prioritize-migrating-to-azure-over-feature-development/) — Report on GitHub's 12-month move from its own data centres to Azure, started October 2025. (not read: fetch limit)
- [How Big Tech prepares for AI (Google section)](https://newsletter.pragmaticengineer.com/i/167269400/google) — July 2025 piece noting Google SREs preparing for 10x more code reaching production. (not read: fetch limit)
- [Self-hosted git server with Tailscale and Forgejo](https://tailscale.com/blog/self-hosted-git-server-tailscale-forgejo) — Guide to running a private Forgejo forge reachable over a tailnet. (not read: fetch limit)
- [The Pulse: did capacity shortages...](https://newsletter.pragmaticengineer.com/p/the-pulse-did-capacity-shortages) — This week's Pulse: Anthropic capacity and dev relations, Amazon allowing Claude Code and Codex, small AI-forward teams. (not read: fetch limit)

## Packages and tools

- [Forgejo](https://forgejo.org/) — Open source, self-hostable git forge and GitHub alternative. · area: devops-infra
- [Ghostty](https://ghostty.org/) — Open source terminal emulator whose project is leaving GitHub. · area: cli-terminal
- [GitHub merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue) — Batches PRs into merge groups and tests them before merging; the feature hit by the squash bug. · area: devops-infra
- [Elasticsearch](https://github.com/elastic/elasticsearch) — Search engine behind GitHub's PR and issue lists; its overload caused the six-hour outage. · area: databases-orms

## Worth learning next

- Capacity planning for fan-out workloads: modelling how one user action multiplies into downstream calls, and load-testing for 10x step changes.
- Classifying incidents by integrity versus availability, and runbooks for integrity breaches (detection, customer comms, recovery tooling).
- Retry budgets and backpressure to stop retries amplifying overload.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-ai-load-breaks-github-why
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e0388edbbdc499)
