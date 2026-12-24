---
title: "3 Reasons to Ship Smaller Code Changes"
source: "The Software Engineer Weekly"
date: 2026-01-25
topic: engineering-career
tags: [code-review, pull-requests, deployment, developer-productivity]
link: "https://www.thesweekly.com/p/3-reasons-to-ship-smaller-code-changes"
gmail_thread: "19bf5c76ea0c56d0"
---

## Summary

A short essay by Kevin Naughton Jr. arguing that breaking work into small, isolated pull requests is an underrated engineering skill. Large PRs that touch dozens of files look impressive but are harder to review, riskier to deploy and more painful to merge. He gives three reasons to keep changes small and a simple way to slice a feature across layers. The opening sponsor slot for the author's own cross-posting tool is left out.

## Key takeaways

- Ship the "pipes" before the "water": put the database migration in one PR, the internal API logic in a second and the UI in a third, so each layer is proven on its own before users see the feature.
- Review quality falls as size grows: a 10-line change gets 20 comments while a 1,000-line change is often approved at a glance, so small PRs catch more bugs and get approved faster.
- Small changes shrink the blast radius: when a regression appears you know which 20 lines caused it, and reverting one isolated change is safe and instant, unlike rolling back a large architectural shift.
- Long-lived feature branches pile up merge conflicts and rebase work; merging small pieces to main often, even before the feature is live, keeps you in sync.

## Worth learning next

- Practise expand-and-contract migrations so schema changes can merge ahead of the code that uses them without breaking the running service.
- Pair small PRs with feature flags to merge unfinished features to main safely.

## Source

- Issue on the web: https://www.thesweekly.com/p/3-reasons-to-ship-smaller-code-changes
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bf5c76ea0c56d0)
