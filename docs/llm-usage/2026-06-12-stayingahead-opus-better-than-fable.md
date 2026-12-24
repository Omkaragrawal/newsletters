---
title: "Opus better than Fable?"
source: "Staying Ahead (Vaibhav Sisinty)"
date: 2026-06-12
topic: llm-usage
tags: [claude, anthropic, model-comparison, ai-coding]
link: "https://newsletter.stayingahead.com/p/fable-5-wwdc"
gmail_thread: "19ebbe375b51692f"
---

## Summary

A hands-on comparison of Anthropic's new Claude Fable 5 against Opus on three tasks, after a short pointer to WWDC 2026 coverage. Both models rebuilt a SofaScore page from a screenshot as one HTML file and both one-shotted a playable canvas cave-digging game; Fable won on visual polish and feel, while Opus carried more content and extra features. A third test, a conceptual buffer-overflow explainer, was meant to trigger Fable's hand-off of security questions to Opus 4.8, but the author could not make that guardrail fire, and Opus gave the clearer answer. The verdict: Fable is the better model, but Opus (and Sonnet) is the better value for most work.

## Key takeaways

- Better is not the same as worth it: Opus matched Fable or came a close second on every test at about half the price and half the plan usage, so reserve Fable for very long autonomous runs and huge migrations.
- Screenshot-to-HTML prompts work well when they spell out constraints: one self-contained file, inline CSS and JS, match layout, spacing, colours and component states, and make implied interactivity work.
- For one-shot builds, list every feature and say "don't stub anything"; both models then produced complete, playable games on first load.
- Fable is said to route cyber, biology and chemistry questions to Opus 4.8 with a notice, with Anthropic quoting under 5% of sessions affected; the author never saw it trigger on a harmless security explainer.
- Fable was free only until June 22 2026, then on credits, so test it on your own hard tasks before deciding whether it is worth the higher cost.

## Links

- [WWDC 2026: everything announced on Siri, AI, OS 27, Apple Intelligence and more](https://techcrunch.com/2026/06/09/wwdc-2026-everything-announced-on-siri-ai-os-27-apple-intelligence-and-more/) — TechCrunch's roundup of Apple's WWDC 2026 announcements. (not read: fetch limit)
- [Apple WWDC 2026 live updates](https://www.cnbc.com/2026/06/08/apple-wwdc-2026-live-updates.html) — CNBC's live blog of the keynote. (not read: fetch limit)
- [WWDC 2026 live news updates](https://www.tomsguide.com/news/live/wwdc-2026-live-news-updates) — Tom's Guide's live coverage of the event. (not read: fetch limit)

## Packages and tools

- [Claude](https://claude.ai/) — Anthropic's assistant; this issue compares the Fable 5 and Opus models on UI rebuilds, game builds and explainers · area: ai-llm

## Worth learning next

- Picking a model per task by cost and plan usage rather than benchmark tables
- Writing one-shot build prompts with explicit, testable feature lists

## Source

- Issue on the web: https://newsletter.stayingahead.com/p/fable-5-wwdc
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ebbe375b51692f)
