---
title: "How I AI: How a solo founder used Codex and ChatGPT to launch a fashion brand without engineers"
source: "Lenny's Newsletter (How I AI)"
date: 2026-08-17
topic: llm-usage
tags: [codex, chatgpt, solo-founder, agent-workflows, specs, image-generation]
link: "https://www.lennysnewsletter.com/p/how-i-ai-how-a-solo-founder-used"
gmail_thread: "1a0104858d66ada1"
---

## Summary

A How I AI episode with Yana Welinder, solo founder of the AI-native fashion brand Yana Bana, who runs the business with no engineering team. She turns hand-drawn sketches into realistic product images with ChatGPT, has Codex drive the professional 3D fashion tool CLO to make 3D-printable CAD files, researches and contacts manufacturers with deep research, and built an e-commerce site with voting and payments. The issue lists seven takeaways and links four written workflow guides. Sponsor slots are left out.

## Key takeaways

- The prompt is the spec: a detailed "fashion prompt" (silhouette, how the fabric moves, even how it sounds) written before any generation gives far better results; clearly defining "good" helps both AI and people deliver.
- Agents can operate specialised software you never learned: Codex drove CLO to produce CAD files for 3D printing. The pattern is AI as the orchestration layer and purpose-built software as the executor, so SaaS gains a new kind of user rather than disappearing.
- For work with a specific vision, faithfulness beats impressiveness: the image model that stays closest to the sketch is more useful than one that makes something beautiful but generic.
- Removing a hidden bottleneck (here, heavy CAD prep) makes previously impractical ideas worth doing; similar bottlenecks exist in most industries.
- Voice-first, asynchronous work stretches one person's day: start a deep research task, do physical work, then continue by voice.
- Under uncertainty, run humans and AI in parallel on the same problem (patternmakers and Codex on sewing patterns) and keep the better result.

## Links

- [Workflows for an AI-Native Fashion Brand (ChatPRD)](https://www.chatprd.ai/how-i-ai/workflows-for-an-ai-native-fashion-brand) — Overview of her three workflows: a fashion-prompt spec guiding ChatGPT image generation for product and runway visuals; Codex driving CLO 3D for printable garment files, tested in parallel against human patternmakers; and AI as a technical co-founder for sourcing manufacturers with deep research, drafting outreach, building the Vercel- and GitHub-hosted site with Codex and Stripe, and checking vote counts by voice.
- [How to Use AI for Fashion Design and Visualization (ChatPRD)](https://www.chatprd.ai/how-i-ai/workflows/how-to-use-ai-for-fashion-design-and-visualization) — Step-by-step guide to going from a sketch and a detailed prompt spec to realistic product images. (not read: fetch limit)
- [How to Build and Run an E-Commerce Business with AI as a Technical Co-Founder (ChatPRD)](https://www.chatprd.ai/how-i-ai/workflows/how-to-build-and-run-an-e-commerce-business-with-ai-as-a-technical-co-founder) — Guide to building the shop site with voting and payments and handling sourcing and outreach with AI. (not read: fetch limit)
- [How to Prototype Complex Garments Using AI and 3D Modeling (ChatPRD)](https://www.chatprd.ai/how-i-ai/workflows/how-to-prototype-complex-garments-using-ai-and-3d-modeling) — Guide to having Codex operate CLO 3D to prepare sculptural garments for 3D printing. (not read: fetch limit)

## Packages and tools

- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, used here to operate CLO 3D and build the site · area: ai-llm
- [ChatGPT](https://chatgpt.com) — Used for image generation (Images 2.0) from sketches and for deep research on manufacturers · area: ai-llm
- [CLO 3D](https://www.clo3d.com) — Professional 3D garment design software, driven by Codex to make CAD files · area: utilities
- [Stripe](https://stripe.com) — Payments for the brand's e-commerce site · area: utilities
- [Vercel](https://vercel.com) — Hosting for the site, deployed from GitHub · area: devops-infra

## Worth learning next

- Writing specs as prompts: define success criteria up front before asking an agent for code or designs.
- Letting a coding agent drive existing CLIs and tools (via MCP or scripts) instead of rebuilding their features.
- Adding Stripe payments to a small Node.js or Next.js site.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-how-a-solo-founder-used
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0104858d66ada1)
