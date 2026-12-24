---
title: "CODE Magazine - New Issue Notification (September/October 2026)"
source: "CODE Magazine"
date: 2026-08-29
topic: ai-engineering
tags: [fine-tuning, local-llms, multi-agent, dotnet, webassembly, azure]
link: "https://codemag.com/Magazine/Issue/SepOct26"
gmail_thread: "1a04c62128c1cca9"
---

## Summary

CODE Magazine's notice that its September/October 2026 issue is out. The issue leans on practical AI: vibe coding locally with Google's Gemma models, a fine-tuning roadmap that runs from feature extraction up to LoRA, and orchestrating multiple agents in C#. Two pieces argue for discipline, one that AI cannot replace engineering judgement and one on planning Azure migrations deliberately across the Well-Architected Framework's five pillars, and a closing article shows WebAssembly with .NET for portable, fast apps in the browser, on the server and elsewhere. The mail's CODE Consulting AI briefing promo is left out.

## Key takeaways

- Fine-tuning is a ladder, not one technique: start with frozen features (feature extraction), move to partial or full fine-tuning, and use LoRA adapters when you need task adaptation without retraining or storing full model copies.
- Small open models like Gemma make fully local AI-assisted coding practical, which keeps code and prompts on the machine.
- A cloud migration should be checked against all five Well-Architected pillars (reliability, security, cost optimisation, operational excellence, performance efficiency), not just lifted and shifted.
- WebAssembly lets the same compiled .NET code run in the browser and on servers, a portability option beyond containers.

## Links

- [CODE Magazine 2026 September/October issue](https://codemag.com/Magazine/Issue/SepOct26) — Table of contents with the local Gemma vibe-coding, fine-tuning roadmap, C# multi-agent orchestration, engineering judgement, Azure Well-Architected migration and WASM with .NET articles. (not read: fetch limit)

## Packages and tools

- [Gemma](https://ai.google.dev/gemma) — Google's open-weight model family, used for local vibe coding. · area: ai-llm
- [LoRA (PEFT)](https://github.com/huggingface/peft) — Parameter-efficient fine-tuning library implementing LoRA adapters. · area: ai-llm
- [Azure Well-Architected Framework](https://learn.microsoft.com/azure/well-architected/) — Microsoft's five-pillar guidance for designing and migrating cloud workloads. · area: devops-infra

## Worth learning next

- Try a LoRA fine-tune of a small open model on a narrow task and compare it with prompting alone.
- Review one of your AWS services against the equivalent Well-Architected pillars; the AWS framework uses the same idea.

## Source

- Issue on the web: https://codemag.com/Magazine/Issue/SepOct26
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a04c62128c1cca9)
