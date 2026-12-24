---
title: "Revisiting “No Silver Bullets” in the age of AI"
source: "The Pragmatic Engineer"
date: 2026-05-12
topic: engineering-career
tags: [engineering-productivity, sre, ai-coding, open-source, software-delivery, reliability]
link: "https://newsletter.pragmaticengineer.com/p/revisiting-no-silver-bullets-in-the"
gmail_thread: "19e1d3208dde4a5d"
---

## Summary

A deep dive that tests Fred Brooks's 1986 essay "No Silver Bullet" against 40 years of hindsight: did any single technology or method deliver a 10x gain in productivity, reliability or simplicity? It walks through version control, IDEs, CI/CD, open source and package managers, Stack Overflow, cloud, platform/DevEx teams, SRE and Scrum, concluding that together they sped up iteration 10-100x but none did it alone, and complex software (GTA VI as the example) still takes years. It then asks whether SRE was a silver bullet for Google Search specifically, whether open source plus GitHub was a "silent" one, and whether AI coding agents, which multiply code output, actually improve the things Brooks measured. The email copy is cut partway through the open-source section (paid deep dive).

## Key takeaways

- Brooks's test is strict: one development, by itself, giving an order-of-magnitude gain in productivity, reliability or simplicity. Raw code output is not on that list, which is why "AI writes 100x more code" doesn't automatically qualify.
- The real gains since 1986 came from combinations (version control + CI/CD + feature flags + on-call + fast reverts) and mostly improved iteration speed, not the complexity of what ships; ambitions rise to eat the gains.
- SRE looks like a silver bullet only in context: Google Search has had roughly one global outage (about an hour, August 2022) in 15 years, but other Google services and GitHub (which also has SREs) are far less reliable. Reliability as a founding value plus heavy investment matters more than the job title.
- Brooks's 1995 follow-up: motivation can raise productivity, while good environment and tooling mostly remove negatives rather than add positives.
- Scrum shortened cycles from months to weeks, but teams shipping daily often found sprints got in the way and moved to Kanban-style flow.
- Release cadence is a good proxy for progress: browser teams went from cakes for yearly releases to monthly stable releases, and Chrome is moving to two-week releases.

## Links

