---
title: "Community Wisdom – December 2026"
source: "Refactoring"
date: 2026-12-04
topic: engineering-career
tags: [engineering-leadership, simplification, ai-agents, team-practices]
link: "https://refactoring.fm/p/community-wisdom-december-2026"
gmail_thread: "1a240ba982cc1ab2"
---

## Summary

The monthly roundup of the Refactoring community's sessions, themed on simplification. Engineering leaders discussed cleaning up the growing volume of code, docs and messages produced with agentic coding, spotting tools that quietly add maintenance burden, and what they stopped doing this year. It also shares AI workflow tips from the AI Club and a review of the book Wiring the Winning Organization.

## Key takeaways

- When pruning docs and code, ask why something is no longer needed: is it wrong, stale, or at the wrong altitude? Roll it up for the right audience instead of just deleting, because LLMs will keep pulling outdated context back in.
- Red flags that a "simplifying" tool added complexity: it needs its own recurring meeting, every incident starts by checking whether it caused it, and it keeps collecting exceptions as other teams adopt it.
- Making "suggest a removal" part of the job makes experiments feel safer because rollback is easier.
- Give agents goals rather than step-by-step instructions; they can find alternate routes (e.g. a browser when no API exists).
- Let agents act freely on reversible actions, but keep irreversible ones such as outgoing communication as drafts a human edits and sends.
- "Slowification" from the book: separate planning, practice and performance, which also gives teams language to justify planning time to executives.

## Links

### Book review

- [Wiring the Winning Organization](https://itrevolution.com/product/wiring-the-winning-organization/) — Publisher page for Gene Kim and Steven J. Spear's book, which argues organisations win by slowifying, simplifying and amplifying so problem-solving moves from high-risk to low-risk settings, backed by case studies and practical methods.
- [Microservices are your last resort — with Sam Newman](https://refactoring.fm/p/microservices-should-be-your-last) — Podcast episode 77 with Sam Newman, author of Building Microservices and Building Resilient Distributed Systems, on a decade of helping teams split systems and often talking them out of it; the issue links it for its overlap with the book's ideas on modularisation. (paid post; only the public intro was read)

## Packages and tools

- [Claude](https://claude.ai/) — Anthropic's assistant; the AI Club example used its artifacts to build two throwaway mini apps in a few minutes each. · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent; one member gave it access to a self-hosted setup and saw deploys drop from 15 minutes to two. · area: ai-llm

## Worth learning next

- Set a documentation archiving policy for your team so stale docs do not pollute AI agents' context.
- Read Wiring the Winning Organization (Gene Kim and Steven J. Spear) for its ideas on slowification and modularisation.

## Source

- Issue on the web: https://refactoring.fm/p/community-wisdom-december-2026
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a240ba982cc1ab2)
