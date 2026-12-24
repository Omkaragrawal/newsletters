---
title: "This week on How I AI: How to build your own AI developer tools with Claude Code"
source: "How I AI (Lenny's Newsletter)"
date: 2026-02-09
topic: llm-usage
tags: [claude-code, agent-skills, ai-code-review, visual-planning, ai-workflow]
link: "https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-how-to-build"
gmail_thread: "19c432afa390816e"
---

## Summary

Weekly episode summary from the How I AI podcast with CJ Hess, an engineer at Tenex who says models now write over 90% of his front-end code. He demos Flowy, a small tool he built that turns Claude's ASCII plans into interactive flowcharts and UI mockups, and shows how custom skills teach Claude to emit Flowy's JSON. He then has a second model, GPT-5.2 Codex, review Claude's diff, and argues that the generate-with-one, review-with-another pattern beats either model alone.

## Key takeaways

- Model-vs-model review: build with one model (Claude, which he finds more steerable and better at grasping intent), then have a second model (Codex) review the diff against the plan for mismatches, code smells and a cleaner refactor; separate real defects from optional cleanup before applying fixes and rerunning tests.
- Visual plans cut review effort: even when an ASCII plan holds the same information, editing a flowchart or mockup is much easier to judge. Once the diagrams were right, one instruction ("build this from the flowcharts and mockups") produced a working feature in minutes.
- Skills make custom tools compound: a `skill.md` describing Flowy's JSON schema, styles and examples (separate skills for flowcharts and mockups) lets Claude generate valid input, and the skills evolve with the tool.
- Concrete example: he changed a spinning-wheel animation from 3 to 4 seconds in the visual timing diagram rather than in code, and Claude carried the change through.
- He runs Claude with permissions bypassed (an alias named "Kevin") and relies on Git as the safety net; that is only viable with frequent commits and easy rollback.

## Links

- [CJ Hess on building custom dev tools and model-vs-model code reviews](https://www.chatprd.ai/how-i-ai/cj-hess-tenex-custom-dev-tools-and-model-vs-model-code-reviews) — Written walkthrough of the episode: Flowy renders JSON as interactive flowcharts, a skill file defines its schema so Claude outputs it correctly, flowcharts and mockups drive the build, and Codex then reviews the git diff and applies the fixes it suggests.
- [Implement model-vs-model AI code reviews for quality control](https://www.chatprd.ai/how-i-ai/workflows/implement-model-vs-model-ai-code-reviews-for-quality-control) — Step list: one model builds from the plan to a working diff, a second reviews the diff against the plan for correctness, smells and design, you sort defects from optional cleanup, then the reviewer applies approved fixes and tests are rerun.
- [Develop features with AI using custom visual planning tools](https://www.chatprd.ai/how-i-ai/workflows/develop-features-with-ai-using-custom-visual-planning-tools) — Step list: have the agent draw user-flow and timing diagrams, edit them in a visual tool until right, generate mockups from them, build the feature, then check the build against each artifact.

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent, used here for generation and with custom skills · area: ai-llm
- [OpenAI Codex](https://openai.com/codex/) — OpenAI's coding agent, used here as the reviewer of Claude's diffs · area: ai-llm

## Worth learning next

- Write a Claude Code skill for one of your own internal formats (an OpenAPI fragment, a Kafka topic config, a runbook) and see whether generations get more consistent.
- Add a cross-model review pass to a Node.js PR and compare its findings with your usual human review.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-how-to-build
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c432afa390816e)
