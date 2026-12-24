---
title: "Exponential View #565: Autoresearch; the solar supercycle; an agentic nation; ChatGPT Olympian, seeing fraud & …"
source: "Exponential View"
date: 2026-03-15
topic: business-strategy
tags: [ai-industry, ai-agents, openclaw, china, solar, autoresearch]
link: "https://www.exponentialview.co/p/ev-565"
gmail_thread: "19cf0c54af3579bb"
---

## Summary

Azeem Azhar's Sunday round-up. It opens the interactive solar supercycle model to everyone, extending the week's essay: at about 3 cents per kWh desalination becomes routine, and at 1 cent carbon capture and synthetic jet fuel approach viability. The main story is China's rush to adopt the open-source OpenClaw agent, pushed by local-government subsidies and big-tech giveaways, against far lower AI optimism in the US. It ends with Andrej Karpathy's autoresearch, an agent that ran about 700 training experiments in two days and found roughly 20 improvements. The later items in the subject line (ChatGPT Olympian, fraud detection) sit behind the paywall.

## Key takeaways

- China treats agents as a national adoption push: about 1,000 people queued at Tencent for OpenClaw installs, six platforms shipped hosted versions within days, local governments offered multimillion-yuan subsidies, DingTalk gave unlimited API calls, and Chinese users run nearly 40% of the ~200,000 publicly visible OpenClaw agents.
- Agent workloads use far more inference than chat, which is why Chinese cloud and model companies backed OpenClaw: it fills the data-centre capacity they built.
- Public opinion gap: 83% of Chinese respondents see AI as more beneficial than harmful versus 39% in the US (Stanford AI Index 2025), which the author expects to show up as a productivity gap.
- Alfred Lin estimates the top 5-10% of builders are 3-5x more productive than a year ago by orchestrating fleets of coding agents.
- Autoresearch pattern: give an agent one editable file, a fixed short training budget (5 minutes) and a single metric, and let it keep or discard each change. It cut GPT-2-level training time from 2.02 to 1.80 hours (about 11%). It works for any problem you can define, measure and test cheaply.
- Solar thresholds: about 3 cents per kWh makes desalination economic; about 1 cent brings carbon capture and synthetic aviation fuel close to fossil parity.

## Links

### Solar
- [The case for radical solar optimism](https://www.exponentialview.co/p/solar-supercycle) — The essay behind the model: solar follows a learning curve while fossil fuels follow depletion curves, and each price drop opens a new market.
- [Solar Supercycle model](https://solar.exponentialview.co/) — Interactive Wright's Law model where you set bearish or bullish assumptions and see when cost thresholds arrive and which markets open.

### An agentic nation
- [OpenClaw fever: why China is rushing to raise a lobster (SCMP)](https://www.scmp.com/tech/tech-trends/article/3345865/openclaw-fever-why-china-rushing-raise-lobster) — Nearly 1,000 people queued at Tencent's Shenzhen headquarters for free install help; users apply the agent to investment research, reports, slides, email and code despite privacy worries.
- [Six major platforms ship OpenClaw versions (X)](https://x.com/jenzhuscott/status/2031220441365594621) — Post listing the Chinese platforms that launched hosted or one-click OpenClaw. (not read: failed)
- [Declawed](https://declawed.io/) — Tracker of publicly visible OpenClaw agents, the source for the ~40% China share. (not read: failed)
- [The hottest Claw in China (Sina Finance)](https://finance.sina.cn/stock/jdts/2026-03-07/detail-inhqevrc4931436.d.html) — Chinese finance coverage of the OpenClaw craze, shown as an image in the issue. (not read: failed)
- [OpenClaw and China's AI stack (Hello China Tech)](https://hellochinatech.com/p/openclaw-china-ai-stack) — Poe Zhao argues the spread reflects supply-side pressures: cloud providers, model startups and device makers all gain, agents create the heavy inference demand China's AI capex needed, and OpenClaw's open design succeeded where ByteDance's Doubao phone agent was blocked.
- [OpenClaw in China has users and tech companies buzzing (Bloomberg)](https://www.bloomberg.com/news/newsletters/2026-03-10/openclaw-in-china-has-users-and-tech-companies-buzzing-for-open-source-ai-agents) — Reports local-government subsidies for startups that build on OpenClaw. (not read: paywall)
- [Chinese tech giants offer cheap, easy access to OpenClaw (SCMP)](https://www.scmp.com/tech/article/3346090/chinese-tech-giants-offer-cheap-easy-access-openclaw-amid-lobster-fever) — Tencent, Alibaba and ByteDance made OpenClaw cheap and simple to use (Tencent's QClaw links it to WeChat), and MiniMax and Zhipu shares rose 22% and 13% after adding OpenClaw features.
- [AI Index 2025: Public opinion (Stanford HAI)](https://hai.stanford.edu/ai-index/2025-ai-index-report/public-opinion) — The chapter with country-by-country attitudes to AI; the page's charts are images, so the figures come from the issue.
- [Alfred Lin on agent-driven productivity (X)](https://x.com/Alfred_Lin/status/2031379148703408414) — The Sequoia partner's 3-5x productivity estimate for top builders. (not read: failed)
- [The boundary of tedium has moved](https://www.exponentialview.co/p/the-boundary-of-tedium-has-moved) — Azhar's account of his own OpenClaw agent on Claude handling filing, CRM upkeep and slide assembly; it often fails and needs correcting, but still sharply cuts the effort.
- [Meta acquires Moltbook (BBC)](https://www.bbc.com/news/articles/cvg1x788dreo) — News of Meta buying the agents-only social network. (not read: failed)
- [Moltbook is the most important place on the internet](https://www.exponentialview.co/p/moltbook-is-the-most-important-place-on-the-internet) — Argues the agent-only forum matters because it shows shared norms and coordination emerging from simple rules and incentives, not because of any question of consciousness.

### Autoresearch
- [karpathy/autoresearch (GitHub)](https://github.com/karpathy/autoresearch) — An agent edits only `train.py` of a single-GPU nanochat training run, trains for a fixed five minutes, and keeps a change only if validation bits-per-byte improves; the human steers it through `program.md`.
- [Karpathy on 700 experiments in two days (X)](https://x.com/karpathy/status/2031135152349524125) — The thread reporting about 20 improvements and the 11% training-time cut. (not read: failed)

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal AI agent framework, now spreading fast in China through hosted and one-click versions. · area: ai-llm
- [autoresearch](https://github.com/karpathy/autoresearch) — Karpathy's agent loop that runs and evaluates LLM training experiments on its own against a fixed budget and metric. · area: ai-llm

## Worth exploring next

- The autoresearch loop as a pattern for backend work: an agent tuning a config or query against a benchmark with a fixed time budget and a single metric.
- How agent workloads change inference demand and cost compared with chat.

## Source

- Issue on the web: https://www.exponentialview.co/p/ev-565
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cf0c54af3579bb)
