---
title: "The classified frontier"
source: "Exponential View (Azeem Azhar)"
date: 2026-04-15
topic: business-strategy
tags: [ai-governance, ai-industry, model-weights, distillation, geopolitics]
link: "https://www.exponentialview.co/p/the-classified-frontier"
gmail_thread: "19d908aa40fbc547"
---

## Summary

Azeem Azhar opens with OpenAI physically carrying o3's weights in locked briefcases to Los Alamos' air-gapped Venado supercomputer, as a reminder that AI capability is physical. After Anthropic's Mythos Preview found thousands of vulnerabilities across major operating systems and browsers, he argues that who controls frontier weights, and how, is now the central question in AI governance. His frame is "viscosity": creating frontier weights is slow and concentrated, but spreading and using them is nearly frictionless. The post's subtitle claims the US won't lose control of frontier AI but will choose who else gets access; the rest of the argument is behind the paywall.

## Key takeaways

- Viscosity mismatch: like nuclear weapons, frontier model creation is viscous (billions in compute, hundreds of thousands of GPUs for months, proprietary data, scarce talent, mostly US labs, China held back by chip export controls), so it is concentrated and in principle controllable.
- But weights are just files (Ethan Mollick printed GPT-1's as a book), open models trail the frontier by about six months, and API access lets anyone use frontier capability without holding the weights.
- Distillation closes the gap through use: Anthropic caught DeepSeek, Moonshot and MiniMax generating over 16 million Claude conversations to train their own models.
- So API access control becomes a security perimeter, and so far it has been routinely bypassed by swarms of fake accounts; the email's free part ends at "containment is no longer feasible".
- For engineers: model weights never leave the provider's servers when you call an API; classified or air-gapped deployments need the weights physically moved in.

## Links

- [Venado supercomputer](https://www.exponentialview.co/p/the-classified-frontier) — Los Alamos' classified, air-gapped machine that received o3's weights; tracking redirect only in the email. (not read: fetch limit)
- [Claude Mythos Preview](https://www.exponentialview.co/p/the-classified-frontier) — Anthropic's preview showing the model finding thousands of vulnerabilities across operating systems and browsers; tracking redirect only. (not read: fetch limit)
- [Mythos and the mispricing of everything (Exponential View)](https://www.exponentialview.co/p/mythos-and-the-mispricing-of-everything) — Azhar's Friday piece arguing Mythos collapses the line between capability and danger; filed as [its own note](../business-strategy/2026-04-10-exponentialview-mythos-mispricing-of-everything.md).
- [GPT-1's weights printed as a book (Ethan Mollick)](https://www.exponentialview.co/p/the-classified-frontier) — Mollick's stunt showing weights are just numbers that can be copied anywhere; tracking redirect only. (not read: fetch limit)
- [Anthropic on distillation by Chinese labs](https://www.exponentialview.co/p/the-classified-frontier) — Anthropic's report of DeepSeek, Moonshot and MiniMax generating 16M+ Claude conversations as training data; tracking redirect only. (not read: fetch limit)

## Worth exploring next

- Model distillation: how training on a stronger model's outputs works and why providers police it.
- Abuse prevention for public APIs at scale: account farms, rate limits and behavioural detection.

## Source

- Issue on the web: https://www.exponentialview.co/p/the-classified-frontier
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d908aa40fbc547)
