---
title: "This week on How I AI: How Microsoft's AI VP automates everything with Warp"
source: "How I AI (Lenny's Newsletter)"
date: 2026-03-23
topic: llm-usage
tags: [cli-tools, automation, ai-workflow, azure]
link: "https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-how-microsofts"
gmail_thread: "19d1b3eb29f705e9"
---

## Summary

The weekly How I AI episode mail features Marco Casalaina, VP of Core AI Products at Microsoft, showing how he uses the Warp AI terminal, Microsoft 365 Copilot and ChatGPT to spin up throwaway "micro-agents" for chores: Azure role administration, scanning and merging two-sided documents, compressing video and scheduling meetings. The mail lists the episode's takeaways and links four step-by-step workflow write-ups.

## Key takeaways

- Ad hoc agents ("unnamed agents created on the fly") replace permanent workflows for one-off jobs: describe the task, let the agent run, then throw it away. The line between using and building agents is blurring.
- An AI terminal plus CLI tools is often a better interface than a GUI for complex systems such as Azure permissions, which are hard to design screens for.
- Hardware is reachable too: Warp drove a scanner through the NAPS2 CLI to scan, flip pages and merge PDFs.
- Ask the agent to diagnose before acting: it found a 1.7 GB video's excess bitrate and resolution and re-encoded it with FFmpeg to 13 MB with acceptable quality.

## Links

The mail's links are tracking redirects; the workflow write-ups below appear as plain URLs in the mail.

- [How Microsoft's AI VP automates everything with 5 micro-agent workflows (ChatPRD)](https://www.chatprd.ai/how-i-ai/microsofts-ai-vp-automates-everything-with-5-micro-agent-workflows) — Episode write-up covering all five workflows. (not read: fetch limit)
- [How to create an automated meeting scheduler with Microsoft 365 Copilot](https://www.chatprd.ai/how-i-ai/workflows/how-to-create-an-automated-meeting-scheduler-with-microsoft-365-copilot) — Step-by-step for using Copilot to find times and schedule meetings. (not read: fetch limit)
- [How to scan and merge two-sided documents into a single PDF with AI](https://www.chatprd.ai/how-i-ai/workflows/how-to-scan-and-merge-two-sided-documents-into-a-single-pdf-with-ai) — Driving a scanner from the terminal with NAPS2 and interleaving front and back pages. (not read: fetch limit)
- [How to automate Azure user role management with AI in the terminal](https://www.chatprd.ai/how-i-ai/workflows/how-to-automate-azure-user-role-management-with-ai-in-the-terminal) — Using an AI terminal and the Azure CLI to grant and audit role assignments. (not read: fetch limit)

## Packages and tools

- [Warp](https://www.warp.dev/) — AI-enabled terminal that runs agents over local CLI tools. · area: cli-terminal
- [NAPS2](https://github.com/cyanfish/naps2) — Document scanning app with a command-line interface. · area: cli-terminal
- [FFmpeg](https://ffmpeg.org/) — Audio/video conversion CLI used to re-encode the oversized video. · area: cli-terminal
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/) — Command-line tool for Azure administration, here driven by the agent for role management. · area: devops-infra
- [Microsoft 365 Copilot](https://www.microsoft.com/en-us/microsoft-365/copilot) — Microsoft's assistant inside Office apps, used for meeting scheduling. · area: ai-llm

## Worth learning next

- Wrap repetitive AWS or Kubernetes admin tasks as prompts to a terminal agent over the AWS CLI or kubectl, with guardrails on destructive commands.
- When an ad hoc agent task recurs, turn it into a script or skill instead of re-prompting.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-how-microsofts
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d1b3eb29f705e9)
