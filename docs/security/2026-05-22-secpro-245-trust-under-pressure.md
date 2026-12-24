---
title: "#245: Trust Under Pressure"
source: "SecPro"
date: 2026-05-22
topic: security
tags: [phishing, ai-security, prompt-injection, security-culture, authentication]
link: "https://secpro.substack.com/p/245-trust-under-pressure"
gmail_thread: "19e50710ac98b564"
---

## Summary

This SecPro issue argues that AI has broken the everyday assumption that a voice, video or well-written email is genuine. It walks through deepfake and AI-assisted social engineering (including the 2024 Hong Kong case where a finance employee wired about 25 million US dollars after a video call full of fake executives), then presents zero trust as the main architectural answer and extends the same "never trust, always verify" stance to AI systems themselves. The second half is about people: practical, scenario-based security training for non-specialists, a no-blame reporting culture and leadership-owned AI usage policies.

## Key takeaways

- Treat any urgent request for money, password resets, data transfers or secrecy as unverified until it is confirmed on a second, pre-agreed channel; a live video call is no longer proof of identity.
- Zero trust in practice means strong identity checks (MFA, hardware keys), least-privilege access, continuous behaviour monitoring, device posture checks and microsegmentation, so a phished credential does limited damage.
- Apply zero trust to AI components too: validate data sources (against poisoning), restrict what an AI tool can reach, monitor its outputs and access patterns, keep humans on high-stakes decisions and red-team models for prompt injection.
- AI-written phishing removes the old tells (bad grammar, generic wording) and scales personalisation from public data, so training must shift from "spot the typo" to "pause and verify".
- Short, frequent simulations beat annual compliance slides, and a blame-free culture matters because staff who fear punishment hide accidental clicks and delay incident response.
- Attackers iterate on cheap AI tools faster than defenders move through approvals, which is an asymmetry to plan around rather than ignore.

## Worth learning next

- Zero trust building blocks on AWS (IAM least privilege, VPC segmentation, device-aware access)
- Prompt-injection and data-poisoning defences for LLM features you ship
- Out-of-band verification flows for high-risk actions (payment approvals, payout changes) in fintech backends

## Source

- Issue on the web: https://secpro.substack.com/p/245-trust-under-pressure
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e50710ac98b564)
