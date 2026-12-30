---
title: "2027: The Year You Get Your First AI Security Job. Stop Applying Only for AI Engineer Roles."
source: "AI Engineering Insider"
date: 2026-12-29
topic: security
tags: [ai-security, job-market, roadmap, threat-modeling, prompt-injection, career]
link: "https://aiengineeringinsider.substack.com/p/2027-the-year-you-get-your-first"
gmail_thread: "1a2bf27e6d2422a4"
---

## Summary

A data-backed look at AI security as a career path, with an honest read of where the numbers are weaker than the headlines, and a 30-week, six-stage roadmap (24 topics, 23 labs, then interview practice). It argues the move pays off most for people who already have half the skill set (backend, cloud, AI engineers), since the jobs mostly ask for ordinary security skills applied to LLM apps and agents. It ends with a one-project starter that covers four of the seven most-requested skills.

## Key takeaways

- AI security jobs are mostly about designing controls, not breaking chatbots: in 113 analysed US job ads, only 11 made someone responsible for testing prompt injection while 79 required designing or building controls, and five of the seven top skills (identity and access 81, cloud/platform security 77, secure coding 77, detection and response 70, threat modelling 66) are ordinary security.
- The door is real but small and senior: US AI security engineer postings rose 268% in the first nine months of 2026 while overall security postings fell 26% (pen tester postings fell 46%), yet they were only about 1% of security postings (2,409 of 235,786), and only 13% of leaders in one survey mainly needed entry-level skills.
- Less crowded than AI engineering: about 32.7 applicants per cybersecurity posting vs 51.6 for data and AI, though the author flags that no reliable applicant count exists for AI security roles alone.
- Employers report the gap consistently: 57% of organisations in a Linux Foundation survey have an AI security capability gap, ISC2 respondents named AI the most-needed skill (41%), and six in ten Fortinet respondents struggle to hire security people with AI experience.
- SANS-tracked roles and medians: AI/ML security engineer (856 postings, $140k), AI governance, risk and compliance lead (426, $146k), AI supply-chain security engineer (93, $151k), AI red team specialist (88, $124k).
- Starter project: take one small agent that reads a document and calls one tool, write down what it can read, whose permissions it uses and what it could send out if a document told it to, put an allow-list check outside the model, write a test that tries to break it, and publish it with a one-page threat model.
- Short path for engineers who already build with models: LLM app security and agent security first, then identity, cloud, web and API, logs and detection, and threat modelling (about eight topics, roughly 90 hours of labs).

## Links

- [aiengineeringinsider/cybersecurity-ai-security](https://github.com/aiengineeringinsider/cybersecurity-ai-security) — The free source code and labs that go with the roadmap. (not read: from issue text)
- Cybersecurity Roadmap (book) — The author's full roadmap book; paid subscribers get it free with a coupon. (not read: from issue text; redirect-only link)
- MobiusEngine: applicants per posting in 21 US job fields, December 2026 — Source for the 51.6 vs 32.7 applicants-per-posting comparison. (not read: from issue text; redirect-only link)
- SecurityWeek on the CyberSN Cybersecurity Jobs Report, October 2026 — Source for the 268% rise in AI security engineer postings and the 26% fall in overall security postings. (not read: from issue text; redirect-only link)
- CyberReviewed: posting counts from the CyberSN report — Source for AI security engineer being about 1% of security postings. (not read: from issue text; redirect-only link)
- Linux Foundation: 2026 State of Tech Talent — Survey of 400 hiring and training leaders on AI security and AI/ML skill gaps. (not read: from issue text; redirect-only link)
- ISC2: 2026 Cybersecurity Workforce Study release — Survey of 17,332 security professionals naming AI the most-needed skill. (not read: from issue text; redirect-only link)
- SecurityBrief on the Fortinet 2026 Cybersecurity Skills Gap Report — Six in ten leaders struggle to find security staff with AI experience. (not read: from issue text; redirect-only link)
- CIO on the Fortinet report — Demand is mostly for senior skills, with only 13% citing entry level. (not read: from issue text; redirect-only link)
- SANS Cybersecurity Job Market Tracker, week of September 14, 2026 — Weekly counts of AI-focused security roles with median salaries. (not read: from issue text; redirect-only link)
- MTF Institute: 113 US job ads for AI security work, October 2026 — The hand-picked sample used to count requested skills and duties. (not read: from issue text; redirect-only link)

## Packages and tools

- [Wazuh](https://wazuh.com/) — Open-source SIEM and XDR used in the roadmap's logs and detection lab. · area: security
- [Wireshark](https://www.wireshark.org/) — Network packet analyser used in the traffic-analysis lab. · area: security

## Worth learning next

- Threat modelling an LLM feature in a Node.js backend: what data it reads, whose identity it acts as, and an allow-list for tool calls enforced in code.
- Securing MCP servers and agent tool access: scoped tokens, human approval for risky actions, and audit logging.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/2027-the-year-you-get-your-first
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2bf27e6d2422a4)
