---
title: "Data Privacy in AI Systems: Designing PII Masking for Model Training"
source: "System Design Interview Roadmap (systemdr)"
date: 2026-11-27
topic: security
tags: [pii, data-privacy, data-pipelines, ai-engineering]
link: "https://systemdr.systemdrd.com/p/data-privacy-in-ai-systems-designing"
---

## Summary

Describes a batch PII-masking pipeline that sits between a raw data lake and training jobs, so text keeps its linguistic value while specific people become unrecoverable. It opens with a failure case where a stock detector missed a third of card numbers (an outdated card-prefix regex, then an NER model labelled the digits as a date that policy allowed), and shows that the overlap-resolution step is where pipelines leak quietly.

## Key takeaways

- Five stages: detect (NER plus pattern recognizers), resolve overlapping candidates, transform, audit with something other than the detector, then gate release to the curated store.
- Transform by type: redact values with no training value, pseudonymize identities with a keyed hash so repeated mentions stay linked, and swap IPs for format-preserving surrogates in a private range.
- "Highest score wins" overlap resolution leaks: a bare number labelled DATE_TIME (keep) beat PHONE_NUMBER (mask). Clustering overlaps and applying the most restrictive policy cut leakage from 3.37% to 0.66% on the demo corpus, at the cost of some over-masking.
- Keep detector patterns current (e.g. Mastercard's 2221-2720 range); every component can work as designed while the whole still leaks.
- Normalize before hashing so different formats of the same phone number or identifier map to one pseudonym.

## Worth learning next

- Microsoft Presidio custom recognizers and policy tables for masking logs and support tickets before sending them to an LLM.
- Keyed hashing (HMAC) for pseudonymization and key rotation trade-offs.
