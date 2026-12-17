---
title: "Design Spotify Audio Streaming — Walkthrough"
source: "System Design Roadmap"
date: 2026-12-08
topic: system-design
tags: [system-design-interview, streaming, cdn, audio, case-study]
link: "https://systemdr.systemdrd.com/p/design-spotify-audio-streaming-walkthrough"
gmail_thread: "1a253b4b18206786"
---

## Summary

The free opening of a paid walkthrough on designing Spotify's audio streaming, framed as the differences from a Netflix-style video design. It covers why audio changes the CDN picture, gapless playback, offline downloads with DRM, and quality tiers. The recommendation pipeline (Discover Weekly), which the author calls the interesting interview probe, is behind the paywall.

## Key takeaways

- Audio files are small (3 to 30 MB per track versus gigabytes for video), so popular tracks effectively live in edge cache all the time and cold start is much less of a problem; the hard interview probe shifts to the recommendation pipeline.
- Gapless playback: pre-buffer the next track while the current one plays, and have the API return the next track's CDN URL with the current track's response.
- Offline sync stores an encrypted local file; the key comes from a license server at download time and is kept with the file, so playback decrypts locally with no CDN call.
- Quality tiers (96, 160 and 320 kbps, plus FLAC lossless) are chosen by the client from network conditions and subscription tier.

## Links

- [Design Spotify Audio Streaming — Walkthrough](https://systemdr.systemdrd.com/p/design-spotify-audio-streaming-walkthrough) — The post itself; only the comparison with the Netflix design is free and the rest, including recommendations, is for paid subscribers. (partly read: paywall)

## Worth learning next

- How Discover Weekly-style recommendations are built: collaborative filtering, audio embeddings and weekly batch pipelines.
- Signed CDN URLs and license-server design for DRM-protected downloads.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/design-spotify-audio-streaming-walkthrough
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a253b4b18206786)
