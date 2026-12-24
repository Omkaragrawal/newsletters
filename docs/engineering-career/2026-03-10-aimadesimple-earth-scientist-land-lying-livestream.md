---
title: "Earth Scientist Tells You How Your Land Is Lying to You [Livestreams]"
source: "Artificial Intelligence Made Simple"
date: 2026-03-10
topic: engineering-career
tags: [startups, data-visualization, product-strategy]
link: "https://www.artificialintelligencemadesimple.com/p/earth-scientist-tells-you-how-your"
gmail_thread: "19cd64513740de28"
---

## Summary

Companion guide to a livestream with earth system scientist Mitch Rawlyk about Landscope, a terrain analysis platform that maps any US location from one-meter LiDAR in seconds, work that used to take weeks of manual GIS processing in QGIS. The discussion is a product-building case study: the people who most need terrain insight (permaculture designers, farmers, land buyers) can't build the data pipeline, so the product's job is closing that access gap. It covers the demo, a consultancy customer, upcoming collaboration and scenario features, and a roadmap from static analysis toward hydrology simulation.

## Key takeaways

- The value gap in data tooling is often access, not interpretation: domain experts know what the data means but can't run the pipeline, so packaging the pipeline is the product.
- A low-resolution map that looks authoritative (30 m public contours) is worse than none, because it raises confidence while accuracy drops; data products should make their resolution limits obvious.
- Frame the product as decision elimination: stacking slope aspect and slope angle ruled a site out in 30 seconds, before money was spent on a visit.
- Remote analysis widened a consultancy's market beyond driving distance and made client conversations easier with colour-coded layers non-experts can read.
- Persistence (saved scenarios, shared projects) turns an exploration tool into a decision tool; the next step is counterfactual simulation (add a swale or pond, rerun the hydrology).

## Links

- [Landscope](https://landscope.earth) — The terrain analysis platform discussed: one-meter LiDAR mapping with slope, aspect, wetness and flow layers. (not read: fetch limit)

## Packages and tools

- [QGIS](https://qgis.org) — Open-source desktop GIS, the manual workflow Landscope replaces. · area: utilities

## Worth learning next

- Look at how a domain-specific data product hides an ETL pipeline (fetch, merge, clip, process) behind one query, and apply the idea to internal data tools.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/earth-scientist-tells-you-how-your
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cd64513740de28)
