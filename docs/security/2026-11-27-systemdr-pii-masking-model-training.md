---
title: "Data Privacy in AI Systems: Designing PII Masking for Model Training"
source: "System Design Interview Roadmap (systemdr)"
date: 2026-11-27
topic: security
tags: [pii, data-privacy, data-pipelines, ai-engineering]
link: "https://systemdr.systemdrd.com/p/data-privacy-in-ai-systems-designing"
gmail_thread: "1a21b2b9d5919016"
---

## Summary

Describes a batch PII-masking pipeline that sits between a raw data lake and training jobs, so text keeps its linguistic value while specific people become unrecoverable. It opens with a failure case where a stock detector missed a third of card numbers (an outdated card-prefix regex, then an NER model labelled the digits as a date that policy allowed), and shows that the overlap-resolution step is where pipelines leak quietly.

## Key takeaways

- Five stages: detect (NER plus pattern recognizers), resolve overlapping candidates, transform, audit with something other than the detector, then gate release to the curated store.
- Transform by type: redact values with no training value, pseudonymize identities with a keyed hash so repeated mentions stay linked, and swap IPs for format-preserving surrogates in a private range.
- "Highest score wins" overlap resolution leaks: a bare number labelled DATE_TIME (keep) beat PHONE_NUMBER (mask). Clustering overlaps and applying the most restrictive policy cut leakage from 3.37% to 0.66% on the demo corpus, at the cost of some over-masking.
- Keep detector patterns current (e.g. Mastercard's 2221-2720 range); every component can work as designed while the whole still leaks.
- Normalize before hashing so different formats of the same phone number or identifier map to one pseudonym.

## Links

- [Data Privacy in AI Systems: Designing PII Masking for Model Training](https://systemdr.systemdrd.com/p/data-privacy-in-ai-systems-designing) — The post itself; its free part has no outbound reference links. It opens with card numbers that slipped past a stock detector, then walks through a five-stage masking pipeline (detect, resolve, transform, audit, gate) and shows how most-restrictive overlap resolution and normalizing before hashing reduce leaks.

## Packages and tools

- [Presidio](https://github.com/microsoft/presidio) — Microsoft's open-source PII detection and anonymization toolkit; its stock credit-card recognizer missed Mastercard 2-series numbers in the demo corpus. · area: security
- [spaCy](https://spacy.io/) — Python NLP library whose NER model Presidio uses; it labelled unclaimed card digits as DATE_TIME, which the policy kept. · area: ai-llm

## Worth learning next

- Microsoft Presidio custom recognizers and policy tables for masking logs and support tickets before sending them to an LLM.
- Keyed hashing (HMAC) for pseudonymization and key rotation trade-offs.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/data-privacy-in-ai-systems-designing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a21b2b9d5919016)
