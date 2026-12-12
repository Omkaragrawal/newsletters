---
title: "Leap Seconds: The Backend Time Zone You Never Knew You Had"
source: "The Backend Developers"
date: 2026-10-17
topic: devops-observability
tags: [time, ntp, distributed-systems, outages, reliability]
link: "https://thebackenddevelopers.substack.com/p/leap-seconds-the-backend-time-zone"
gmail_thread: "1a148990f47cd341"
---

## Summary

Leap seconds are inserted irregularly (27 since 1972, the last at the end of 2016) to keep UTC within 0.9 s of Earth's rotation, and they have caused real outages, such as a roughly 40-minute Reddit outage and a Cloudflare DNS incident on 1 January 2017. The root problem is code that measures durations with the wall clock, which can step, repeat or go backwards. Leap seconds are being phased out by 2035 and none is scheduled for December 2026, but the replacement scheme is not defined yet. The practical defence lives in clock choice, storage format and NTP configuration rather than in application date libraries.

## Key takeaways

- Always measure elapsed time with a monotonic clock: `time.monotonic()` in Python, `System.nanoTime()` in Java, the monotonic reading inside Go's `time.Now()`, and `performance.now()` or `process.hrtime.bigint()` in Node.js.
- Store UTC or Unix timestamps and convert to local time only at the presentation boundary; keep time-zone logic out of business code.
- Leap smearing (spreading the extra second over 24 hours on the NTP side) keeps clocks continuous and invisible to apps; Google's public NTP smears, while other clouds historically did not, so configure chrony explicitly.
- Never mix smeared and non-smeared NTP sources in one fleet, or nodes will disagree by up to a second during the smear.
- Build tolerance for small clock skew (hundreds of ms) into token validation, cache TTLs and coordination logic.
- Most standard libraries cannot represent 23:59:60 (Python's datetime raises), so precise timescale work needs dedicated libraries such as Astropy.

## Links

- [Leap second](https://en.wikipedia.org/wiki/Leap_second) — Encyclopedia entry explaining that 27 positive leap seconds were added to UTC between 1972 and the last one at the end of 2016, because Earth's rotation is irregular. It also covers the international decision to widen the allowed gap between UT1 and UTC, which ends routine leap seconds.
- [No leap second will be introduced at the end of December 2026](https://news.ycombinator.com/item?id=48846281) — Hacker News discussion of the announcement that no leap second is scheduled for December 2026. (not read: failed)
- [Why do we add leap seconds, and how often does this actually happen?](https://www.quora.com/Why-do-we-add-leap-seconds-and-how-often-does-this-actually-happen) — Q&A thread on why leap seconds exist and how often they are added. (not read: failed)
- [Why do we have a leap hour but not a leap minute or second?](https://www.quora.com/Why-do-we-have-a-leap-hour-but-not-a-leap-minute-or-second) — Q&A thread on calendar and clock adjustments, cited for background. (not read: failed)
- [The 1960 meeting](https://www.makenoimage.com/lets-talk-history/the-1960-meeting) — A history post claiming the 1960 redefinition of the second cut timekeeping loose from Earth's rotation and that the end of leap seconds threatens a point of no return. It promotes its own sun-based calendar and leans conspiratorial, so treat it as opinion rather than a technical source.
- [SEC Filing, 4D Molecular Therapeutics](https://ir.4dmoleculartherapeutics.com/node/6166/html) — The 2019 S-1 registration statement for 4D Molecular Therapeutics' Nasdaq IPO, describing its gene therapy vector platform, lead programmes and losses; nothing in it concerns leap seconds.
- [S-1, SEC.gov](https://www.sec.gov/Archives/edgar/data/1808945/000119312520252416/d903272ds1.htm) — A 2020 S-1 registration statement for the IPO of Spinal Elements, a spine surgery device maker, covering its products, private equity ownership and financial risks; it has nothing to do with leap seconds.
- [Current Affairs March 2026 - full monthly compilation](https://c4scourses.in/ca-month/2026-03) — An exam-prep compilation of daily current affairs for March 2026, aimed at candidates for Indian banking and securities regulator exams, covering topics such as GDP revisions and RBI and SEBI actions.
- [Cloudflare outage on November 18, 2025 post mortem](https://news.ycombinator.com/item?id=45973709) — Hacker News thread on Cloudflare's November 2025 outage, where a database permissions change produced an oversized bot-management config file that crashed the traffic proxy. Commenters discuss staged rollouts, config validation and incident culture; it is not itself a leap-second incident.
- [What is your IT conspiracy theory?](https://www.reddit.com/r/sysadmin/comments/1elnoxj/what_is_your_it_conspiracy_theory/) — A sysadmin Reddit thread of half-joking theories, cited for anecdotes about time-related failures. (summary from the article)
- [What's the most ambitious project you've built with Claude Code?](https://www.reddit.com/r/ClaudeCode/comments/1wvwomk/whats_the_most_ambitious_project_youve_built_with/) — A Reddit thread about Claude Code projects with no clear link to the topic. (summary from the article)
- [People who deployed IPv6, please share your negative experiences](https://www.reddit.com/r/networking/comments/xtkiog/people_who_deployed_ipv6_please_share_your/) — A networking Reddit thread on IPv6 deployment pain, loosely cited for operational war stories. (summary from the article)
- [A List of Post-mortems](https://www.jayxu.com/a-list-of-post-mortems) — A Chinese-language collection of public outage post-mortems grouped by cause. Its time section lists the 2016 Cloudflare DNS leap-second failure and Linux leap-second bugs from 2009 and 2012.
- [Is Rust a career dead-end? As opposed to C++](https://www.reddit.com/r/rust/comments/1f5mt1f/is_rust_a_career_deadend_as_opposed_to_c_or_any/) — A Rust career discussion with no clear tie to leap seconds. (summary from the article)
- [A Survey of DDOS Attack Detection Techniques for IoT Systems](https://www.mdpi.com/2079-9292/11/23/3892) — A 2022 survey from the journal Electronics on how hijacked IoT devices are used in DDoS attacks, reviewing 13 detection systems with and without blockchain; it is unrelated to leap seconds.

## Packages and tools

- [chrony](https://chrony-project.org/) — NTP implementation; the article shows its leapsecmode setting in chrony.conf for choosing how a leap second is applied. · area: devops-infra
- [Google Public NTP](https://developers.google.com/time) — Public NTP service at time.google.com that smears leap seconds instead of stepping the clock. · area: devops-infra
- [IANA tzdata](https://www.iana.org/time-zones) — The time zone database, which also tracks the leap-second table. · area: utilities
- [Astropy](https://www.astropy.org/) — Python astronomy library whose time scales can represent leap seconds, recommended for precise timescale work. · area: utilities
- [Astral](https://pypi.org/project/astral/) — Python library for sun position and daylight times, named among the time-handling libraries. · area: utilities
- [PostgreSQL](https://www.postgresql.org/) — Relational database, mentioned in the discussion of how backends store and compare timestamps. · area: databases-orms
- [Cassandra](https://cassandra.apache.org/) — Distributed database named among systems sensitive to clock behaviour. · area: databases-orms
- [Redis](https://redis.io/) — In-memory store named among systems sensitive to clock behaviour. · area: databases-orms
- [Kubernetes](https://kubernetes.io/) — Container orchestrator, mentioned as part of a typical backend stack exposed to node clock problems. · area: devops-infra

## Worth learning next

- Wall clock vs monotonic clock in Node.js and how JWT `exp`/`nbf` checks handle clock skew
- chrony configuration and Amazon Time Sync Service on AWS
- Why distributed systems use logical or hybrid logical clocks instead of wall time for ordering

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/leap-seconds-the-backend-time-zone
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a148990f47cd341)
