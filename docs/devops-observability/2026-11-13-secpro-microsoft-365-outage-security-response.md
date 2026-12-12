---
title: "The Microsoft Out(r)age Bumper Issue"
source: "_secpro (Packt)"
date: 2026-11-13
topic: devops-observability
tags: [incident-response, outages, saas-dependency, security-operations, business-continuity]
link: "https://secpro.substack.com/p/the-microsoft-outrage-bumper-issue"
gmail_thread: "1a1d5dc4dc4447d9"
---

## Summary

A detailed account of a major Microsoft 365 / Exchange Online outage (12 to 13 November 2026) and what security and operations teams should do when a core SaaS provider fails. It reconstructs the incident from Microsoft's advisories and external monitoring (servers failing health checks, load concentrating on survivors, an overloaded secure-connection process, a network config rollback and an auth/routing patch), maps the uneven impact on mail, Teams, SharePoint, Defender and Purview, and gives a practical playbook for incident command, control verification and recovery reconciliation.

## Key takeaways

- Classic cascading pattern: servers failing health checks shift traffic to the rest, recovered servers fall over again when traffic returns, so recovery needed traffic restriction, staged reintroduction and rebuilt servers.
- Measure impact per business task (can we receive and act on this message?) rather than per service; downstream connectors and "fallback" vendors that read the same upstream mailbox fail too.
- Extending mail timeouts to 48 hours keeps delayed messages alive, but OTPs and deadline-bound requests lose value far sooner; count work completed on time, late and unresolved.
- Security controls degrade partially (link rewriting, quarantine, message trace, XDR portals, compliance status); verify end to end (event generated, ingested, visible, actioned) and use independent logs while timestamps of event vs ingestion diverge.
- Run incident command off the affected platform: an independent bridge, published fallback channels, offline contact lists, and verification of payment-detail changes by a known phone number (outage-themed phishing is a known pattern).
- Keep MFA and Conditional Access on; use break-glass admin accounts only for their purpose with logging; time-box any policy exception, then reconcile queues and resubmissions before replaying jobs.

## Links

