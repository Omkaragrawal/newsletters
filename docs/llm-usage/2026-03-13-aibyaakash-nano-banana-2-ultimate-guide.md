---
title: "Nano Banana 2: Ultimate Guide"
source: "AI by Aakash"
date: 2026-03-13
topic: llm-usage
tags: [image-generation, prompting, ai-news, ai-pm, gemini]
link: "https://www.aibyaakash.com/p/nano-banana-2-ultimate-guide"
gmail_thread: "19ce47821fead2a1"
---

## Summary

A weekly AI news round plus a deep dive on Google's Nano Banana 2 image model for product work. The news leads with Karpathy's autoresearch, a 630-line script that lets an agent run ML experiments on one GPU in a loop, then covers Netflix buying InterPositive, neurons on a chip playing Doom, Claude Code's `/loop` scheduled tasks, ChatGPT's interactive science visuals, OpenAI's hallucination paper, Google's Workspace CLI and AMI Labs' $1.03B raise. The deep dive lists what is new in Nano Banana 2 (PDF input, Google Search grounding, a thinking mode, a 512px tier) and gives 13 copy-ready prompt templates for PM tasks such as composite mockups, infographics, competitor grids, surgical edits and localized launch banners. It ends with notes from a Dylan Patel interview on chips and agents.

## Key takeaways

- For image edits, list what must stay the same (background, layout, type, every other button), not only what to change; "keep everything else" is too vague for a precise edit.
- Say where the output goes ("16:9 slide", "Notion page", "Slack") because the model adjusts margins, text size and resolution to fit.
- Generate at 512px and upscale separately for high-volume work: similar reasoning quality at much lower cost.
- Multi-image prompts work best when each attached image is numbered and given one job (nav style, card layout, palette, sketch).
- autoresearch shows the agent-loop pattern for experiments: a human writes the goal in Markdown, the agent edits code, runs a 5-minute job, keeps improvements and repeats (about 12 runs an hour).
- CLIs can beat MCP servers on context cost: one developer's Google MCP setup loaded about 37,000 tokens before any work, which the Workspace CLI avoids.

## Links

### News

- [karpathy/autoresearch](https://github.com/karpathy/autoresearch) — Karpathy's small Python harness that has an agent modify training code, run short experiments on a single GPU, check results and commit the winners overnight. (not read: fetch limit)
- [Netflix buys Ben Affleck's AI filmmaking company InterPositive](https://techcrunch.com/2026/03/05/netflix-buys-ben-afflecks-ai-filmmaking-company-interpositive/) — Netflix acquired the startup, whose models train on a production's own footage to fix continuity, relight shots and remove rigs in post; the newsletter cites a reported $600M price. (not read: fetch limit)
- [How human neurons on a chip learned to play Doom](https://www.scientificamerican.com/article/how-human-neurons-on-a-chip-learned-to-play-doom/) — Cortical Labs' 200,000 lab-grown neurons were connected to Doom through a Python API by an outside developer in about a week. (not read: fetch limit)
- [Claude Code scheduled tasks](https://code.claude.com/docs/en/scheduled-tasks) — Docs for running prompts on a cadence with `/loop` while the machine stays on, for jobs like checking logs or drafting PRs for small bugs. (not read: fetch limit)
- [New ways to learn math and science in ChatGPT](https://openai.com/index/new-ways-to-learn-math-and-science-in-chatgpt) — OpenAI's interactive visual modules for 70+ topics where you change a variable and watch a graph update. (not read: fetch limit)
- [Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/) — OpenAI's paper arguing that training and evaluation reward guessing over admitting uncertainty; the newsletter frames it as hallucination being inseparable from capability. (not read: fetch limit)
- [Use the Google Workspace command-line tool](https://developers.google.com/workspace/guides/workspace-cli) — Google's CLI for Drive, Gmail, Calendar and more, with agent skills, pitched as a lower-context alternative to MCP. (not read: fetch limit)
- [Yann LeCun's AMI Labs raises $1.03 billion to build world models](https://techcrunch.com/2026/03/09/yann-lecuns-ami-labs-raises-1-03-billion-to-build-world-models/) — A four-month-old lab with no product raising a seed round on the bet that world models, not LLMs, are the next foundation. (not read: fetch limit)
- [Zack Shapiro on the Claude AI-native law firm](https://www.michaelgeist.ca/2026/03/the-law-bytes-podcast-episode-262-zack-shapiro-on-the-claude-ai-native-law-firm/) — Podcast with the lawyer whose two-person firm runs its workflows on Claude; the newsletter linked his own essay, which could not be resolved, so this episode stands in. (not read: fetch limit)
- The rise of the Agent Builder — A piece on the new full-time role of building internal agents; predicts every company over 50 people will have one. (not read: link not resolved)
- Dylan Patel interview on AI and chips — Four takeaways: agent orchestration reshaping white-collar work, the US military on older models, memory and leading-edge chip shortages favouring cloud AI, and scaling laws still holding. (not read: link not resolved)

### Deep dive

- [Nano Banana 2: Combining Pro capabilities with lightning-fast speed](https://blog.google/innovation-and-ai/technology/ai/nano-banana-2/) — Google's launch post for the model the guide tests. (not read: fetch limit)

## Packages and tools

- [Nano Banana 2 (Gemini 3.1 Flash Image)](https://blog.google/innovation-and-ai/technology/ai/nano-banana-2/) — Google image model with PDF input, search grounding, thinking mode and a 512px tier. · area: ai-llm
- [autoresearch](https://github.com/karpathy/autoresearch) — Agent loop for running ML experiments on one GPU. · area: ai-llm
- [Claude Code](https://code.claude.com/docs/en/scheduled-tasks) — Coding agent CLI; new `/loop` command for scheduled local tasks. · area: ai-llm
- [Google Workspace CLI](https://developers.google.com/workspace/guides/workspace-cli) — Command-line access to Workspace APIs with agent skills. · area: cli-terminal
- [Nimbalyst](https://nimbalyst.com/) — Visual workspace for working alongside Claude Code and Codex (sponsor). · area: ai-llm

## Worth learning next

- Compare an MCP server with a CLI for the same tool in your agent: count the tokens each adds to context.
- Try an autoresearch-style loop on a small backend benchmark (agent changes config, runs load test, keeps wins).

## Source

- Issue on the web: https://www.aibyaakash.com/p/nano-banana-2-ultimate-guide
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ce47821fead2a1)
