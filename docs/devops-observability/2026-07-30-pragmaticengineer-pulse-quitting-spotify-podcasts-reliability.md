---
title: "The Pulse: Quitting Spotify Podcasts over reliability"
source: "The Pragmatic Engineer"
date: 2026-07-30
topic: devops-observability
tags: [reliability, incidents, postmortems, ai-adoption, status-pages]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-quitting-spotify-podcasts-e37"
gmail_thread: "19fb3c16a1394913"
---

## Summary

A free excerpt from The Pulse in which Gergely Orosz explains why he stopped publishing video episodes of his podcast on Spotify. Episode publishing broke in three of five weeks (a pipeline bug on 20 May, a broad Spotify outage on 17 June, and a transcoding capacity problem on 24 June), there was no status page, and the promised incident review arrived weeks late with a timeline that understated how customers noticed before Spotify's own alerts. He sets this against Spotify's public talk of 4,500 deploys a day, 73% AI-assisted PRs and engineers running many parallel Claude sessions, and asks whether the company has a corporate "AI psychosis" in which reliability of the profitable core is traded for the next big thing. He closes with Max Kanat-Alexander's "suck less with every release" rule.

## Key takeaways

- If customers report an outage before your alerts fire, the incident review should say so plainly; hiding it erodes trust more than the outage. Spotify's report was corrected only after he complained.
- Creator-facing pipelines need visible processing status and a status page; with neither, users can't tell a partial publishing delay from a full outage.
- Spotify's first bug: a new publishing-eligibility field wasn't wired into the trigger that wakes the downstream publish step, so episodes became eligible but never propagated. Their fix was to stop such fields being added without the matching downstream trigger.
- The 24 June incident was transcoding running out of capacity during an upload spike (a batch reprocessing job plus a scheduling bug), with early alerts not recognised as a capacity problem for about four hours.
- Fast AI-driven shipping without matching investment in verification and reliability shows up as product decay, and when users can switch they leave. Fixing what bothers users each release ("sucking less") retains them better than piling on features.

## Links

- [The Pulse: Quitting Spotify Podcasts (full issue)](https://newsletter.pragmaticengineer.com/p/the-pulse-quitting-spotify-podcasts) — The paid issue this excerpt comes from; it also covers Kimi K3 and possible US moves against Chinese open models, an AWS billing error, and other industry news. (not read: paywall)
- [The Pragmatic Engineer on YouTube](https://www.youtube.com/@pragmaticengineer) — Where the podcast's video episodes are now published. (not read: failed)
- [The Pragmatic Engineer Podcast on Spotify](https://open.spotify.com/show/2Bho9xCbOQMWMJ7UKmqCzD) — The show page, now audio-only via the RSS feed. (not read: failed)
- [The Pragmatic Engineer Podcast on Substack](https://pragmaticpodcast.com/) — The Substack-hosted home of the podcast. (not read: fetch limit)
- [Podcast RSS feed](https://api.substack.com/feed/podcast/458709.rss) — The master audio feed that Apple Podcasts, Overcast and now Spotify read from. (not read: fetch limit)
- [Complaint about the first outage](https://x.com/GergelyOrosz/status/2057127878517526860) — His post about episode processing stalling on Spotify. (not read: failed)
- [Post during the June Spotify outage](https://x.com/GergelyOrosz/status/2067285989710582271) — His post when Spotify was down for many users. (not read: failed)
- [Spotify content ingestion and podcast video incident report](https://engineering.atspotify.com/2026/7/content-ingestion-and-podcast-video-incident-report) — Spotify's review of 24 June: video transcoding hit maximum capacity during an upload spike, made worse by a batch reprocessing job, costlier episodes and a scheduling bug. Alerts fired at 13:30 UTC but incident response began only at 17:34 UTC; fixes include about 67% more transcoding capacity, the scheduler fix, better capacity alerting, and plans for capacity planning, rate limiting and faster creator notifications.
- [Is AI psychosis just a Meta issue?](https://newsletter.pragmaticengineer.com/i/202307236/7-is-ai-psychosis-just-a-meta-issue) — Earlier Pulse section arguing Meta's rush to build its own model hurt the reliability of its core products, citing an Instagram account-takeover incident after Trust & Safety cuts. (not read: fetch limit)
- [Spotify and Anthropic podcast summary](https://x.com/ClaudeDevs/status/2071671418245492926) — Summary of Spotify's AI-assisted engineering: 4,500 daily deploys, 73% AI-assisted PRs, a judge step lifting codemod PR success from about 25% to 80%. (not read: failed)
- [Suck less](https://www.codesimplicity.com/post/suck-less/) — Max Kanat-Alexander's lesson from Bugzilla: if each release sucks less than the last, users stay and new ones arrive; shipping features without fixing what bothers users exhausts their patience. (not read: fetch limit)

## Packages and tools

- [Spotify for Creators](https://creators.spotify.com/) — Spotify's podcast publishing portal; the subject of the reliability complaints. · area: devops-infra

## Worth learning next

- How to write a blameless incident review with an honest detection timeline (customer report vs alert time) and concrete, owned action items.
- Capacity alerting for batch-plus-realtime pipelines: separate queues or priorities so reprocessing jobs can't starve live work.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-quitting-spotify-podcasts-e37
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fb3c16a1394913)
