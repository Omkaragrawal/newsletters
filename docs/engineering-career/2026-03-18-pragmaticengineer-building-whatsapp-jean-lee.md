---
title: "Building WhatsApp with Jean Lee"
source: "The Pragmatic Engineer"
date: 2026-03-18
topic: engineering-career
tags: [small-teams, engineering-culture, erlang, performance-reviews, engineering-management, podcast]
link: "https://newsletter.pragmaticengineer.com/p/building-whatsapp-with-jean-lee"
gmail_thread: "19d01fc5b1973ce1"
---

## Summary

A podcast episode with Jean Lee, engineer #19 at WhatsApp, who stayed through the $19B Facebook acquisition and later managed at Meta. When Facebook bought it in 2014, about 30 engineers supported roughly 450 million users across eight platforms. The conversation covers the stack (Erlang on the backend, no cross-platform abstraction on clients), a culture with almost no process, how saying no to features and charging $1 a year kept growth deliberate, life inside Facebook after the deal, moving from IC to manager and sitting in calibration meetings, and whether AI-era small teams are really new.

## Key takeaways

- A tiny, senior team can carry a huge product: 30 engineers, 450M users, and in 2014 only four engineers were under 30. Experience may explain more of the speed than any tooling.
- WhatsApp had no Scrum, no TDD and no routine code review: cofounder Brian Acton reviewed each new hire's first PR in great detail, and that one review set the bar from then on. Process can be a substitute for trust rather than a source of quality; Skype, with about 1,000 engineers and mandatory Scrum, still lost.
- A visible "days since last outage" counter did the job of incident bureaucracy: no emails, no meetings, the number just reset to zero, and reliability stayed on everyone's mind.
- Ruthless scope control: the CEO rejected about 99% of feature requests, with the mission that a grandmother in the countryside should be able to use the app; video calling was held back for years until it was polished, and features were tested on family first.
- At Meta, engineers who regularly posted about their launches and learnings on the internal Facebook did noticeably better in performance calibration.
- AI can take over much of a manager's paperwork (OKRs, documentation, gathering performance data), but understanding and unblocking engineers remains person-to-person work. Advice to new grads: invest in fundamentals, because tools and languages come and go.

## Links

### Related deep dives

- [Building Meta's Threads app](https://newsletter.pragmaticengineer.com/p/building-metas-threads-app) — How a small Instagram team shipped Threads quickly by reusing Instagram's infrastructure. (not read: fetch limit)
- [How Big Tech runs tech projects and the curious absence of Scrum](https://blog.pragmaticengineer.com/project-management-at-big-tech/) — Survey-based look at how large tech companies run projects with engineer-led planning rather than formal Scrum. (not read: fetch limit)
- [Performance calibrations at tech companies, part 1](https://newsletter.pragmaticengineer.com/p/performance-calibrations) — How calibration meetings work and how managers prepare for them. (not read: fetch limit)
- [Performance calibrations at tech companies, part 2](https://newsletter.pragmaticengineer.com/p/performance-calibrations-part-2) — Continuation on calibration dynamics and what helps engineers' outcomes. (not read: fetch limit)

### Mentioned in the episode

- [That's 'Billion' with a 'B': Scaling to the Next Level at WhatsApp](https://www.erlang-factory.com/sfbay2014/rick-reed) — Rick Reed's Erlang Factory 2014 talk on how WhatsApp scaled its Erlang/FreeBSD backend to hundreds of millions of users. (not read: fetch limit)
- [Erlang](https://www.erlang.org) — The language and runtime WhatsApp chose for its backend, built at Ericsson for telecom switches. (not read: fetch limit)
- [Exaltitude](https://www.exaltitude.io) — Jean Lee's career coaching site for engineers. (not read: fetch limit)
- [A Random Walk Down Wall Street](https://www.amazon.com/Random-Walk-Down-Wall-Street/dp/1324051132) — Book recommendation on index investing. (not read: failed)
- [Surrounded by Idiots](https://www.amazon.com/Surrounded-Idiots-Revised-Expanded-Effectively/dp/1250420458) — Book recommendation on communicating with different behaviour types at work. (not read: failed)
- [What Color Is Your Parachute? for College](https://www.amazon.com/What-Color-Your-Parachute-College/dp/1984857568) — Book recommendation on choosing a career path after college. (not read: failed)

## Packages and tools

- [Erlang/OTP](https://www.erlang.org) — Concurrent, fault-tolerant runtime behind WhatsApp's backend · area: runtime

## Worth learning next

- Read how Erlang/OTP supervision trees give fault tolerance, and compare with Node.js cluster and worker restart patterns.
- Look at how your own team could replace one process ritual with a visible metric (outage counter, error budget).

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/building-whatsapp-with-jean-lee
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d01fc5b1973ce1)
