---
title: "Exponential View #560: The $1 trillion panic; my favorite AI analysis tool; intention economy, CAR-T therapy & …"
source: "Exponential View"
date: 2026-02-08
topic: business-strategy
tags: [ai-industry, ai-capex, ai-economics, ai-agents, anthropic, openai]
link: "https://www.exponentialview.co/p/ev-560"
gmail_thread: "19c3b3f96b5471a7"
---

## Summary

Azeem Azhar argues that the week's sell-off (over $1 trillion off big tech, plus a $285 billion rout after Anthropic's Claude legal plugin) shows markets pricing an exponential, general-purpose technology with linear tools. Hyperscalers are supply-constrained, inference can carry a gross margin, and demand jumps once agents can work coherently for many hours. He reads Opus 4.6 and GPT-5.3-Codex through one metric, how long a model can work autonomously, using Anthropic's 16-agent C compiler as the example. He then turns to the Anthropic-vs-OpenAI ad spat as a fight over the "intention economy", and to the human side of living with always-on agents. The section on his own multi-agent analysis tool, Clade, is behind the paywall.

## Key takeaways

- Hyperscaler spending is supply-led: Microsoft's CFO said she had to choose between giving compute to Azure customers or to Microsoft's own products.
- Model-level inference economics can work; the costly part is the R&D cycle, where each model depreciates within months.
- Azhar's own agent spends $20-30 of tokens a day (about $5,000 a year) even on the cheapest model; once agents run reliably for 10-20 hours, he expects to run hundreds, which is the demand case behind the capex.
- The economically important variable is autonomous task length: 16 Claude agents built a 100,000-line Rust C compiler that builds Linux in two weeks for about $20,000, where earlier models failed on real projects.
- Multi-agent setups help on parallel work and hurt on tightly sequential tasks; always-on agents also bring "time compression" unease and a pull to keep checking them at all hours.
- Ad-funded AI shifts the business model from capturing attention to shaping intention, which makes the line between persuasion and manipulation a product and policy question.

## Links

- [Anthropic unveils Claude legal plugin and causes market meltdown (Legal IT Insider)](https://legaltechnology.com/2026/02/03/anthropic-unveils-claude-legal-plugin-and-causes-market-meltdown/) — Claude's legal plugin (document review, risk flags, NDA triage, compliance tracking) sent shares of Relx, Thomson Reuters and Wolters Kluwer sharply lower on fears for data-centric businesses.
- [Capital markets struggle with exponentials (Exponential View)](https://www.exponentialview.co/i/180601770/5-capital-markets-struggle-with-exponentials) — Azhar's earlier argument that markets assume stable competition and linear growth when pricing cash flows. (not read: fetch limit)
- [Microsoft FY2026 Q2 earnings](https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q2) — Where the CFO described choosing between Azure customers and first-party products for scarce compute. (not read: fetch limit)
- [Inside OpenAI's unit economics (Exponential View x Epoch AI)](https://www.exponentialview.co/p/inside-openais-unit-economics-epoch-exponentialview) — Estimates GPT-5's revenues and costs from reports, leaks and public statements; the findings themselves are paywalled. (not read: paywall)
- [Andrej Karpathy on the "threshold of coherence" (X)](https://x.com/karpathy/status/2015883857489522876) — The idea that agents become useful once they stay coherent over long tasks. (not read: failed)
- [Introducing Claude Opus 4.6](https://www.anthropic.com/news/claude-opus-4-6) — Anthropic's upgraded model with better planning, longer agentic runs and a 1M-token context window in beta.
- [Introducing GPT-5.3-Codex](https://openai.com/index/introducing-gpt-5-3-codex/) — OpenAI's faster agentic coding model with top SWE-Bench Pro and Terminal-Bench scores and steerable long-running tasks.
- [The only AI curve that matters (Exponential View)](https://www.exponentialview.co/p/the-only-ai-curve-that-matters) — Proposes the "99% step-length", how many sequential steps a system completes at 99% reliability, at about 100 today and possibly 10,000+ by 2029.
- [METR update on GPT-5.2 (X)](https://x.com/METR_Evals/status/2019169900317798857) — METR's time-horizon measurement showing GPT-5.2 nearly doubling task length. (not read: failed)
- [Building a C compiler with a team of parallel Claudes (Anthropic Engineering)](https://www.anthropic.com/engineering/building-c-compiler) — 16 agents in containers coordinating through git task locks wrote a 100K-line Rust compiler over ~2,000 sessions and two weeks for just under $20K; key lessons were near-perfect tests, model-friendly feedback and using GCC as an oracle.
- [Claude is a space to think (Anthropic)](https://www.anthropic.com/news/claude-is-a-space-to-think) — Anthropic's commitment to keep ads out of Claude and fund it through subscriptions and enterprise deals.
- [EV#509 (Exponential View)](https://www.exponentialview.co/p/ev-509) — The earlier issue that introduced the attention-to-intention shift; the relevant section is paywalled. (not read: paywall)
- [The intention economy (Harvard Data Science Review)](https://hdsr.mitpress.mit.edu/pub/ujvharkk/release/1) — Argues LLMs could create a market in signals of people's goals and plans, enabling personalised manipulation that threatens democratic norms.
- [AI and Trust, by Bruce Schneier](https://www.schneier.com/blog/archives/2023/12/ai-and-trust.html) — We confuse interpersonal trust with social trust and will treat corporate AI as a friend; the fix is regulating the companies, e.g. data fiduciaries and public AI models.
- [Conversation with Mustafa Suleyman (YouTube)](https://www.youtube.com/watch?v=xvPQVrrlX6o) — Suleyman on useful AI emotional intelligence and his line that models should never simulate suffering. (not read: failed)
- [AI manipulation (AI Policy Perspectives)](https://www.aipolicyperspectives.com/p/ai-manipulation) — DeepMind researchers separate rational persuasion from manipulation, argue safety work should target tactics like false urgency, and suggest monitor models that warn users.
- [Seven lessons from building with AI (Exponential View)](https://www.exponentialview.co/p/seven-lessons-from-automating-our) — The team's lessons on redesigning workflows to be AI-native rather than just automating old ones; mostly paywalled. (not read: paywall)
- [Gergely Orosz calls agentic AI "a vampire" (TBPN on X)](https://x.com/tbpn/status/2019166322060587375) — On how many always-running agents drain energy and pull you away from human pace. (not read: failed)
- [Towards a science of scaling agent systems (Google Research)](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) — Centralised multi-agent setups improved parallel tasks by about 81% but every variant hurt sequential planning by 39-70%; independent agents amplified errors up to 17.2x versus 4.4x with orchestration.

## Packages and tools

- [Claude Cowork](https://www.anthropic.com/) — Anthropic's agent workspace whose legal plugin triggered the sell-off. · area: ai-llm

## Worth exploring next

- When to use one agent versus many: parallel versus sequential task structure, and orchestration to contain error amplification.
- Test suites and reference oracles as the harness that lets long-running coding agents make progress.

## Source

- Issue on the web: https://www.exponentialview.co/p/ev-560
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c3b3f96b5471a7)
