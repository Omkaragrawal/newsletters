---
title: "JavaScript Weekly #809: What Claude spends building with 12 JavaScript stacks"
source: "JavaScript Weekly"
date: 2026-11-04
topic: nodejs
tags: [javascript-weekly, coding-agents, supply-chain-security, node-releases, npm]
link: "https://javascriptweekly.com/issues/809"
---

## Summary

The lead covers an experiment where Claude built the same app five times in each of twelve JavaScript stacks: AI build costs overlapped for most framework pairs, but shipped JavaScript varied hugely (0 KB for Astro up to 115-142 KB for React Router, TanStack Start and Next.js). The issue also notes Node.js 27's first-ever alpha under the new release process and Node 26 becoming LTS. Supply-chain items stand out for backend work: release cooldowns, npm typosquat filtering, Dependabot missing bun.lock, and GitHub blocking pull_request_target by default.

## Key takeaways

- "Framework X is better for agents" claims mostly did not hold on cost; output bundle size was the real differentiator.
- Node 26 is now the "Lithium" LTS line; Node 27 starts a new process where every line spends six months in alpha before Current.
- A one-week install cooldown for new package versions blocks many hijacks, which are often caught within hours.
- GitHub's dependency graph does not parse bun.lock, so Dependabot only sees direct dependencies in Bun projects.
- GitHub Actions blocks pull_request_target by default in public repos from December 2 (brownouts on Nov 9 and 16).
- Releases: Vitest 5.1 (--since-last-run), Rspack 2.3 (5-20% faster builds), Postgres.js 4.0 (rewrite, ESM-only), Temporal API in Cloudflare Workers.

## Worth learning next

- Configure a minimum release age / cooldown in your package manager and CI for Node.js services.
- Plan the upgrade path for services onto Node 26 LTS and track the alpha/Current cadence.
