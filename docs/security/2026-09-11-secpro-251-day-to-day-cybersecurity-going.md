---
title: "#251: Where Is Day-to-Day Cybersecurity Going These Days?"
source: "SecPro"
date: 2026-09-11
topic: security
tags: [security-operations, ai-agents, agent-identity, threat-landscape]
link: "https://secpro.substack.com/p/251-where-is-day-to-day-cybersecurity"
gmail_thread: "1a0913886d5a45b9"
---

## Summary

A speculative essay on how a security professional's day has changed from 2016 to 2026 and might change by 2036. In 2016 analysts manually pulled and correlated SIEM, EDR and scanner data; automation (SOAR, EDR, better correlation) then AI now produce summaries, timelines and queries, so the work is shifting from collecting information to judging it, with a new duty of supervising the automation itself.

## Key takeaways

- The valuable skill is moving from doing each analytical step to knowing whether an AI-produced summary, query or remediation plan is right for your environment; a confident but wrong interpretation is dangerous.
- Vulnerability exploitation has overtaken stolen credentials as the top breach entry point (31% of breaches in Verizon's 2026 DBIR), and generative AI supported 15% of observed attack techniques, so attackers got a fast assistant too.
- AI can't correlate data it can't see: 24% of security leaders in the 2026 SANS SOC Survey named lack of enterprise-wide visibility as the biggest obstacle, so telemetry, asset inventories, permissions and logging still come first.
- Treat AI agents as distinct identities with permissions, audit trails and boundaries; "what is this agent allowed to do?" is becoming as routine as "who has access to this AWS account?"
- Business context decides severity: the same technical event on the CEO's account and on a throwaway test account carry very different risk.
- The fundamentals barely moved in ten years (credentials, phishing, vulnerabilities, visibility, misconfiguration); what changed is speed, scale and who or what does the work.

## Links

- [#251: Where Is Day-to-Day Cybersecurity Going These Days?](https://secpro.substack.com/p/251-where-is-day-to-day-cybersecurity) — The essay itself; its further reading (Verizon 2016 and 2026 DBIR, SANS 2017 and 2026 SOC surveys, Google Cloud's 2026 Cybersecurity Forecast, Microsoft Digital Defense Report 2025, WEF Future of Jobs 2025) is only linked through tracking redirects (not read: from issue text).

## Worth learning next

- IAM for AI agents: scoped service identities, least privilege and audit logs for agents that can change infrastructure.
- Centralized logging and asset inventory for your AWS accounts as the base for any automated detection.

## Source

- Issue on the web: https://secpro.substack.com/p/251-where-is-day-to-day-cybersecurity
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0913886d5a45b9)
