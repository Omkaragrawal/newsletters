---
title: "System Design of Parts Compatibility Feature for eCommerce"
source: "Better Engineering"
date: 2026-11-20
topic: system-design
tags: [case-study, data-modeling, postgres, caching]
link: "https://betterengineers.substack.com/p/system-design-of-parts-compatibility"
---

## Summary

A case study designing a "does this part fit my vehicle" feature like those on Amazon or AutoZone, where a persistent vehicle garage drives fit badges and filtering. The email covers requirements, scale numbers and the relational data model for a many-to-many compatibility graph of up to 500M edges; API and performance sections continue on the web.

## Key takeaways

- Scale: up to 10M SKUs, 500K vehicle configurations, 500M compatibility edges; compatibility check under 50 ms p99, fitment changes visible within 15 minutes.
- Degrade gracefully: if the compatibility service is down, show "compatibility unknown" rather than breaking the page.
- Normalize the vehicle taxonomy (make, model, year, configuration) into separate tables sourced from the industry standard; the configuration row is the fitment leaf.
- Store fitment as a pure join table (sku, config) indexed in both directions; never as a JSON column on products.
- Serve the hot path from a denormalized cache or bitmap index instead of querying the join table per page view.
- Guest garages live client-side and merge into the database garage on login; Postgres 15 `UNIQUE NULLS NOT DISTINCT` prevents duplicate configurations with nullable columns.

## Worth learning next

- Bitmap indexes / Redis sets for fast membership checks at large scale.
- Modelling many-to-many relationships with hundreds of millions of rows in Postgres (partitioning, covering indexes).
