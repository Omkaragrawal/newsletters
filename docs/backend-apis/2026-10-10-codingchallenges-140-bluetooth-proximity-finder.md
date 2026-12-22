---
title: "Coding Challenge #140 - Bluetooth Proximity Finder"
source: "Coding Challenges"
date: 2026-10-10
topic: backend-apis
tags: [coding-challenge, cli, bluetooth, signal-smoothing]
link: "https://codingchallenges.substack.com/p/coding-challenge-140-bluetooth-proximity"
gmail_thread: "1a124da20dc7bc5f"
---

## Summary

This week's challenge is a command-line Bluetooth Low Energy proximity finder, inspired by a developer who found a lost phone by watching its signal strength with a Claude-written meter. Seven steps build a survey mode ranked by RSSI, calibration into proximity bands, a hunt mode for one device, smoothing and debouncing of noisy readings, parking-sensor audio feedback, a log-distance estimate with honest disclaimers, and graceful handling of missing or unauthorised adapters. It also promotes Kestra's Hacktober event.

## Key takeaways

- RSSI in dBm is a rough guide only (about -45 dBm at arm's length, around -72 dBm across a room) and varies by device and environment, so calibrate per device.
- Keep a live list sorted by signal, refresh about once a second, and evict devices not seen for ~10 seconds so stale entries don't linger.
- In hunt mode, show clearly when the target is lost instead of freezing on stale data, and exit non-zero if it never appears within a startup timeout.
- Smooth with a moving average or EMA over the last few readings, and drop exact repeats within ~200 ms because some stacks return cached values; a verbose raw-vs-counted metric makes the debounce visible.
- The log-distance path loss model gives approximate metres from smoothed RSSI and a path-loss exponent, but one radio gives distance, never bearing.
- Fail with clear, actionable errors when the adapter is off, permission is denied or no BLE adapter exists.

## Links

- [Coding Challenge #140](https://codingchallenges.substack.com/p/coding-challenge-140-bluetooth-proximity) — The challenge itself; the Kestra Hacktober and shared-solutions links are redirects only.

## Packages and tools

- [bleak](https://github.com/hbldh/bleak) — Python BLE scanning library suggested for the challenge. · area: utilities
- [@abandonware/noble](https://www.npmjs.com/package/@abandonware/noble) — Node.js BLE central library suggested for the challenge. · area: utilities
- [tinygo-org/bluetooth](https://github.com/tinygo-org/bluetooth) — Go Bluetooth library suggested for the challenge. · area: utilities
- [Kestra](https://kestra.io/) — Open-source orchestration platform running the Hacktober contribution event mentioned. · area: devops-infra

## Worth learning next

- Exponential moving averages and debouncing for noisy metrics (also useful for alerting on latency).
- Building a polished Node.js CLI with clear error handling and exit codes.

## Source

- Issue on the web: https://codingchallenges.substack.com/p/coding-challenge-140-bluetooth-proximity
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a124da20dc7bc5f)
