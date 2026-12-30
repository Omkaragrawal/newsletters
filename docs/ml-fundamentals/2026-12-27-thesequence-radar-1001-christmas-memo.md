---
title: "The Sequence Radar - Issue 1001: Last Week in AI — OpenAI and Anthropic Missed the Christmas Memo"
source: "TheSequence"
date: 2026-12-27
topic: ml-fundamentals
tags: [ai-news, ai-research, multi-agent, formal-verification, model-releases]
link: "https://thesequence.substack.com/p/the-sequence-radar-issue-1001-last"
gmail_thread: "1a2b762034c4872e"
---

## Summary

TheSequence's weekly AI roundup for Christmas week. The editorial covers OpenAI's Voyager partner program and GPT-Ada (which designed a RISC-V core that booted Linux in simulation), Claude Opus 5.6 building a browser-tab Linux desktop, AI-produced math proofs checked in Lean, and Satya Nadella's essay on what defending against AI-driven attacks will cost. The research section has two useful multi-agent coordination papers and Anthropic's report on how AI is changing its own research work; the rest is releases, funding and acquisitions.

## Key takeaways

- Multi-agent coding swarms gain from organisation, not from chattier communication: in Salesforce's study, agents verified peers' work in under 9% of tasks and built competing file versions in up to 77%; a shared workspace doubled scores, and explicit ownership and stopping rules cut tokens by at least 33% with no loss.
- Cheap, automatic checks make AI attempts valuable: "boots Linux" is easy to verify, so a strong test suite may be the most useful thing a company brings to an AI partnership; proofs are harder because the definitions themselves can drift.
- Formal proof is only as good as the statement: Anthropic's math toolkit stops Claude from editing a theorem once it starts proving it, and spot checks of outside AI-generated Lean libraries found suspected major errors in about 1% of sampled items.
- Models misjudge when to apply a familiar rule: CMU measured a median 56% balanced accuracy on deciding whether a rule applies, despite good recall, so evals must test both the "use it" and "don't use it" cases.
- Anthropic reports its median researcher spends about 100x more on agents than in January, with most clearly defined building work now at a high automation level but fuzzy decision work mostly not.
- Self-managing agent teams (every agent can recruit, pause or retire teammates) beat orchestrator-led and fixed 32-agent teams on ProgramBench by 8.9 points at 43% lower cost.

## Links

### AI Research

- Decentralized Agent Swarms: How Do Agents Communicate and Coordinate? (Salesforce AI Research) — Swarms of up to eight coding agents rarely collaborate on their own; workspace design and ownership rules matter more than message richness. (not read: from issue text; redirect-only link)
- Knowing That, Knowing How, Not Knowing When (Carnegie Mellon) — Paired tasks show models misapply familiar rules even with good recall, and steering can shift preference without improving judgment. (not read: from issue text; redirect-only link)
- How AI is changing AI research (Anthropic) — Internal update on agent spend, code output per contributor, automation levels by task type and a delayed pretraining run for security and alignment. (not read: from issue text; redirect-only link)
- The Birch and Swinnerton-Dyer Rank Conjecture and Tate–Shafarevich Groups (OpenAI) — Manuscripts from an unreleased model claiming several number-theory proofs, with a Lean 4 formalisation partly verified independently. (not read: from issue text; redirect-only link)
- Tools for building a golden library for all of mathematics (Anthropic) — Guest post on formalising quantum topology in Lean with Claude and a toolkit to build and audit formal definitions at scale. (not read: from issue text; redirect-only link)
- Self-Managing Agent Teams Achieve Collective Intelligence (Microsoft Research Asia and others) — Agent teams with equal authority to manage teammates and shared context outperform orchestrated and fixed-size teams at no higher cost. (not read: from issue text; redirect-only link)

### AI Tech Releases

- OpenAI Voyager — Invite-only early-access program launching with the unreleased GPT-Ada model. (not read: from issue text; redirect-only link)
- Claude Opus 5.6 and Claude Sonnet 5.6 — Anthropic's upgrades to coding, analysis, design and vision, with stronger safeguards. (not read: from issue text; redirect-only link)
- INTELLECT-4 — Prime Intellect's open-weight 284B MoE (13B active, 1M context) with its open training stack. (not read: from issue text; redirect-only link)

### AI news

- Earendil raises $25M and launches Pi Roam — Open-source multiplayer agent OS on the Pi harness. (not read: from issue text; redirect-only link)
- Altman proposes a new federal AI agency — Five principles for regulating frontier labs. (not read: from issue text; redirect-only link)
- SK Hynix commits $10B to an AI semiconductor fund — Regulatory filing. (not read: from issue text; redirect-only link)
- Palo Alto Networks to acquire Terra Security — Agentic penetration-testing startup folded into Cortex. (not read: from issue text; redirect-only link)
- Nadella on the new physics of cyber — Essay arguing AI shrinks patch windows to minutes and proposing early defender access at compute cost. (not read: from issue text; redirect-only link)
- SAP to acquire Pigment — AI-native planning platform. (not read: from issue text; redirect-only link)
- micro1 acquires OpenHands — Open-source coding agent platform, with free tokens in exchange for interaction data. (not read: from issue text; redirect-only link)
- OpenAI's compute bill adds IPO pressure — Reported $90B+ compute commitments for 2027. (not read: from issue text; redirect-only link)
- Quantum Systems Series D extension at $11B — Autonomous systems funding. (not read: from issue text; redirect-only link)
- SoftBank pauses SB Energy IPO — Complicates financing of the Ohio AI campus. (not read: from issue text; redirect-only link)

## Packages and tools

- [Lean](https://lean-lang.org/) — Proof assistant and language used to machine-check the math proofs discussed. · area: ai-llm
- [OpenHands](https://github.com/OpenHands/OpenHands) — Open-source coding agent platform, now being acquired by micro1. · area: ai-llm

## Worth learning next

- Multi-agent coding setups: shared workspace, explicit file ownership and stopping rules, before adding more agents.
- Writing evals with paired positive and negative cases so a prompt change can't pass by shifting preference.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-issue-1001-last
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2b762034c4872e)
