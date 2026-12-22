---
title: "The Pulse: Firebase’s global outage & poor response"
source: "The Pragmatic Engineer"
date: 2026-10-08
topic: devops-observability
tags: [incidents, postmortems, status-pages, config-changes, sre]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-firebases-global-outage-213"
gmail_thread: "1a11c7dae003af93"
---

## Summary

A free excerpt from The Pulse on the late-September 2026 Firebase outage: a backend cleanup of a stale config flag shipped a malformed payload that made every iOS app using the Firebase SDK with analytics crash on launch for 2 to 6 hours. Gergely walks the timeline from the public GitHub issue, criticises the incident handling (no status page update, a terse closing note) and summarises Google's postmortem four days later, comparing it with the 2020 Facebook SDK crash.

## Key takeaways

- Root cause: a routine cleanup of a legacy flag produced a zero-length/nil flag name, and the iOS SDK didn't validate it. Backend data anomalies should never crash clients; Android's SDK survived the same payload.
- An outside developer found the root cause before Google acknowledged the incident (70 minutes in); internal alerting fired about 20 minutes after rollout, so 50 minutes passed before acknowledgement.
- Rollback took about 2 h 11 min, but clients that had cached the bad response kept crashing for up to four more hours: account for client-side caches in mitigation time.
- Status pages stayed green because they track server-side health only; client-side SDK failures need their own signal on the dashboard.
- Test clients with malformed payloads (empty, nil, wrong types) and fix the crashes they cause; the 2020 Facebook SDK outage was a boolean where a dictionary was expected.
- The outage sat between teams (Analytics changed the flag, the Firebase SDK crashed, the notice appeared on a Google Ads dashboard), a case of shipping the org chart.

## Links

- [The Pulse: Firebase's global outage & poor response](https://newsletter.pragmaticengineer.com/p/the-pulse-firebases-global-outage-213) — The post itself; it links the Firebase iOS SDK GitHub issue, the Firebase status page, the Firebase blog postmortem and the 2020 Facebook SDK issue, all via redirects only. (not read: from issue text)

## Packages and tools

- [Firebase iOS SDK](https://github.com/firebase/firebase-ios-sdk) — The SDK whose missing nil check crashed apps when the analytics config payload changed. · area: observability

## Worth learning next

- Defensive parsing of remote config and feature-flag payloads in Node.js services and clients (schema validation, safe defaults).
- Client-side error rate as an SLI and how to wire it into a status page.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-firebases-global-outage-213
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a11c7dae003af93)
