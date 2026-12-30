---
title: "How Staff Engineers Estimate Cost in a System Design Interview"
source: "System Design Nuggets"
date: 2026-12-23
topic: system-design
tags: [estimation, capacity-estimation, interview-prep, cloud-cost, aws]
link: "https://designgurus.substack.com/p/how-staff-engineers-estimate-cost"
gmail_thread: "1a2a1c3a449efd1e"
---

## Summary

A guide to answering "what would this cost to run?" in a system design interview. It argues the point of a cost estimate is not an accurate bill but finding which part of the design deserves attention, and gives a five-step method that takes about ninety seconds: turn traffic into monthly volumes, multiply by a rounded price, rank the lines, compute a unit cost, then change the design because of the biggest line. It lists a small set of rounded AWS prices and ratios and starts a worked example for a 10-million-DAU photo-sharing app. The email stops at the first line of the worked example; the post goes on to growth, engineering time, AI features and interview timing.

## Key takeaways

- A cost estimate only counts if it changes the design: pick the biggest line, change one decision (image size, caching, storage tier) and state the new number; otherwise it is just arithmetic.
- Three conversions cover most of the maths: 1 request/s is about 2.6 million requests a month, 1 MB/s is about 2.6 TB a month, and $1/hour is about $730 a month.
- Use one rounded price per resource, aim to be right within a factor of two, and say the assumption out loud so the interviewer can correct one input without rejecting the whole answer.
- Rank the lines: in most systems one or two lines (often CDN delivery for media apps) make up most of the bill, so everything else can wait.
- Turn the total into a unit cost (per daily user, order or 1,000 views) and compare it with what that unit earns; a monthly total alone can't be judged.
- Ratios outlast prices: sending a GB to the internet once costs about as much as storing it for four months, a small write costs about five times a read, and ingesting a GB of logs costs more than storing a GB of photos for a year, which is why logging dominates so many bills.
- In the example a staff-level answer is "about $150,000 a month, 60% of it photo delivery, and storage is the line to watch because it grows even if users stop growing".

## Links

- [How Staff Engineers Estimate Cost in a System Design Interview](https://designgurus.substack.com/p/how-staff-engineers-estimate-cost) — The post itself; beyond the email it finishes the photo-app worked example line by line and covers how cost scales with growth, the cost of engineering time, AI features and what to say when in a 45-minute interview. (not read: from issue text)
- How Staff Engineers Answer System Design Questions Differently — Earlier post on how staff-level answers differ from senior ones in timing and in tying numbers to decisions. (not read: from issue text; redirect-only link)
- Amazon S3 pricing — AWS list prices for object storage, one of the four price pages the post says to check before an interview. (not read: from issue text; redirect-only link)
- Amazon CloudFront pricing — CDN data-transfer prices, the usual largest line for a media app. (not read: from issue text; redirect-only link)
- Amazon DynamoDB pricing — Per-request read and write prices, the source of the write-costs-five-times-a-read ratio. (not read: from issue text; redirect-only link)
- Amazon CloudWatch pricing — Log ingestion and storage prices, behind the point that logs are surprisingly expensive. (not read: from issue text; redirect-only link)

## Packages and tools

- [Amazon S3](https://aws.amazon.com/s3/) — Object storage; priced per GB-month, the line that grows every month. · area: devops-infra
- [Amazon CloudFront](https://aws.amazon.com/cloudfront/) — CDN priced per GB delivered; the dominant cost for photo delivery. · area: devops-infra
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — Key-value database priced per read and write request. · area: databases-orms
- [Amazon CloudWatch](https://aws.amazon.com/cloudwatch/) — Monitoring and logs; log ingestion is priced per GB. · area: observability

## Worth learning next

- Price one of your own past AWS systems (for example a webhook pipeline with CloudWatch logs) with this five-step method and see which line dominates.
- AWS data-transfer pricing (egress, cross-AZ, NAT gateway), the lines that most often surprise teams.
- Log volume control: sampling, log levels and retention tiers, since log ingestion often costs more than storage.

## Source

- Issue on the web: https://designgurus.substack.com/p/how-staff-engineers-estimate-cost
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a1c3a449efd1e)
