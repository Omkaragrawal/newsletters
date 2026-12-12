---
title: "Spotify's Claude Code Token Trick, Tested: The Real Savings"
source: "AI by Aakash"
date: 2026-11-10
topic: llm-usage
tags: [claude-code, llm-cost, prompt-caching, coding-agents]
link: "https://www.aibyaakash.com/p/spotifys-90-trick"
gmail_thread: "1a1c2e1ceb020652"
---

## Summary
The deep dive tests a widely shared Spotify trick for cutting Claude Code token use: a plugin that stops the main model from reading any file over 350 lines in full and hands that read to a cheaper model. The author shows that about 94% of a coding-agent bill on a large codebase went to reading (mostly cache writes), then tests a prompt sentence and the hook on two codebases. Savings were large when the model had to read whole files, but inside the Claude Code harness, which already searches for the few lines it needs, the tricks often added cost. A news section also compares frontier models on product tasks and finds small quality gaps but a roughly 24x cost jump for max effort.

## Key takeaways
- Token bills have four parts: input, cache write, cache read and output; in this test reading dominated and output was only about 6%.
- Delegating big-file reads to a cheaper model cut costs 76-87% on a codebase with very large files.
- On the author's own repos, a simple prompt sentence saved 53% while the Spotify hook cost more, so results depend on the codebase.
- In a harness with file search, these tricks added 19-36% cost; they matter most for API-built agents without search, code reviews and migrations.
- Share settings across a team by committing the instruction to CLAUDE.md and the hook to the repo's settings file.
- Check cheap answers before trusting a saving: one early "91% saving" was the model refusing the task.

## Links

