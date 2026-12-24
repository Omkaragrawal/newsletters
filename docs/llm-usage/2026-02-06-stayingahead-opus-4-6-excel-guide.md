---
title: "[guide] opus 4.6 does excel"
source: "Staying Ahead"
date: 2026-02-06
topic: llm-usage
tags: [claude, spreadsheets, ai-tools, office-automation, workflows]
link: "https://www.stayingahead.com/p/ops-4-6-x-excel"
gmail_thread: "19c32db1b22d6179"
---

## Summary

A hands-on test of Anthropic's Claude add-in for Excel, running on Claude Opus 4.6, on a typical finance task: build a Q1 actuals-vs-budget dashboard, reforecast the year and add a DCF valuation. The author walks through setup, the prompts used, what Claude produced at each step and how long it took (15, 28 and 12 minutes against roughly a day by hand). It ends with the argument that skill in a tool matters less once the assistant works inside it, and that the job shifts to directing and auditing. A short news and tools roundup and two ads come first; the ads are left out.

## Key takeaways

- Check that generated spreadsheets use formulas, not pasted values: here the dashboard and the DCF were built from cell references (for example `=January!B4+January!B5+January!B6`), so changing a source number updated everything, and the add-in reported all 49 valuation cells as formula-driven.
- Context carries across prompts in one session: the reforecast's "why we changed it" notes reused deal names and a bonus found in memo fields during the first step, without re-prompting.
- It applied domain conventions it was not told about, such as flipping the colour logic so cost increases show red, and it avoided overwriting existing cells.
- Setup gotchas: it needs a paid Claude plan, the add-in needs "Accept All Edits" mode to read data, and sign-in opens in the default browser, so copy the link if that's the wrong one.
- The value moves from building models by hand to asking precise questions and auditing output; domain knowledge (what a balance sheet is, what a sensible discount rate is) is still needed to judge the result.

## Links

### News
- [CNBC: Super Bowl AI ad fight between Altman and Anthropic](https://www.cnbc.com/2026/02/05/super-bowl-ai-ad-altman-anthropic-open-ai.html) — Coverage of the public spat between OpenAI and Anthropic over Super Bowl advertising. (not read: fetch limit)
- [TechCrunch: Google's Gemini app passes 750M monthly active users](https://techcrunch.com/2026/02/04/googles-gemini-app-has-surpassed-750m-monthly-active-users/) — Google reports the Gemini app has more than 750 million monthly users. (not read: fetch limit)
- [Microsoft unveils a method to detect sleeper-agent backdoors](https://www.artificialintelligence-news.com/news/microsoft-unveils-method-detect-sleeper-agent-backdoors/) — Microsoft research on spotting models trained to behave badly only when a hidden trigger appears. (not read: fetch limit)

### Guide
- [Claude Opus 4.6 for finance (Claude blog)](https://claude.com/blog/opus-4-6-finance) — Anthropic's post on Opus 4.6 for financial work, which the walkthrough's screenshots link to. (not read: fetch limit)

## Packages and tools

- [Claude for Excel](https://claude.com/blog/opus-4-6-finance) — Anthropic's Excel add-in that reads workbook data and edits sheets in place, running on Opus 4.6. · area: ai-llm
- [Caretta](https://www.caretta.so/) — Live-call assistant that surfaces answers to prospects' technical questions for sales reps, learned from company docs. · area: ai-llm
- [EigenPal](https://www.eigenpal.com/) — Document data extraction for invoices, contracts, KYC files and forms, including messy scans and handwriting, with on-premise options. · area: ai-llm
- [Maywood](https://maywoodai.com/) — AI automation for investment-banking deal decks, diligence and research. · area: ai-llm

## Worth learning next

- How to review AI-generated spreadsheets and reports: trace formulas back to sources, spot hardcoded values and recompute one figure by hand.
- Document extraction pipelines (OCR plus LLM plus validation) for KYC and invoice data, close to fintech backend work.

## Source

- Issue on the web: https://www.stayingahead.com/p/ops-4-6-x-excel
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c32db1b22d6179)
