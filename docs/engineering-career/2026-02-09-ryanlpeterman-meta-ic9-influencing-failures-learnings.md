---
title: "Meta Distinguished Eng (IC9) On Influencing Engs, Failures, and Learnings"
source: "The Peterman Pod (Ryan Peterman)"
date: 2026-02-09
topic: engineering-career
tags: [staff-engineer, influence, code-review, career-growth, failed-projects]
link: "https://www.developing.dev/p/meta-distinguished-eng-ic9-on-influencing"
gmail_thread: "19c41fdb416b42fd"
---

## Summary

Podcast interview, with full transcript, with Adam Ernst, a Distinguished Engineer (IC9) at Meta who built much of Facebook's iOS infrastructure. He tells how replacing Core Data with an immutable model layer got him to staff, how ComponentKit (React's ideas for native iOS) got him to senior staff, and how a two-year cross-platform framework, ComponentScript, failed and was shut down. Along the way he shares tactics for influencing engineers without authority, why he does so much code review, and why he never moved into management.

## Key takeaways

- Influence without authority: talk live (in person or video) rather than in long written threads, start by agreeing with the other side's instinct, bring hard data (they took apart Core Data's behaviour to prove why it couldn't scale), and where possible do the migration work for other teams so they only have to approve it.
- Code review is an undervalued lever: he reviewed about 1,600 diffs in one half (~14 per workday). Comments should explain why you care, not only what to change, leave the author room to disagree, and ask for missing context to be added to the diff summary.
- A technically excellent framework can still lose. ComponentScript had no clear target user (iOS engineers didn't want JavaScript, JS engineers preferred React Native), insisted on GraphQL data consistency when a competing server-driven approach that skipped it was good enough for most products, and was pitched to everyone at once instead of a few committed early adopters.
- Kill failing projects cleanly: after a weak performance rating he cancelled ComponentScript, helped every product migrate off it and deleted the code entirely, which earned goodwill. He had sensed for a year that it wasn't working and reacted by writing more code; listening to that doubt earlier would have been better.
- Allies and compromise drive adoption: respected senior engineers backing ComponentKit and reusing a rival framework's data-source layer helped bring holdouts on board. Declarative UI fits scrolling, mostly static lists like News Feed better than very dynamic drag-and-drop screens.
- Depth and breadth grow together if, when blocked by another team's system, you debug several layers into it yourself and arrive with the root cause; you learn the system and earn that team's respect.
- At IC9 he stopped worrying about whether his work looks "senior enough" and checks in with his manager often to make sure he is solving problems the org needs solved.

## Links

- [Episode on YouTube](https://youtu.be/YA_OYJF3Mmw) — Video version of the interview. (not read: failed)
- [Episode on Spotify](https://open.spotify.com/episode/3KJfod9Iwc0fy3u9bXOhAq) — Audio version of the interview. (not read: failed)
- [The Peterman Pod on Apple Podcasts](https://podcasts.apple.com/us/podcast/the-peterman-pod/id1777363835) — The podcast's show page. (not read: failed)

## Packages and tools

- [ComponentKit](https://github.com/facebook/componentkit) — Facebook's React-inspired declarative UI framework for iOS that Adam built · area: frontend-ui
- [Litho](https://github.com/facebook/litho) — Facebook's declarative UI framework for Android, the counterpart to ComponentKit · area: frontend-ui
- [Buck](https://github.com/facebook/buck2) — Meta's build system, one of the systems he learned by debugging into it · area: build-tooling
- [GraphQL](https://graphql.org) — Query language co-invented at Facebook; its data-consistency demands slowed ComponentScript · area: http-networking

## Worth learning next

- Practise the "do the migration for them" pattern on a small internal change (for example a shared Node.js logger or config library) and track how adoption compares with asking teams to migrate.
- Write a short post-mortem template for killing a project: signals seen, cleanup plan, and lessons, so ending work is planned rather than dragged out.

## Source

- Issue on the web: https://www.developing.dev/p/meta-distinguished-eng-ic9-on-influencing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c41fdb416b42fd)