- [Spotify Q4 2025 earnings call transcript](https://www.fool.com/earnings/call-transcripts/2026/02/10/spotify-spot-q4-2025-earnings-transcript/) — Motley Fool transcript of the February 2026 call where the co-CEO described engineers fixing bugs with Claude from their phones through the internal Honk tool and said senior engineers had stopped writing code by hand.
- [Portal by Spotify cut my Claude Code token usage by 90%](https://engineering.atspotify.com/2026/9/portal-by-spotify-cut-my-claude-code-token-usage-by-90) — Spotify engineering post introducing shunt, a Claude Code plugin whose hooks, scripts and skills send big file reads and boilerplate to a cheaper Gemini Flash worker; bulk reads on a Java monorepo used about 90% fewer tokens, at some cost in latency.
- [Gemini 4 Carbon is the new number 1](https://artificialanalysis.ai/articles/gemini-4-carbon-new-number-1) — Artificial Analysis write-up of Gemini 4 Carbon taking first place on its Intelligence Index with a 59, second only to Opus 5.5 on coding agents, cheaper per task and with a low hallucination rate.
- [Claude Fable 5.2 model page](https://artificialanalysis.ai/models/claude-fable-5-2) — Artificial Analysis listing with Fable 5.2 at 65 on the Intelligence Index, ranked first, plus its per-token prices and cost per index task.
- [Model eval proof file](https://docs.google.com/document/d/1gT3QWkqL-OziogyLiS9i0xML26JWj1qdLp0_SGdQWlE/edit) — The author's shared doc showing one PM task, pushing back on a VP's launch date, with every model's answer and the blind judge's rubric scores, which ranged from 6.5 to 9.5.
- [METR assessment of AI R&D acceleration at Anthropic](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/) — METR's high-access review concluding that Anthropic's capabilities are likely improving about twice as fast as in 2024 to 2025 on well-defined tasks, mostly because of AI, with redactions limiting outside checks.
- [OpenAI Images 2.6 announcement](https://x.com/OpenAI/status/2118124944928432327) — OpenAI's post launching Images 2.6 in ChatGPT, which the newsletter says keeps it ahead in image generation. (not read: failed)
- [Artificial Analysis text-to-image leaderboard](https://artificialanalysis.ai/text-to-image/arena/leaderboard-text) — Elo ranking from blind human votes, led by GPT Image 2.6 Sunburst with OpenAI models in the top four places.
- [GIF example from Images 2.6](https://x.com/viktoroddy/status/2118556376633065598) — A user's post showing the new GIF creation feature. (summary from the article)
- [GDPx: measuring frontier model capabilities](https://newsletter.semianalysis.com/p/gdpx-measuring-frontier-model-capabilities) — SemiAnalysis benchmark of agentic work in fields such as chip design, security, biology, finance and law, where the best model managed only 12%.
- [OpenAI pipeline generates 948 Linux exploits](https://thehackernews.com/2026/11/openai-ai-pipeline-generates-948-linux.html) — Report on OpenAI's five-stage agentic pipeline that reproduced 1,724 Linux bugs and built 948 working privilege escalation exploits for about 1.2 million dollars in API spend, with a call for faster automated patching.
- [GPT-6 Cyber announcement](https://x.com/OpenAI/status/2118390190246879554) — OpenAI's post releasing a security-focused model meant to help patch the kinds of flaws its pipeline found. (summary from the article)
- [Kimi K3.1 Pro announcement](https://x.com/Kimi_Moonshot/status/2118010528123773297) — Moonshot's launch post for its new open-weights model. (summary from the article)
- [Kimi K3.1 Pro launch benchmarks](https://artificialanalysis.ai/articles/kimi-k3-1-pro-launch-benchmarks) — Artificial Analysis results putting it top among open-weights models, within 3 points of Opus 5.5 at half the price. (summary from the article)
- [Gemini Omni 1.2 Flash announcement](https://x.com/GoogleAI/status/2118389961426874879) — Google's post launching the faster video model. (summary from the article)
- [Omni 1.2 Flash makes 15-second clips](https://runtimewire.com/article/google-gemini-omni-1-2-flash-15-second-clips) — Coverage of the model's 15-second videos at 7 cents a second, about a sixth of Veo 3.1's price. (summary from the article)
- [Claude drops the 5-hour limit](https://x.com/claudeai/status/2116220869479428500) — Anthropic's post on renaming the top consumer plan to Ultra and removing its 5-hour usage window for verified accounts. (summary from the article)
- [Claude Personal Finance](https://x.com/claudeai/status/2118403114890137895) — Anthropic's post launching a personal finance feature aimed at services like Credit Karma. (summary from the article)
- [HackerTube](https://hackertube.org/) — A free video site of about 6,450 videos that Hacker News users kept recommending, built in roughly two hours with Claude Code. (summary from the article)
- [OpenAI raises 11 billion dollars](https://theaiinsider.tech/2026/11/07/openai-secures-11b-at-1-25t-valuation-as-funding-round-falls-short-of-earlier-target) — Funding news: 11 billion at a 1.25 trillion valuation, below the 1.4 trillion target. (summary from the article)
- [fal raises 1.3 billion dollars](https://siliconangle.com/2026/11/03/generative-media-inference-startup-fal-raises-1-3b-at-a-16b-valuation/) — The generative media inference company's round at a 16 billion valuation with Nvidia taking part, around 20 times its reported revenue. (summary from the article)
- [Code with Claude: coding is no longer the constraint](https://engineering.atspotify.com/2026/6/code-with-claude-coding-is-no-longer-the-constraint) — Spotify on Honk, its background coding agent that runs Claude via the Agent SDK in Kubernetes pods for large migrations; a recent Java migration across services took three days instead of weeks or months.
- [InfoQ on Spotify's Honk rewrite](https://www.infoq.com/news/2026/03/spotify-honk-rewrite) — Source for the figure that Honk now merges about 1,000 changes every 10 days, a pace that once took three months. (summary from the article)
- [shunt plugin on GitHub](https://github.com/spotify/portal-ai-plugins/tree/main/plugins/shunt) — The open-source plugin that stops Claude reading files over 350 lines in full and passes those reads to a cheaper model. (not read: failed)

## Packages and tools

- [Claude Code](https://code.claude.com/docs/en/quickstart) — Anthropic's coding agent CLI whose token bill the deep dive measures with and without file search. · area: ai-llm
- [shunt](https://github.com/spotify/portal-ai-plugins/tree/main/plugins/shunt) — Spotify's Claude Code plugin that delegates large file reads and boilerplate to a cheaper worker model. · area: ai-llm
- [Honk](https://engineering.atspotify.com/2026/6/code-with-claude-coding-is-no-longer-the-constraint) — Spotify's internal background coding agent, built on the Claude Agent SDK and triggered from Slack. · area: devops-infra
- [Gemini Flash](https://ai.google.dev/gemini-api/docs/quickstart) — Google's low-cost model used as shunt's worker for bulk reads. · area: ai-llm
- [Apache Commons Lang](https://github.com/apache/commons-lang) — Java utility library with files up to about 9,800 lines, used as the large-file test codebase. · area: utilities
- [fal](https://fal.ai) — Inference platform for image and video generation models. · area: ai-llm

## Worth learning next
- Give your own API-based agents a grep or search tool instead of sending whole files, and measure the token difference.
- Learn how prompt caching is priced (write vs read) so you can structure long prompts to be cache-friendly.

## Source

- Issue on the web: https://www.aibyaakash.com/p/spotifys-90-trick
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1c2e1ceb020652)
