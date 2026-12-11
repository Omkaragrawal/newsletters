---
title: "System Design Interview: Design Live Streaming System"
source: "System Design One"
date: 2026-11-06
topic: system-design
tags: [video-streaming, cdn, system-design-interview, capacity-estimation, aws]
link: "https://newsletter.systemdesign.one/p/live-streaming-system-design"
---

## Summary

A guest walkthrough (by the author of "System Design on AWS") of a live sports streaming platform for 50 million concurrent viewers with 4-30 seconds of end-to-end latency. It follows the video from venue cameras through encoding and contribution transport (RTMP or SRT over a dedicated link), cloud transcoding into an adaptive bitrate ladder, HLS/DASH packaging with DRM, and CDN distribution to the player. The operations section on handling spikes is subscriber-only; the email covers the full pipeline up to playback.

## Key takeaways

- Capacity math: 50M viewers x 5 Mbps = 250 Tbps of egress, which only a CDN with edge caching (CloudFront, Cloudflare, Netflix Open Connect inside ISPs) can serve.
- Contribution: encode at the venue with H.264/H.265, ship over AWS Direct Connect or Azure ExpressRoute. RTMP runs on TCP (head-of-line blocking on loss); SRT runs on UDP with selective retransmission inside a latency window.
- WebSockets lack media features (codecs, timestamps, loss recovery); keep them for chat and reactions, not video.
- HLS splits the stream into 2-4 s segments listed in .m3u8 manifests (a master playlist of renditions, plus a media playlist per rendition); shorter segments lower latency but raise request load. Netflix live uses 2 s segments; LL-HLS adds partial segments.
- Transcoding builds an ABR ladder (resolution and bitrate set separately); players switch renditions at segment boundaries based on throughput and buffer. AWS MediaLive handles live encoding, MediaPackage packaging and DRM (Widevine, PlayReady, FairPlay).
- Cache segments long (they are immutable) and manifests briefly (they change every few seconds).
- An orchestration layer tracks per-rendition readiness so one failed rendition (e.g. 1080p) does not stop the whole stream; store originals and renditions in S3 with a metadata store for replay.

## Worth learning next

- CloudFront cache policies for HLS: different TTLs for manifests and segments.
- Designing the playback/entitlement API in Node.js that hands out signed manifest URLs.
