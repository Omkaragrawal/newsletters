---
title: "Your Data Has An Afterlife"
source: "Ghostery Privacy Digest"
date: 2026-08-30
topic: security
tags: [privacy, data-privacy, browser-fingerprinting, encryption, ai-training-data]
link: ""
gmail_thread: "1a05345ecad22450"
---

## Summary

Ghostery's Privacy Digest 18/26, a short roundup on how data outlives its purpose. Google is paying $10 million for the data of collapsed Spirit Airlines (emails, Teams records, transactions and employee records back to 1986) to improve its AI, promising to strip personal information first. Twitch turned on AI training on creators' content by default with an opt-out; Meta agreed to about $18 billion of settlements over children's social media addiction that leave personalised ads intact; AliExpress was caught fingerprinting browsers with inaudible audio and a dozen other signals; and Ring's new default encryption deletes its copy of video keys within 24 hours. The digest ends with Ghostery's own guide to blocking Prime Video ads in the browser and a request for reviews, which is left out.

## Key takeaways

- Data collected for ordinary operations can become an AI-training asset after the business dies: a bankruptcy auction sold about 100 million emails and 500 million Teams records, so retention limits and deletion policies matter for every system you build.
- Default settings decide consent in practice: Twitch enabled AI training by default and an executive conceded that opt-in would draw few participants; more than 16,000 creators objected.
- Tracking without cookies is routine: AudioContext fingerprinting exploits how devices process sound, and even with browser defences blunting it, sites still combine graphics, hardware, screen and input-event signals.
- A middle ground between full end-to-end encryption and provider-held keys is possible: keep keys briefly so cloud and AI features work, then delete them so the provider can't hand footage over later.
- The Meta settlement imposes teen time limits and overnight restrictions, but states also alleged children's data was collected without parental consent and used to train generative AI.

## Links

- [Google aims to boost AI with purchase of Spirit Airlines data (Bloomberg Law)](https://news.bloomberglaw.com/privacy-and-data-security/google-aims-to-boost-ai-with-purchase-of-spirit-airlines-data) — The $10 million purchase of Spirit's data trove for AI training, with personal data to be removed. (not read: paywall)
- [Amazon will train on Twitch streamers' content by default unless they opt out](https://techcrunch.com/2026/08/12/amazon-will-train-on-twitch-streamers-content-by-default-unless-they-opt-out/) — Coverage of the default-on AI training setting; the digest cited WIRED's report, whose exact address could not be resolved. (not read: fetch limit)
- [Meta reaches $18 billion of settlements over children's social media addiction](https://www.thestar.com.my/tech/tech-news/2026/08/26/meta-reaches-18-billion-of-settlements-over-children039s-social-media-addiction) — Syndicated Reuters report on the settlements, teen limits and a separate $459 million Cambridge Analytica payment. (not read: fetch limit)
- [AliExpress caught using silent audio to fingerprint visitors' browsers](https://www.malwarebytes.com/blog/privacy/2026/08/aliexpress-caught-using-silent-audio-to-fingerprint-visitors-browsers) — The audio fingerprinting technique and the other signals collected; the digest cited Ars Technica. (not read: fetch limit)
- [Ring's new encryption limits what it can give police](https://www.techspot.com/news/113636-ring-new-encryption-limits-what-can-give-police.html) — Ring's default scheme that discards its keys within 24 hours; the digest cited The Verge. (not read: fetch limit)
- [Ring end-to-end encryption whitepaper](https://assets.aboutamazon.com/e8/64/d5c572c74f11b5e55bcb93b63bd8/ring-ae-e2ee-whitepaper-august-26-2026.pdf) — Ring's technical description of the new encryption design. (not read: fetch limit)
- [How to block ads on Amazon Prime Video (Ghostery)](https://www.ghostery.com/blog/how-to-block-ads-on-amazon-prime) — Using the browser extension to block Prime Video ad and tracking requests; it doesn't cover TV apps. (not read: fetch limit)

## Packages and tools

- [Ghostery](https://github.com/ghostery/ghostery-extension) — Open-source browser extension that blocks ads and trackers. · area: security

## Worth learning next

- Write a data-retention policy for one of your services: what is deleted when, and what happens to the data if the service is shut down or sold.
- Learn the browser fingerprinting surface (AudioContext, canvas, WebGL, screen, input events) and how anti-fraud systems use the same signals legitimately.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a05345ecad22450)
