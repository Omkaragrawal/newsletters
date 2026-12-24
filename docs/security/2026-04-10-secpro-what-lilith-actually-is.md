---
title: "What \"Lilith\" actually is"
source: "SecPro"
date: 2026-04-10
topic: security
tags: [malware, detection-engineering, appsec, threat-landscape]
link: "https://secpro.substack.com/p/what-lilith-actually-is"
gmail_thread: "19d7824a1ec316cd"
---

## Summary

A short primer on Lilith, an open-source C++ remote administration tool (RAT) that SecPro readers picked for a tool study. It explains that Lilith is an educational codebase rather than a ready-made framework, what you need before touching it (C++, Windows internals, sockets, an isolated VM lab), why building it from source teaches you how malware is structured, and its classic controller/client command-and-control architecture. The rest is about using it to learn detection: tracing how commands are parsed and executed, watching the process, file, registry and network artefacts it leaves, and turning those into detection rules and EDR tests, while staying within legal, authorised lab use.

## Key takeaways

- A RAT is a controller (operator) plus a client (on the target) talking over a socket; the C2 channel shows up as unusual outbound connections, repeated command patterns and unexpected child processes, which is what defenders hunt for.
- Studying a known, readable RAT in a VM lab is a safe way to learn the artefacts real attackers leave: process creation, file and registry changes and network beacons, which you can turn into detection signatures and baselines.
- Compiling from source rather than running a binary mirrors how analysts rebuild samples, and teaches dependency and build structure along the way.
- Dual-use tools must stay in isolated, authorised environments; running them anywhere else carries legal risk.

## Links

- [Lilith on GitHub](https://github.com/werkamsus/lilith) — The open-source C++ remote administration tool the article walks through. (not read: fetch limit)

## Packages and tools

- [Lilith](https://github.com/werkamsus/lilith) — Open-source C++ RAT for Windows, used here as a learning codebase for C2 mechanics. · area: security

## Worth learning next

- Map the artefacts described here to MITRE ATT&CK command-and-control techniques and write one detection rule for outbound beaconing.
- Learn how egress filtering and network segmentation on AWS (security groups, VPC endpoints) would block a basic C2 channel.

## Source

- Issue on the web: https://secpro.substack.com/p/what-lilith-actually-is
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d7824a1ec316cd)
