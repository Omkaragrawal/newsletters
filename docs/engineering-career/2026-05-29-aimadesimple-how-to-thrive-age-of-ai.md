---
title: "How to Thrive in the Age of AI"
source: "Artificial Intelligence Made Simple"
date: 2026-05-29
topic: engineering-career
tags: [ai-era, career-growth, deep-learning, defensibility, ai-jobs, learning]
link: "https://www.artificialintelligencemadesimple.com/p/how-to-thrive-in-the-age-of-ai"
gmail_thread: "19e7288b627441f5"
---

## Summary

Devansh reviews James Wang's book *What You Need to Know About AI* and mixes it with his own views on startup moats. The argument starts from how deep learning works: layers act as lossy compression, so networks generalise by throwing details away. That makes them strong inside their training distribution ("bounded variation") and confidently wrong outside it. From there the piece answers three questions: whose job is at risk, what makes an AI startup defensible, and how to tell when AGI is close. It ends with a practical plan for building real expertise when AI lets juniors skip the grunt work.

## Key takeaways

- The useful career test: if a smart beginner with ChatGPT and unlimited patience could produce work your client would accept, your expertise is not deep enough yet. Value is moving to people who can tell a plausible answer from a correct one (Wang's "oracles").
- Deep learning generalises because it forgets. That same property makes it a poor fit for exact retrieval, strict logic or small tabular datasets, where it produces well-shaped but wrong answers. Mix in classical methods and retrieval there.
- Hallucination rates stay high even in retrieval-backed products: the piece cites a Stanford RegLab study with 17% for Lexis+ AI and 33% for Westlaw's AI research tool, and 100 fabricated citations missed in 53 accepted NeurIPS 2025 papers.
- Wang's moat framework: models are effectively open and compute is just capital, so the lasting moat is data with friction (physical-world data that is slow and costly to collect). Devansh adds that a real moat comes from changing the unit of value, such as moving coding from autocomplete to repo-scale delegation, which incumbents struggle to copy.
- AGI framing through Pearl's ladder of causation: deep learning owns association, fakes intervention only when it is in the data, and cannot do genuine counterfactual reasoning.
- To build expertise with AI, "engineer your own friction": do the work first and compare with the AI, keep an error log of where AI fails in your domain, use AI on problems at the edge of your skill, seek human pushback in communities, and study the historical failures behind best practices.

## Links

- What You Need to Know About AI (James Wang) — The book under review, by a former Bridgewater analyst turned deep-tech VC; the email links it only through a Substack redirect. (not read: failed)
- [Understanding deep learning requires rethinking generalization (Zhang et al.)](https://arxiv.org/abs/1611.03530) — The experiment where standard networks memorise randomly labelled data perfectly, yet generalise on real data, which the piece uses to show memorisation capacity is not the issue. (not read: fetch limit)
- [Opening the Black Box of Deep Neural Networks via Information (Shwartz-Ziv and Tishby)](https://arxiv.org/abs/1703.00810) — The information-bottleneck paper describing a fitting phase followed by a compression phase in training, the basis for "learning by forgetting". (not read: fetch limit)
- Earlier AI Made Simple pieces on mixing deep learning with other techniques, on why incumbents fail to crush paradigm-shifting startups, on diffusion models and counterfactual reasoning, a Latent Space Reasoning repository, and "How to learn AI (or anything technical) in 2025" are linked only through Substack redirects. (not read: failed)

## Worth learning next

- Keep an error log of where coding agents get your backend code wrong (concurrency, idempotency, money handling) and use it to decide what to review by hand.
- When deep learning is the wrong tool: exact retrieval, rules engines and classical models for tabular data next to LLM features.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/how-to-thrive-in-the-age-of-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e7288b627441f5)
