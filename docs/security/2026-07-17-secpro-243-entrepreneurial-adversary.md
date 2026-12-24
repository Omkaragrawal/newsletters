---
title: "#243: The Entrepreneurial Adversary"
source: "SecPro"
date: 2026-07-17
topic: security
tags: [threat-modeling, ai-security, social-engineering, identity, cybercrime]
link: "https://secpro.substack.com/p/243-the-entrepreneurial-adversary"
gmail_thread: "19f70d2c9e4098cc"
---

## Summary

An essay prompted by the sentencing of two young people for the 2024 Transport for London (TfL) cyber attack. Its point is that the attackers' age matters less than what it shows: AI compresses the time needed to gain offensive skill, so attack sophistication no longer tells you much about who is behind it. It walks through capability-on-demand, lone actors with outsized reach, cybercrime as an entrepreneurial assembly of services and AI tools, attacks moving to trust and identity, and defenders getting the same boost. It ends by suggesting threat models classify adversaries by how they generate capability, not only by who they are.

## Key takeaways

- AI does not replace attacker expertise, it speeds up getting it: the novice-to-intermediate gap is what shrinks, so don't infer an attacker's background or team size from how sophisticated an attack looks.
- Offence is becoming orchestration: one operator can get help across recon, phishing, scripting, privilege escalation and exfiltration, work that used to be split across specialists.
- Mid-sized organisations, local government, healthcare and education should expect attacks that look like a large group's work from very small teams or single people.
- The main target is shifting to trust (synthetic voices, convincing business mail, fake business identities), so identity verification and process controls matter as much as patching.
- AI favours whoever integrates it into workflows with governance; buying AI security products without changing process gives little.
- Suggested new adversary categories: fully autonomous campaigns, AI-assisted operators, capability-amplified individuals, and coordinated groups running many autonomous tools.

## Links

- [Two sentenced for hacking Transport for London (National Crime Agency)](https://www.nationalcrimeagency.gov.uk/news/two-sentenced-for-hacking-transport-for-london-in-uk-s-biggest-ever-cyber-crime-case) — The NCA's announcement of the sentencing in the TfL case that the essay starts from; found by search because the email link is a redirect. (not read: fetch limit)
- Further redirect links in the essay (AI across offensive operations, criminal marketplaces selling capability, and amplifying the human element) could not be resolved to a clean URL. (not read: fetch limit)

## Worth learning next

- Add "capability-amplified individual" scenarios to your threat model for a fintech backend: account takeover via social engineering of support, and webhook or payment-detail change fraud.
- Identity-centric controls: step-up verification for sensitive changes, out-of-band confirmation, and audit trails.

## Source

- Issue on the web: https://secpro.substack.com/p/243-the-entrepreneurial-adversary
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f70d2c9e4098cc)
