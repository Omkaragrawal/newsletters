---
title: "Issue #142 - Data Leakage: When Historical Data Gives Your Model an Unfair Advantage"
source: "Machine Learning Pills"
date: 2026-09-30
topic: ml-fundamentals
tags: [data-leakage, lookahead-bias, point-in-time-joins, pandas, evaluation]
link: "https://mlpills.substack.com/p/issue-142-data-leakage-historical"
gmail_thread: "1a0f15d19d91c64c"
---

## Summary

Explains lookahead bias, the data leakage that happens when historical feature tables contain values that were not yet available at decision time (corrected revenue figures, labels added later, snapshots taken after the event). Every feature needs two clocks: when the event happened and when it became usable. It shows pandas `merge_asof` point-in-time joins that pick the latest value available before each decision, contrasts them with the common "latest snapshot per user" join that leaks the future, and explains why a chronological train/test split alone isn't enough. The email cuts off partway through the label-maturity section (free preview only).

## Key takeaways

- Store an availability timestamp (`available_at`) separately from the event or reporting time, and keep revisions instead of overwriting values.
- Build training rows with point-in-time joins: `pd.merge_asof(..., by="user_id", left_on="decision_at", right_on="available_at", direction="backward")`, and assert `available_at <= decision_at`.
- Joining the latest snapshot per user to every historical decision silently gives the model future information.
- A chronological split protects evaluation order but not row contents; you need both time-ordered splits and features reconstructed as of each decision.
- Labels mature too: a 7-day conversion negative isn't known until 7 days pass, so only train on outcomes matured before the cutoff.
- Rebuilding old snapshots from today's event tables lets late-arriving events leak in.

## Links

- [Issue #142 - Data Leakage](https://mlpills.substack.com/p/issue-142-data-leakage-historical) — the full issue.

## Worth learning next

- Feature stores with point-in-time correctness (for example Feast).
- Walk-forward validation for time-dependent models.

## Source

- Issue on the web: https://mlpills.substack.com/p/issue-142-data-leakage-historical
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f15d19d91c64c)
