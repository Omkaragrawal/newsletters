---
title: "Reject Change, Sometimes"
source: "Software Design: Tidy First?"
date: 2026-09-02
topic: architecture
tags: [decision-making, trade-offs, javascript, engineering-leadership]
link: "https://newsletter.kentbeck.com/p/reject-change-sometimes"
gmail_thread: "1a06250e98e9beb6"
---

## Summary

Kent Beck continues his series on volatility in software development with the exception: when to go short on volatility. He uses Shannon's Demon (a trader who rebalances half into a safe box and half into a double-or-half coin flip every day, and grows while the all-in and all-safe traders stay flat) to build intuition, then maps strategies to his 3X model: rebalance and protect revenue in Extract, go all in on asymmetric bets in Explore, and in Expand invest in reducing the chance of dying. A small JavaScript simulator is included.

## Key takeaways

- With a symmetric payoff (double or half), all-in betting ends near flat while rebalancing half each round grows steadily: 100 coins becomes 112.5 after one win and one loss in either order.
- Extract phase: act like Shannon's Demon. Protect the revenue stream, take small growth bets, lower costs and keep changes reversible.
- Explore phase: payoffs are asymmetric (for example +300% or -33%), so going all in is rational; the question is how to play, not whether expected ROI is positive.
- Expand phase adds a third outcome, death, which erases all future gains, so value comes from engineering and ops work that lowers that risk (performance tuning, securing resources, backup and recovery) or helps clear the next growth bottleneck.
- During Expand, demand pulls growth; pushing adds risk, while removing friction sustains it.

## Links

- [Reject Change, Sometimes](https://newsletter.kentbeck.com/p/reject-change-sometimes) — The post with the outcome tables and the simulator. Its links to an earlier multi-armed bandit post and the hosted simulator are tracking redirects that could not be resolved (not read: from issue text).

## Worth learning next

- Map your current product or service to Explore, Expand or Extract and check whether your change policy (feature flags, reversibility, reliability work) matches it.
- The Kelly criterion and rebalancing as models for sizing risky engineering bets.

## Source

- Issue on the web: https://newsletter.kentbeck.com/p/reject-change-sometimes
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a06250e98e9beb6)
