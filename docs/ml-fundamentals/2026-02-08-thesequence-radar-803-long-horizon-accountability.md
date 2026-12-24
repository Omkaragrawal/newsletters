---
title: "The Sequence Radar #803: Last Week in AI: Anthropic and OpenAI's Battle for the Long Horizon, Goodfire and LayerLens Push AI Accountability"
source: "TheSequence"
date: 2026-02-08
topic: ml-fundamentals
tags: [ai-news, coding-agents, agent-evals, llm-as-judge, reinforcement-learning, ai-research]
link: "https://thesequence.substack.com/p/the-sequence-radar-803-last-week"
gmail_thread: "19c3d2b30ce33a19"
---

## Summary

The editorial covers the first week of February 2026: OpenAI's GPT-5.3-Codex, which OpenAI says its engineers used to debug its own training and deployment, and Anthropic's Claude Opus 4.6 with a one-million-token context window and "adaptive thinking" that decides when to reason harder. It also covers Goodfire's $150M Series B for interpretability (its Ember platform maps and edits model internals) and the author's own company LayerLens launching "agent-as-a-judge" evals for long tool-using trajectories. The research section summarises six papers on verifiable coding environments, multimodal agents, automated ML research, likelihood rewards, a trillion-parameter omni-modal model and imitation learning; the radar lists the week's funding rounds.

## Key takeaways

- Coding-agent training data can be scaled automatically: SWE-Universe builds over 800,000 executable environments from GitHub pull requests, using a building agent plus a "hacking detector" so tasks can only be solved by running code, not by string matching.
- The log-probability of a reference answer works as a general reward for RL fine-tuning, matching binary correctness rewards on verifiable maths and also handling long-form answers that have no checker, while improving perplexity.
- Evaluating agents needs to judge the whole trajectory (tool calls, database writes, reasoning across 50 or so steps), not just the final answer; "agent-as-a-judge" is the editorial's term for that (the author co-founded the vendor, so read it as a pitch).
- Budget-aware search matters when every experiment is expensive: Google's MARS uses Monte Carlo tree search that weighs model quality against training cost, plus a reflective memory of past runs.
- One pre-training run can yield a whole family of model sizes: Baidu's ERNIE 5.0 "elastic training" produces sub-models with different size and efficiency trade-offs.
- Predictive inverse dynamics (predict the future state, then choose the action) is more sample-efficient than plain behaviour cloning, by up to 5x in 2D navigation and 66 percent in a 3D game.

## Links

### AI research

- [SWE-Universe: Scale Real-World Verifiable Environments to Millions](https://arxiv.org/abs/2602.02361) — Qwen team framework that turns GitHub PRs into 800,000+ verifiable environments for training and evaluating coding agents. (not read: fetch limit)
- [Kimi K2.5: Visual Agentic Intelligence](https://www.kimi.com/blog/kimi-k2-5) — Open multimodal model trained jointly on text and vision with RL, plus an "Agent Swarm" mode that runs sub-agents in parallel to cut latency. (not read: fetch limit)
- [MARS: Modular Agent with Reflective Search for Automated AI Research](https://arxiv.org/abs/2602.02660) — Google Cloud AI Research's budget-aware MCTS agent with a design, decompose, implement pipeline and comparative reflective memory. (not read: fetch limit)
- [Likelihood-Based Reward Designs for General LLM Reasoning](https://arxiv.org/abs/2602.03979) — Meta FAIR study showing log-probability of reference answers is a robust reward across verifiable and non-verifiable tasks. (not read: fetch limit)
- [ERNIE 5.0 Technical Report](https://arxiv.org/abs/2602.04705) — Baidu's trillion-parameter unified autoregressive model for text, image, video and audio, with elastic training that yields several sub-model sizes. (not read: fetch limit)
- [When does predictive inverse dynamics outperform behavior cloning?](https://arxiv.org/abs/2601.21718) — Microsoft, Mila and Tsinghua analysis of the bias-variance trade-off that makes PIDM more sample-efficient than behaviour cloning. (not read: fetch limit)

### AI tech releases

- [Introducing Claude Opus 4.6](https://www.anthropic.com/news/claude-opus-4-6) — Anthropic's flagship model for coding and agentic work, with a 1M-token context window and adaptive thinking. (not read: fetch limit)
- [Introducing GPT-5.3-Codex](https://openai.com/index/introducing-gpt-5-3-codex/) — OpenAI's agentic coding model for long, multi-day tasks that users can steer mid-run, available in the Codex app and CLI. (not read: fetch limit)
- [Two new models](https://simonwillison.net/2026/feb/5/two-new-models) — Simon Willison's same-day notes on the Opus 4.6 and GPT-5.3-Codex releases (found by search; the issue linked the vendors' own posts). (not read: fetch limit)

### AI radar

The radar covers seed to Series H rounds for Sapiom (payments for AI agents, $15M), Fundamental (tabular foundation model NEXUS, $255M), Resolve AI (autonomous SRE, $1B valuation), ElevenLabs ($500M at $11B), Lotus Health, Linq (AI in iMessage, RCS and SMS), Goodfire, Accrual (accounting automation), Cerebras ($1B at $23B), a Hong Kong AI infrastructure fund, Oracle's $20-25B bond sale for AI cloud capacity, and Intel's move into data-centre GPUs. Its links were tracked redirects that could not be resolved.

## Packages and tools

- [Claude Opus 4.6](https://www.anthropic.com/news/claude-opus-4-6) — Anthropic model with 1M-token context and adaptive thinking · area: ai-llm
- [Codex CLI](https://github.com/openai/codex) — OpenAI's coding agent CLI that ships GPT-5.3-Codex · area: ai-llm
- [Kimi K2.5](https://huggingface.co/moonshotai/Kimi-K2.5) — Moonshot's open multimodal agentic model · area: ai-llm
- [Qwen3-Coder](https://github.com/QwenLM/Qwen3-Coder) — Qwen's open agentic coding models; the team released Qwen-Coder-Next for local development · area: ai-llm
- [Voxtral](https://huggingface.co/mistralai) — Mistral's speech-to-text family; Voxtral Transcribe 2 adds two new models · area: ai-llm
- [LayerLens](https://layerlens.ai/) — Evaluation platform launching agent-as-a-judge evals (the newsletter author is a co-founder) · area: ai-llm
- [Goodfire Ember](https://www.goodfire.ai/) — Interpretability platform for mapping and editing model internals · area: ai-llm

## Worth learning next

- Trajectory-level evals for a backend agent: log each tool call and DB write, then grade the whole run, not just the final answer.
- How to build execution-verified test tasks from your own repo's merged PRs, in the spirit of SWE-Universe, to benchmark coding agents on your codebase.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-803-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c3d2b30ce33a19)
