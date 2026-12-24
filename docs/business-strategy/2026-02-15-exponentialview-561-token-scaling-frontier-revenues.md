---
title: "Exponential View #561: Token scaling; frontier revenues; Spotify engineers; century bonds, T-cells vs Alzheimer…"
source: "Exponential View"
date: 2026-02-15
topic: business-strategy
tags: [ai-industry, ai-economics, ai-coding-agents, future-of-work, anthropic]
link: "https://www.exponentialview.co/p/ev-561"
gmail_thread: "19c5f4ba4246ede6"
---

## Summary

Azeem Azhar's Sunday briefing, themed "update your priors". It recaps his essay on using 97 million tokens in a day, compares Anthropic's and OpenAI's revenue growth, weighs whether open models like MiniMax M2.5 threaten closed labs, and looks at coding agents changing engineering work (Spotify, Amazon) alongside METR's forecast of AI R&D automation and the Berkeley study on AI intensifying work. The email cuts off at a section on OpenClaw's self-modifying memory, and the web version is for paid subscribers, so the century-bonds and T-cells-vs-Alzheimer's items named in the subject are not covered (partial).

## Key takeaways

- Anthropic's revenue grew about tenfold a year for three years to a $14B run rate; OpenAI grew about 250% in 2025, starting the year about 6x Anthropic's monthly revenue and ending only about 50% bigger, which Azhar credits to Anthropic's enterprise focus and Claude Code.
- Closed labs can keep an edge even as open models get close: enterprises switch models slowly, brand and support matter, and the highest-value tasks will pay for the best model; MiniMax M2.5 claims frontier-level coding at about $1 per hour of continuous use.
- At Spotify, top engineers reportedly haven't written code since December: an internal system called Honk, built on Claude Code, takes requests over Slack and ships builds engineers review on their phones. The human role moves from writing code to specifying and judging it.
- That shift doesn't mean less work: the Berkeley study found AI raised productivity and voluntary workload together, so faster output can hide workload creep and strain that leaders don't see.
- METR's simple timelines model puts near-full automation of AI R&D around 2032, with the date most sensitive to how quickly returns to better coding ability diminish.
- Agents with file-based memory (markdown notes the agent writes and rereads, like the notes in Memento) remove another natural brake: tools now learn your preferences between sessions.

## Links

- [Anthropic raises $30 billion Series G at a $380 billion post-money valuation](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation) — Anthropic's announcement: a round led by GIC and Coatue, run-rate revenue of $14B, and Claude Code past $2.5B run rate, more than doubling since the start of 2026.
- [Introducing GPT-5.3-Codex-Spark (OpenAI)](https://openai.com/blog/introducing-gpt-5-3-codex-spark/) — A smaller research-preview Codex model for real-time coding, over 1,000 tokens per second, running on Cerebras' Wafer Scale Engine 3 rather than Nvidia GPUs.
- [Amazon engineers revolt over AI tool restrictions (TechRepublic)](https://www.techrepublic.com/article/news-amazon-engineers-revolt-over-ai-tool-restrictions/) — Amazon requires approval to use Claude Code for production work and steers teams to its own Kiro; about 1,500 employees reportedly backed formal adoption of Claude Code.
- [Covering electricity price increases (Anthropic)](https://anthropic.com/news/covering-electricity-price-increases) — Anthropic commits to pay for grid upgrades for its data centres, bring new generation online to match its demand, and invest in cutting peak usage, so consumers' power bills don't rise because of it.
- [MiniMax M2.5](https://www.minimax.io/news/minimax-m25) — MiniMax's release: 80.2% on SWE-Bench Verified and 76.3% on BrowseComp; the Lightning variant costs $0.30/$2.40 per million input/output tokens, and running it nonstop at 100 tokens per second costs about $1 an hour.
- [Spotify says its best developers haven't written a line of code since December (TechCrunch)](https://techcrunch.com/2026/02/12/spotify-says-its-best-developers-havent-written-a-line-of-code-since-december-thanks-to-ai/) — From the earnings call: engineers ask Claude via Slack (through the internal Honk system) to fix bugs or add features and get a new build on their phone to merge before reaching the office.
- [A simpler AI timelines model predicts 99% AI R&D automation in ~2032 (METR)](https://metr.org/notes/2026-02-10-simpler-ai-timelines-model) — Thomas Kwa's 8-parameter model (versus 33 in the AI Futures Model it simplifies), using Cobb-Douglas returns to labour and compute and treating the share of automatable tasks as a logistic function of effective compute.
- [AI promised to free up workers' time. UC Berkeley Haas researchers found the opposite](https://newsroom.haas.berkeley.edu/ai-promised-to-free-up-workers-time-uc-berkeley-haas-researchers-found-the-opposite/) — The eight-month study at a 200-person tech company: AI widened scope, pushed work into breaks and off-hours and had people juggling several AI threads; the researchers suggest an "AI practice" of pauses, sequencing and human check-ins.
- Magnitudes of intelligence (Exponential View) — The weekend essay on each order of magnitude of token use; filed as a [note](../llm-usage/2026-02-14-exponentialview-magnitudes-of-intelligence.md).
- Exponential View's look at OpenAI's $145B-by-2029 revenue projection — Found it mathematically possible but unlikely; the email links it only through a tracking redirect. (not read: failed)
- How soon will AI work a full day?, Judgement is the talent bottleneck, and a conversation with Ben Zweig (Exponential View) — Earlier pieces on the human role shifting to specification and judgement; linked only through tracking redirects. (not read: failed)
- OpenClaw and self-modifying software — A piece on the agent that keeps markdown notes as memory and records preferences between sessions; linked only through a tracking redirect. (not read: failed)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent; now a multi-billion-dollar run-rate business and the base of Spotify's internal Honk system · area: ai-llm
- [Kiro](https://kiro.dev/) — Amazon's in-house AI coding IDE that Amazon steers its engineers towards · area: ai-llm
- [MiniMax-M2.5](https://huggingface.co/MiniMaxAI/MiniMax-M2.5) — Open-weights coding and agent model claiming near-frontier scores at very low cost · area: ai-llm
- [openclaw](https://www.npmjs.com/package/openclaw) — Personal AI agent that keeps markdown notes as memory across sessions · area: ai-llm

## Worth exploring next

- Moving from writing code to specifying and reviewing it: what a good spec and review loop for a coding agent looks like on a backend team.
- File-based agent memory (markdown notes the agent maintains) and its trade-offs against vector-store memory.

## Source

- Issue on the web: https://www.exponentialview.co/p/ev-561
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c5f4ba4246ede6)