### Incident records and technical reporting
- [Microsoft incident advisories (PennO365 extract)](https://mailservices.isc.upenn.edu/computing/email/penno365/alerts/ms-incidents.html?q=EX1550543) — The University of Pennsylvania's public copy of Microsoft's admin-centre incident reports, including EX1550543 for Exchange Online on 12 to 13 November. It now shows the post-incident report, which blames a latent bug triggered by traffic shifts during network maintenance that exhausted server capacity.
- [BleepingComputer: Massive Microsoft 365 outage disrupts Outlook, Teams, Copilot worldwide](https://www.bleepingcomputer.com/news/microsoft/massive-microsoft-365-outage-disrupts-outlook-teams-copilot-worldwide/) — Report on the worldwide connectivity failures across Outlook, Teams and Copilot, with Microsoft first blaming servers that dropped offline and later an issue from an earlier network capacity upgrade, which it said was not cyber or AI related.
- [ThousandEyes: Microsoft 365 outage analysis](https://www.thousandeyes.com/blog/microsoft-365-outage-analysis-november-12-2026) — Outside-in analysis of the Outlook outage from about 17:30 UTC on 12 November to about 14:00 UTC the next day, when servers stopped accepting new connections. It draws lessons on shared dependencies and long partial outages.
- [SecurityWeek: Microsoft 365 outage disrupts Outlook, Exchange Online and Teams](https://www.securityweek.com/microsoft-365-outage-disrupts-outlook-exchange-online-and-teams/) — Covers the 12-13 November 2026 Microsoft 365 outage that hit Exchange Online, Teams and SharePoint across regions; Microsoft blamed unavailable servers and an overwhelmed secure-connection process, rolled back a network change, and said it saw no sign of malicious activity.
### Mainstream coverage and customer impact
- [The Guardian: Microsoft outage live updates](https://www.theguardian.com/technology/live/2026/nov/13/microsoft-outage-down-today-live-update-outlook-teams-365-when-fixed-latest-status-cause-news) — Live coverage of Friday's recovery, UK public services switching channels and a government scam warning in Victoria. (summary from the article)
- [AP: Initial outage coverage](https://apnews.com/article/6376045281feb430c0b923e3a4b251c2) — Reports roughly 130,000 Outlook problem reports on Downdetector and effects on airlines and the Philippines' Supreme Court. (summary from the article)
- [Downdetector methodology](https://downdetector.co.uk/methodology/) — Explains how user reports are compared against a historical baseline to produce an outage signal, which matters when reading the wire figures. (not read: failed)
- [Reuters: Microsoft 365 and Outlook down for thousands of US users](https://www.reuters.com/technology/microsoft-365-outlook-down-thousands-us-users-downdetector-shows-2026-11-12/) — Tracks business and government disruption, including Taiwan's financial sector and delayed business mail in Europe. (summary from the article)
- [Reuters: Euronext asks listed companies to phone after Outlook outage](https://www.reuters.com/business/euronext-asks-listed-companies-phone-after-outlook-outage-2026-11-13/) — The exchange operator told issuers to call about urgent matters while its corporate actions and listing teams could not receive email. (summary from the article)
- [Leeds Teaching Hospitals service notice](https://www.leedsth.nhs.uk/news/appointments-continuing-as-normal-microsoft-service-disruption/) — Leeds Teaching Hospitals' 13 November 2026 notice that its clinical systems were unaffected by the Microsoft outage, so appointments went ahead, with a later update that email had largely recovered.
- [OpenAI status: connector incident](https://status.openai.com/incidents/9gn0ywf2) — OpenAI's incident record for errors with new Microsoft 365 connector connections and tools in ChatGPT on 12 November 2026, recovering the next day and marked resolved on 13 November.
### Security reporting and recovery guidance
- [Microsoft Learn: Safe Links in Defender for Office 365](https://learn.microsoft.com/en-us/defender-office-365/safe-links-about) — Explains how Safe Links rewrites URLs and checks them at click time in mail, Teams and Office apps, plus policy options and the warning pages users see.
- [Computerworld: Microsoft struggles to get M365 services back online](https://www.computerworld.com/article/4248253/microsoft-struggles-to-get-m365-services-back-online-after-widespread-outage-2.html) — Follows the outage from its start at 16:17 UTC on 12 November as an Exchange Online failure spread to Teams, SharePoint, Copilot and Defender's Safe Links, notes Microsoft's early fixes were not working, and raises the risk of relying on a single cloud provider.
- [NCSC: Major IT outage statement](https://www.ncsc.gov.uk/news/major-it-outage) — The UK NCSC's 19 July 2024 statement on the CrowdStrike-linked outage: it was not a cyber attack, organisations should follow vendor fixes and keep patching, and people should watch for a rise in phishing that exploits the disruption.
- [FBI: Business email compromise](https://www.fbi.gov/how-we-can-help-you/common-frauds-and-scams/business-email-compromise) — The FBI's explainer on business email compromise, where criminals pose as trusted senders using lookalike addresses or hacked accounts to request payments, with advice to confirm changed payment details by phone with a known contact and to turn on multi-factor sign-in.
- [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) — NIST's April 2025 incident-response guidance, written as a CSF 2.0 community profile covering preparation, detection, response and recovery.
- [Microsoft Learn: Exchange Online message trace](https://learn.microsoft.com/en-us/exchange/monitoring/trace-an-email-message/message-trace-modern-eac) — How admins use message trace in the Exchange admin center to see whether mail was received, deferred, rejected or delivered over the past 90 days, which reports to download, and the Get-MessageTraceV2 PowerShell alternative.
- [Microsoft Learn: Defender XDR streaming API](https://learn.microsoft.com/en-us/defender-xdr/streaming-api) — Explains how to stream Defender XDR advanced-hunting events to Azure Event Hubs for processing or to an Azure storage account for long-term retention, with links to setup guides and the supported event types.
- [Microsoft Learn: Emergency access accounts in Entra ID](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access) — How to set up at least two cloud-only break-glass admin accounts with phishing-resistant authentication, exclude them from blocking Conditional Access, store credentials safely, alert on their use and test them at least every 90 days.
- [EDPB Guidelines 9/2022 on personal data breach notification](https://www.edpb.europa.eu/documents/guideline/guidelines-92022-on-personal-data-breach-notification-under-gdpr_en) — The EDPB's page for its final Guidelines 9/2022 (version 2.0, April 2023) on notifying personal data breaches under GDPR, with the full text in many languages, a short at-a-glance guide and links to worked breach examples.

## Packages and tools

- [Microsoft Defender for Office 365](https://learn.microsoft.com/en-us/defender-office-365/safe-links-about) — Mail security suite whose Safe Links, Safe Attachments, quarantine and Threat Explorer features were degraded during the outage. · area: security
- [Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/streaming-api) — Extended detection and response portal; some pages failed to load, and its streaming API can export events elsewhere. · area: security
- [Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access) — Identity platform behind sign-in, Conditional Access and emergency access accounts. · area: security
- [Microsoft Purview](https://learn.microsoft.com/en-us/purview/) — Compliance suite whose DLP, labelling, audit search and eDiscovery were affected. · area: security
- [Microsoft Intune](https://learn.microsoft.com/en-us/intune/) — Device management service with intermittent enrolment, check-in and compliance impact. · area: devops-infra
- [Cisco ThousandEyes](https://www.thousandeyes.com/) — Internet and application monitoring that gave the independent view of connection failures and packet loss. · area: observability
- [Azure Event Hubs](https://learn.microsoft.com/en-us/azure/event-hubs/) — Event streaming service named as a destination for Defender XDR event streaming. · area: messaging-queues

## Worth learning next

- Designing backend services that degrade gracefully when an upstream SaaS (email, auth, payments) is down.
- Running game days for third-party dependency failure, including alerting paths that don't rely on the failed vendor.

## Source

- Issue on the web: https://secpro.substack.com/p/the-microsoft-outrage-bumper-issue
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1d5dc4dc4447d9)