- [TechPays has been acquired by Levels.fyi](https://blog.pragmaticengineer.com/techpays-has-been-acquired-levels-fyi/) — Announcement that the author's European tech compensation site, built on the side for a few years, now belongs to Levels.fyi. (not read: fetch limit)
- [No Silver Bullet: Essence and Accidents of Software Engineering (paper)](https://www.cs.unc.edu/techreports/86-020.pdf) — Brooks's original 1986 paper arguing that the essential complexity of software can't be removed by any single tool, only accidental difficulties can. (not read: fetch limit)
- [The Mythical Man-Month deep dive, part 1](https://newsletter.pragmaticengineer.com/p/what-changed-in-50-years-of-computing) — First part of the newsletter's look at what changed in 50 years of computing since Brooks's book. (not read: fetch limit)
- [The Mythical Man-Month deep dive, part 2](https://newsletter.pragmaticengineer.com/p/what-changed-in-50-years-of-computing-8d0) — Second part of the same series. (not read: fetch limit)
- [The Mythical Man-Month deep dive, part 3](https://newsletter.pragmaticengineer.com/p/mythical-man-month-part-3) — Third part of the series on the book's predictions and legacy. (not read: fetch limit)
- [The Mythical Man-Month deep dive, part 4](https://newsletter.pragmaticengineer.com/p/mythical-man-month-part-4) — Final part of the series. (not read: fetch limit)
- [The Pulse #134](https://newsletter.pragmaticengineer.com/p/the-pulse-134) — Cited for Stack Overflow being "pretty much dead" by 2025 as developers moved to AI tools. (not read: fetch limit)
- [The program/platform split at Uber](https://newsletter.pragmaticengineer.com/p/program-platform-split-uber) — How Uber organised product-facing program teams versus platform teams. (not read: fetch limit)
- [Developer experience at Uber](https://newsletter.pragmaticengineer.com/p/developer-experience-at-uber) — How Uber's internal developer experience function evolved. (not read: fetch limit)
- [Mozilla and the IE team's release cake tradition](https://limpet.net/mbrubeck/2012/10/26/mozilla-ie10-cake.html) — A Firefox engineer's post on the IE team sending cakes for major Firefox releases, shrinking to cupcakes once Firefox moved to six-week releases. (not read: fetch limit)
- [Chrome moves to a two-week release cycle](https://developer.chrome.com/blog/chrome-two-week-release) — Chrome's announcement that stable releases will ship every two weeks. (not read: fetch limit)
- [How Big Tech runs tech projects and the curious absence of Scrum](https://newsletter.pragmaticengineer.com/p/project-management-in-tech) — Survey-based piece on why many fast-shipping teams dropped Scrum rituals for lighter flow. (not read: fetch limit)
- [GTA 6 development history](https://thegameswiki.com/gta6/wiki/development-history) — Cited for initial planning of GTA VI starting around 2014. (not read: fetch limit)
- [When GTA 6 development started](https://gamerant.com/gta-6-development-start-date-when/) — Cited for full development starting around 2020. (not read: fetch limit)
- [Rockstar confirms GTA VI development](https://x.com/RockstarGames/status/1489617718009606150) — Rockstar's February 2022 post confirming the game was in development. (not read: failed)
- [Google Search outage, August 2022](https://www.gadgets360.com/internet/news/google-search-maps-photos-drive-youtube-experiencing-outages-in-some-parts-of-the-world-3238156) — News report of the roughly hour-long outage across Search and other Google services. (not read: fetch limit)
- [Google services outages](https://en.wikipedia.org/wiki/Google_services_outages#December_2020_services_outage) — Wikipedia list of outages across Google's other services, including December 2020. (not read: fetch limit)
- [Reliability engineering deep dive](https://newsletter.pragmaticengineer.com/p/reliability-engineering) — The newsletter's history of SRE with Dave O'Connor: Google's 2003 SRE role as "software engineers designing an ops team" and how DevOps spread the ideas. (not read: fetch limit)
- [The Pulse: GitHub breaks](https://newsletter.pragmaticengineer.com/p/the-pulse-github-breaks) — On GitHub's poor availability ("zero nines") amid a 3.5x load increase. (not read: fetch limit)
- [AI load breaks GitHub](https://blog.pragmaticengineer.com/the-pulse-ai-load-breaks-github/) — Argues part of GitHub's reliability problem is self-inflicted rather than only load from AI agents. (not read: fetch limit)
- [Google SRE books](https://sre.google/books/) — Google's free SRE books: Site Reliability Engineering (first and second editions), The Site Reliability Workbook and Building Secure and Reliable Systems.
- [AI tools for software engineers, with Simon Willison](https://newsletter.pragmaticengineer.com/p/ai-tools-for-software-engineers-simon-willison) — The first Pragmatic Engineer Podcast episode, where Willison names open source as his career's biggest productivity leap. (not read: fetch limit)
- [Simon Willison on open source as a productivity leap (video)](https://youtu.be/uRuLgar5XZw?t=2141) — The timestamped podcast moment quoted in the article. (not read: failed)

## Packages and tools

- [Git](https://github.com/git/git) — Version control, listed as one of the big post-1995 productivity gains. · area: build-tooling
- [Subversion](https://subversion.apache.org/) — Earlier centralised version control. · area: build-tooling
- [Jenkins](https://github.com/jenkinsci/jenkins) — CI server that followed CruiseControl. · area: devops-infra
- [GitHub Actions](https://github.com/features/actions) — Hosted CI/CD named among SaaS CI tools. · area: devops-infra
- [CircleCI](https://circleci.com/) — Hosted CI service. · area: devops-infra
- [GitLab CI](https://docs.gitlab.com/ee/ci/) — CI/CD built into GitLab. · area: devops-infra
- [Vercel](https://vercel.com/) — Platform-as-a-service built on hyperscalers. · area: devops-infra
- [Netlify](https://www.netlify.com/) — Platform-as-a-service for web apps. · area: devops-infra
- [Supabase](https://github.com/supabase/supabase) — Postgres-based backend platform built on cloud providers. · area: databases-orms
- [turbopuffer](https://turbopuffer.com/) — Vector and search database built on object storage. · area: databases-orms
- [Levels.fyi](https://www.levels.fyi/) — Tech compensation data site that acquired TechPays. · area: utilities

## Worth learning next

- Read the original "No Silver Bullet" paper and map its "essence vs accident" split onto what AI coding agents actually change.
- Google's SRE book chapters on error budgets and SLOs, applied to a Node.js service's on-call setup.
- How to measure engineering productivity beyond output (lead time, change failure rate, recovery time).

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/revisiting-no-silver-bullets-in-the
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e1d3208dde4a5d)
