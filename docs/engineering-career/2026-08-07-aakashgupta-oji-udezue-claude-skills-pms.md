---
title: "3x CPO Oji Udezue on the Essential Claude Skills for PMs"
source: "Product Growth (Aakash Gupta)"
date: 2026-08-07
topic: engineering-career
tags: [ai-pm, product-management, claude-code, agent-skills]
link: "https://www.news.aakashg.com/p/oji-udezue-claude-skills"
gmail_thread: "19fd8ba907f85fdd"
---

## Summary

A podcast episode with Oji Udezue (former CPO at Typeform, Calendly and Parsable, now running ProductMind) on the agent skills product managers should keep in their AI setup. His point is that engineers have sped up with coding agents while PM judgment and orchestration have not, and that almost all public skill repos cover only the code layer, not business or product. He has open-sourced 17 skill files covering problem discovery, deciding what to build, activation, monetisation, direction setting and running the work. Two design ideas stand out: a project-scaffolding skill whose first steps never touch code, and "gates" that let a skill say no.

## Key takeaways

- Build skills with gates that can reject an idea: LLMs rarely say no, so a skill that fails a feature on explicit tests produces more trustworthy output than one that always agrees.
- The "sharp problem test" in vet-a-feature: what do people do today instead (an easy workaround means no problem), how many have it and how often (daily beats monthly even at a tenth of the market), and will anyone pay (look at spend on the workaround).
- A new product must be roughly 3x better than the current workaround or people won't switch.
- Think of a company in three layers (business, product, code); skills only at the code layer leave a gap for PMs.
- The scaffolding skill runs an 11-step workflow: market research doc, product brief and a project-specific CLAUDE.md come before code, then folder structure, tests folder, CI and secrets in .gitignore.
- Skills are portable across tools (the demo ran Claude Code inside the Antigravity VS Code fork); the scarce skill left is judgment, "taste at speed".

## Links

- [Product judgment skills in Claude Code with Oji Udezue](https://www.aakashg.com/product-judgment-skills-in-claude-code-with-oji-udezue/) — Companion page for the episode on the author's site, covering the same skills walkthrough. (not read: fetch limit)
- Oji's open-source skills repo, his book Building Rocketships, ProductMind and the author's earlier pieces on PM OS and what makes a good skill are linked in the email only through tracking redirects, so no clean URL is kept here. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent, used here to run PM skill files · area: ai-llm
- [Google Antigravity](https://antigravity.google/) — VS Code fork IDE the demo ran Claude Code inside · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent, named as another harness for the same skills · area: ai-llm

## Worth learning next

- Write a gated skill for your own work (for example a design-review or "should we build this" skill that can return no).
- Project scaffolding with a CLAUDE.md per repo, CI and secret hygiene from day one.
- Product discovery basics for engineers moving toward PM or lead roles.

## Source

- Issue on the web: https://www.news.aakashg.com/p/oji-udezue-claude-skills
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fd8ba907f85fdd)
