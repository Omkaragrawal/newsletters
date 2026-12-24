---
title: "From Data Brokers to Baby Surveillance"
source: "Ghostery Privacy Digest"
date: 2026-08-16
topic: security
tags: [privacy, data-privacy, surveillance, compliance, adversarial-ml]
link: ""
gmail_thread: "1a00afda25c54c07"
---

## Summary

Ghostery's Privacy Digest 17/26 rounds up five privacy stories: California's first fine against a data broker under both its privacy law and the Delete Act, the 1 August start of mandatory processing for the state's DROP deletion platform, AI-powered baby monitors that want to track children for years, an adversarial "noRecognition" pattern that stops some camera detection models from spotting people, cars or plates, and DuckDuckGo's camera-free "anti-AI" sunglasses selling out. A request to review Ghostery is left out. The email only has tracking links; article URLs were found by title, and the web fetch budget had run out, so bullets are from the digest's text.

## Key takeaways

- Data minimisation applies to opt-out flows too: LocateSmarter was fined $116,490 for demanding the last four digits of a Social Security number before honouring opt-outs, when it already held enough data to identify people; asking for extra sensitive data to exercise a right is treated as discouraging it.
- California's DROP lets residents send one deletion request to hundreds of registered brokers; since 1 August 2026 brokers must poll it at least every 45 days, process and report each request, stop deleted data from reappearing, and treat unverifiable requests as opt-outs, at $200 per request per day for violations.
- Detection models are attackable in the physical world: a pattern found through 31 million tests fooled 11 open-source detection algorithms used in common surveillance systems, while the camera still records footage.
- Long-lived collection of data from people who can't consent (children's speech, motor skills, coughs) is a design risk even when the vendor promises not to sell it, because future uses are unknown.

## Links

- [California Fines Data Broker for First Time Under Privacy Law (Bloomberg Law)](https://news.bloomberglaw.com/us-law-week/california-fines-data-broker-for-first-time-under-privacy-law) — Report on the $116,490 penalty against LocateSmarter for making opt-outs needlessly hard. (not read: paywall)
- [CalPrivacy brings first action against a data broker under both the CCPA and Delete Act (CalPrivacy)](https://privacy.ca.gov/2026/08/calprivacy-brings-first-action-against-a-data-broker-under-both-the-ccpa-and-delete-act/) — The regulator's own announcement of the same enforcement action. (not read: fetch limit)
- [DROP for data brokers (CalPrivacy)](https://privacy.ca.gov/drop-for-data-brokers/) — Official guidance for brokers on the Delete Request and Opt-Out Platform; the digest's source was an Alston & Bird privacy blog post whose exact URL could not be resolved. (not read: fetch limit)
- Aw, It's Baby's First A.I. Surveillance System (The New York Times) — On Nanit's plans to analyse children's speech, motor skills and coughs with AI, possibly into early adolescence, and the consent questions that raises. (not read: failed)
- [This 'adversarial' pattern can prevent surveillance cameras from detecting you (TechCrunch)](https://techcrunch.com/2026/08/09/this-adversarial-pattern-can-prevent-surveillance-cameras-from-detecting-you/) — The noRecognition pattern passed its first public real-world test against detectors for people, vehicles, faces and licence plates. (not read: fetch limit)
- Those Anti-AI, Dumb Sunglasses Were a Smart Move: They Sold Out (CNET) — DuckDuckGo and Knockaround's $35 sunglasses with no camera, microphone or connectivity sold out, with another batch planned. (not read: failed)

## Packages and tools

- [Ghostery](https://github.com/ghostery/ghostery-extension) — Tracker- and ad-blocking browser extension from the digest's publisher. · area: security

## Worth learning next

- Designing GDPR/DPDP-style data subject request flows (export, delete, opt-out) without asking for more personal data than you hold.
- Deletion that sticks: tombstones or suppression lists so re-ingested data doesn't reappear after a delete.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a00afda25c54c07)
