---
title: "#252: How Security Operations Will Adapt to a Changing Threat Landscape"
source: "SecPro"
date: 2026-09-18
topic: security
tags: [security-operations, detection-engineering, agent-security, incident-response, automation]
link: "https://secpro.substack.com/p/252-how-security-operations-will"
gmail_thread: "1a0b546fe6f8ded7"
---

## Summary

A look at how the security operations centre may change by 2036: less alert processing, more of an adaptive system where people set objectives and boundaries and machines do investigation, testing and routine response. It traces five shifts (detection as software, investigation as a data problem, adaptive playbooks, continuous validation, and agent-operated SOCs), each with open-source tools to explore, and warns that the SOC will have to secure its own agents.

## Key takeaways

- Treat detections like code: version-controlled, tested against known activity, measured with attack simulations and deployed automatically; portable formats like Sigma keep rules vendor-neutral.
- Prefer behavioural, sequence-based detections; AI-assisted attackers change filenames, infrastructure and code too fast for single-indicator rules.
- An AI investigator is only as good as the evidence it can query, so invest in connected, queryable telemetry (endpoint, identity, cloud, network, SaaS) rather than one dashboard.
- Automate low-risk steps such as enrichment and evidence collection fully, but keep human approval for high-impact actions like disabling privileged accounts or isolating critical systems.
- Turn threat hunting into continuous validation: a detection or infrastructure change triggers matching ATT&CK-mapped attack simulations to prove controls still fire.
- Security agents need their own identity, scoped permissions, restricted tools, logged and reviewed actions, and protection against manipulated inputs; a compromised agent holds the same tools defenders rely on.

## Links

- [#252: How Security Operations Will Adapt to a Changing Threat Landscape](https://secpro.substack.com/p/252-how-security-operations-will) — The full issue with tool lists per section; tool links in the email were tracking links, so the tools below link to their project homes. (not read: from issue text)

## Packages and tools

- [Sigma](https://github.com/SigmaHQ/sigma) — Vendor-neutral detection rule format shared across SIEMs. · area: security
- [Hayabusa](https://github.com/Yamato-Security/hayabusa) — Turns Windows event logs into forensic timelines using Sigma rules. · area: security
- [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team) — Small ATT&CK-mapped tests to check whether controls detect attacker behaviour. · area: security
- [MITRE CALDERA](https://github.com/mitre/caldera) — Automated adversary emulation; an MCP plugin lets an LLM plan and run operations with logged tool calls. · area: security
- [Velociraptor](https://github.com/Velocidex/velociraptor) — Endpoint collection and querying at scale. · area: security
- [Timesketch](https://github.com/google/timesketch) — Collaborative forensic timeline analysis. · area: security
- [OpenSearch](https://opensearch.org/) — Search and analytics engine for security data. · area: observability
- [Shuffle](https://github.com/Shuffle/Shuffle) — Security automation workflows connecting tools and services. · area: security
- [TheHive](https://github.com/TheHive-Project/TheHive) — Security incident case management. · area: security
- [Cortex](https://github.com/TheHive-Project/Cortex) — Automated observable analysis that pairs with TheHive. · area: security
- [StackStorm](https://github.com/StackStorm/st2) — Event-driven automation for response playbooks. · area: devops-infra

## Worth learning next

- Detection-as-code pipelines: Sigma rules in Git with CI tests
- Least-privilege identities and audit logs for automation and AI agents
- Mapping your service logs to MITRE ATT&CK techniques

## Source

- Issue on the web: https://secpro.substack.com/p/252-how-security-operations-will
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0b546fe6f8ded7)
