---
title: "How FIFA Flunked Web Security 101 During the World Cup"
source: "Last Week in Plain English"
date: 2026-07-07
topic: security
tags: [authorization, appsec, privacy, llm-evals, mcp, context-window]
link: "https://ipenewsletter.substack.com/p/how-fifa-flunked-web-security-101"
gmail_thread: "19f3beb34f1c53ae"
---

## Summary

A weekly roundup built around three failures that outsiders exposed. FIFA's internal football data platform enforced access only in its Angular frontend, so a self-registered agent account could reach live World Cup stream controls and match data; HackerRank's open-sourced AI résumé screener gave the same résumé scores from 66 to 99; and Apple's Hide My Email could reveal the real address behind an alias, with two claimed fixes that didn't work. It also runs an "AI Trust Audit" of which JavaScript forms library each assistant recommends, and short items on MCP token bloat, post-quantum crypto in Python, llms.txt, Brave containers, DeepSeek's speculative-decoding code and Alibaba banning Claude Code.

## Key takeaways

- The frontend is not a security boundary: FIFA's app hid pages when the JWT carried a NO_ROLES marker, but the backend APIs checked nothing, exposing RTMP stream keys in plain text plus start/stop and match-data write access. Put authorization next to the resource on every API call.
- One stream key shared across all camera angles and sent in the URL meant an attacker could not only stop a feed but push their own video into the live broadcast; scope secrets per resource and keep them out of URLs.
- Publish a security.txt and a working security contact: the researcher only got the bug fixed after calling a vendor's support line, CISA and the FBI.
- LLM scoring of subjective criteria is not deterministic: at temperature 0.1 the same résumé swung 66 to 99, and at an 85 cutoff it would be rejected about 65% of the time. Lookup-style checks were stable; open-ended "judge the projects" prompts were noise, and a two-line rubric scored everyone 25/25.
- Re-verify vendor "fixed" claims yourself: Apple twice marked the Hide My Email flaw fixed while the original steps still reproduced it.
- MCP servers can burn 200k+ tokens on one call, and just listing tools can cost more than the call; a small proxy that trims responses to a token budget helps.
- llms.txt is mostly placebo: about 97% of ~137,000 published files were never fetched by an AI crawler; robots.txt is what crawlers actually honour.

## Links

### Headlines

- [FIFA hack write-up](https://bobdahacker.com/blog/fifa-hack) — The researcher's own account: Entra auto-provisioning from the agent platform, a client-side-only role check on fdp.fifa.org, open streaming management and match-management APIs, and a long disclosure chase. (not read: fetch limit)
- [HackerRank open-sourced its ATS. The score depends on the roll of the dice](https://pinggy.io/blog/hackerrank_open_source_ats_inconsistent_scoring/) — Running one résumé 100 times through HackerRank's hiring agent gave scores from 66 to 99; temperature 0 or frontier models only narrowed the spread slightly. (not read: fetch limit)
- [Apple's Hide My Email feature has a bug that's been exposing real email addresses](https://techcrunch.com/2026/07/01/apples-hide-my-email-feature-has-a-bug-thats-been-exposing-real-email-addresses-researcher-claims/) — Researchers from EasyOptOuts say the real address behind an alias can be recovered; reported in June 2025, claimed fixed twice, still reproducible. (not read: fetch limit)

### TidBits

- [crustc: the Rust compiler translated to C](https://github.com/FractalFir/crustc) — rustc transpiled to C with the cilly codegen backend and able to rebuild itself; a proof of concept for bootstrapping Rust on C-only targets, not production ready. (not read: fetch limit)
- [A single MCP call returned 278,649 tokens: here's the proxy I built to stop it](https://levelup.gitconnected.com/a-single-mcp-call-returned-278-649-tokens-heres-the-proxy-i-built-to-stop-it-dfaa9b5282e0) — Measures how MCP responses and tool listings ("menu tax") eat the context window, and adds a client-agnostic proxy that caps responses at a token budget. (not read: fetch limit)
- [Shipping post-quantum cryptography to Python](https://blog.trailofbits.com/2026/06/30/shipping-post-quantum-cryptography-to-python/) — Post-quantum algorithms land in pyca/cryptography, the library under Ansible, Certbot and most of Python's crypto stack. (not read: fetch limit)
- [We analyzed 137K sites: 97% of llms.txt files never get read](https://ahrefs.com/blog/llmstxt-study/) — Ahrefs log study showing almost no AI crawler requests for llms.txt; Google, OpenAI and Anthropic point to robots.txt for crawler control. (not read: fetch limit)
- [Brave Containers](https://brave.com/blog/containers/) — Brave 1.92 adds built-in containers that isolate cookies and storage between tabs; handy for testing an app as admin and normal user at once. (not read: fetch limit)
- [DeepSpec](https://github.com/deepseek-ai/DeepSpec) — DeepSeek's open training and eval code for speculative-decoding draft models (DSpark, DFlash, Eagle3) against Qwen3 and Gemma targets; default data prep wants about 38 TB of cache. (not read: fetch limit)
- [Alibaba reportedly bans employees from using Claude Code](https://techcrunch.com/2026/07/04/alibaba-reportedly-bans-employees-from-using-claude-code/) — After Anthropic's distillation accusations, Alibaba moves staff to its own Qoder tool from July 10. (not read: fetch limit)

## Packages and tools

- [TanStack Form](https://tanstack.com/form) — Headless, type-safe forms library; ranked first by ChatGPT and Grok for complex forms. · area: frontend-ui
- [react-hook-form](https://www.npmjs.com/package/react-hook-form) — React forms library; Claude's default pick (with Zod), Gemini's first choice. · area: frontend-ui
- [@conform-to/react](https://www.npmjs.com/package/@conform-to/react) — Conform, forms for Next.js App Router and Server Actions. · area: frontend-ui
- [SurveyJS](https://surveyjs.io/) — Schema-driven form builder suggested for large enterprise forms. · area: frontend-ui
- [@rjsf/core](https://www.npmjs.com/package/@rjsf/core) — React JSON Schema Form. · area: frontend-ui
- [uniforms](https://www.npmjs.com/package/uniforms) — Schema-based React forms. · area: frontend-ui
- [@formily/core](https://www.npmjs.com/package/@formily/core) — Alibaba's Formily, ranked first by Qwen without disclosing the shared owner. · area: frontend-ui
- [xstate](https://www.npmjs.com/package/xstate) — State machine library; recommended by Qwen for multi-step forms, a risky substitute for a forms library. · area: frontend-ui
- [zod](https://www.npmjs.com/package/zod) — Schema validation paired with React Hook Form. · area: data-validation
- [cryptography](https://pypi.org/project/cryptography/) — pyca's Python crypto library, now with post-quantum algorithms. · area: security
- [DeepSpec](https://github.com/deepseek-ai/DeepSpec) — Speculative-decoding draft model training and evaluation. · area: ai-llm
- [crustc](https://github.com/FractalFir/crustc) — rustc compiled to C via the cilly backend. · area: build-tooling

## Worth learning next

- Audit a Node.js API for authorization that lives only in the UI: every route should check the caller's role against the resource server-side.
- If you score anything with an LLM, run the same input many times and measure variance before trusting a cutoff.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/how-fifa-flunked-web-security-101
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f3beb34f1c53ae)
