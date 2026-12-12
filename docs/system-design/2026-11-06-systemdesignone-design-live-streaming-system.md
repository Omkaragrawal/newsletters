---
title: "System Design Interview: Design Live Streaming System"
source: "System Design One"
date: 2026-11-06
topic: system-design
tags: [video-streaming, cdn, system-design-interview, capacity-estimation, aws]
link: "https://newsletter.systemdesign.one/p/live-streaming-system-design"
gmail_thread: "1a1b111e851241bb"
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

## Links

- [System Design Interview: Design Live Streaming System](https://newsletter.systemdesign.one/p/live-streaming-system-design) — The guest post itself, which has no outbound content links beyond the guest author's own book and channels; the free part covers requirements and scale, ingestion over RTMP or SRT, transcoding into an ABR ladder, HLS and DASH packaging, DRM, CDN delivery and playback, and the operations section for traffic spikes is for paid subscribers.

## Packages and tools

- [AWS Direct Connect](https://aws.amazon.com/directconnect/) — Dedicated network link from the venue or data centre to AWS for predictable contribution bandwidth. · area: devops-infra
- [Azure ExpressRoute](https://azure.microsoft.com/en-us/products/expressroute/) — Private connectivity into Microsoft Azure, the alternative to Direct Connect. · area: devops-infra
- [AWS Elemental MediaLive](https://aws.amazon.com/medialive/) — Managed real-time live video encoding and transcoding into multiple renditions. · area: devops-infra
- [AWS Elemental MediaConvert](https://aws.amazon.com/mediaconvert/) — File-based video transcoding, contrasted with MediaLive for live streams. · area: devops-infra
- [AWS Elemental MediaPackage](https://aws.amazon.com/mediapackage/) — Packages live video into HLS or DASH and integrates with DRM encryption. · area: devops-infra
- [Amazon S3](https://aws.amazon.com/s3/) — Object storage for original recordings, renditions, segments and manifests. · area: devops-infra
- [Amazon CloudFront](https://aws.amazon.com/cloudfront/) — AWS CDN for caching segments at the edge, including Embedded POPs inside ISP networks. · area: http-networking
- [Cloudflare CDN](https://www.cloudflare.com/application-services/products/cdn/) — Distributed caching and delivery network listed as a CDN option. · area: http-networking
- [Netflix Open Connect](https://openconnect.netflix.com/) — Netflix's own CDN, with caching appliances placed inside ISP networks. · area: http-networking
- [Google Widevine](https://www.widevine.com/) — DRM system for Android and many browsers. · area: security
- [Microsoft PlayReady](https://www.microsoft.com/playready/) — DRM system used across streaming devices, browsers and TVs. · area: security
- [Apple FairPlay Streaming](https://developer.apple.com/streaming/fps/) — DRM for protecting HLS content on Apple devices. · area: security

## Worth learning next

- CloudFront cache policies for HLS: different TTLs for manifests and segments.
- Designing the playback/entitlement API in Node.js that hands out signed manifest URLs.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/live-streaming-system-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1b111e851241bb)
