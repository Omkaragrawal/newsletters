---
title: "freelancers, read this"
source: "Staying Ahead"
date: 2026-06-02
topic: llm-usage
tags: [ai-tools, google, marketing, freelancing, agent-security]
link: "https://newsletter.stayingahead.com/p/fire-the-agency"
gmail_thread: "19e888c8ca3cb348"
---

## Summary

A walkthrough of Google Labs' free Pomelli marketing tool. Given a website (or, with no site, a few product photos and a description), it extracts the brand's colours, fonts, voice and products into a "Business DNA" profile, then drafts campaigns and poster creatives, AI model try-on product shoots, a downloadable brand book and a landing page. The intro notes that the Bun port from Zig to Rust was done with hundreds of parallel agents, the pattern Anthropic shipped as Dynamic Workflows, and a news strip links an Anthropic IPO filing, an Instagram takeover through Meta's AI support bot and a Siri redesign. The close argues that once assets are free, freelancers sell judgment, not production.

## Key takeaways

- Attackers hijacked Instagram accounts by asking Meta's AI support assistant to add an attacker email, then using the code and reset button it offered; support bots with account-changing powers need the same identity checks as humans.
- Bun's move from Zig to Rust (about 960,000 lines in six days with 99.8% of tests passing) was run as a written spec plus hundreds of parallel agents, with two more agents arguing against every file before commit.
- Pomelli builds a brand profile from a site or from images alone, and deleting off-brand assets in its library trains it to avoid them later.
- When asset production becomes free, the paid value shifts to choosing among options, cutting, reading what the client won't say and owning the result.

## Links

- [Anthropic IPO S-1 prospectus (CNBC)](https://www.cnbc.com/2026/06/01/anthropic-ipo-s1-prospectus.html) — News item on Anthropic's IPO filing. (not read: failed)
- [Hackers hijacked Instagram accounts by tricking Meta's AI support chatbot](https://techcrunch.com/2026/06/01/hackers-hijacked-instagram-accounts-by-tricking-meta-ai-support-chatbot-into-granting-access/) — Using a VPN to look local, attackers had the Meta AI Support Assistant add their email, then used the code it sent and its Reset Password button to take over accounts.
- [Apple's Siri overhaul (Engadget newsletter)](https://www.engadget.com/2183477/engadget-newsletter-apples-dramatic-siri-overhaul-is-coming-and-it-might-look-like-this/) — Engadget's preview of how Apple's redesigned Siri might look. (not read: fetch limit)
- [Pomelli](https://labs.google.com/pomelli/about/) — Google Labs' page for the tool, which it pitches as a way to generate on-brand content for businesses.

## Packages and tools

- [Pomelli](https://labs.google/pomelli/) — Free Google Labs and DeepMind tool that turns a website or photos into a brand profile, campaigns, product shoots, a brand book and a landing page · area: ai-llm
- [Bun](https://bun.sh/) — JavaScript runtime ported from Zig to Rust with parallel agents · area: runtime

## Worth learning next

- Spec-first, parallel-agent migrations with adversarial reviewers
- Identity verification rules for AI support agents that can change accounts

## Source

- Issue on the web: https://newsletter.stayingahead.com/p/fire-the-agency
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e888c8ca3cb348)
