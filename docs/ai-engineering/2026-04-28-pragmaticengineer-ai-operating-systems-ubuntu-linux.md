---
title: "How will AI change operating systems? Part 1: Ubuntu and Linux"
source: "The Pragmatic Engineer"
date: 2026-04-28
topic: ai-engineering
tags: [local-llm, ai-hardware, linux, cuda, sandboxing, developer-tools]
link: "https://newsletter.pragmaticengineer.com/p/ubuntu-and-ai"
gmail_thread: "19dd480b39954122"
---

## Summary

A deep dive with Canonical's VP of Engineering on how AI is changing Ubuntu. Canonical's main bet is hardware enablement rather than bolting AI features into the OS: full support for GPUs, NPUs and DPUs, day-one support through partnerships with NVIDIA, AMD and Intel, and builds tuned for newer CPU instruction-set levels. The article also covers the local-first bet ("inference snaps"), early ideas for OS-level agent workflows and sandboxing, Canonical's engineering culture around AI, and what Arch, Omarchy and Red Hat are doing. The email cuts off at section 4; the rest is in the web version.

## Key takeaways

- The OS's best contribution to AI is boring: make the accelerator hardware work at full speed and make driver/toolkit setup trivial, without blurring OS and application features.
- Ubuntu now packages the full CUDA toolkit in its own repositories, turning a fragile multi-step install (Python, CUDA and driver version matching) into one `apt install`; 26.04 LTS packages NVIDIA CUDA, AMD ROCm and Intel OpenVINO together.
- NVIDIA dropped its custom DGX OS and now ships plain Ubuntu, including on the ARM64 DGX Spark workstation.
- NPU speed is quoted in TOPS = 2 x MAC units x frequency / 1 trillion, usually at peak frequency; NPUs suit low-power local inference such as dictation, background blur and small summarisation models.
- Ubuntu now publishes x86-64-v3 builds so newer CPUs can use instructions like AVX-512 that a v1 baseline ignores; the cost is building every package several times and teaching apt and schedulers to pick the right variant.
- Canonical encourages AI tool experimentation but sets no targets for token usage or share of AI-written code.

## Links

- [How will AI change operating systems? Part 2: Windows](../llm-usage/2026-09-22-pragmaticengineer-ai-operating-systems-windows.md) — The follow-up issue on Windows, already in this knowledge base.

The issue's other links (Canonical's CES 2026 Vera Rubin announcement, the Ubuntu 26.04 LTS page, NVIDIA Blackwell, RTX, AMD Instinct MI300 and Radeon, Qualcomm's TOPS explainer, the apt docs) arrive only as tracking redirects, so they are not listed here; the web version has them.

## Packages and tools

- [CUDA Toolkit](https://developer.nvidia.com/cuda-toolkit) — NVIDIA's GPU computing toolkit, now packaged in Ubuntu's repositories · area: ai-llm
- [ROCm](https://github.com/ROCm/ROCm) — AMD's GPU compute stack, natively supported in Ubuntu with up to 15 years of maintenance under Ubuntu Pro · area: ai-llm
- [OpenVINO](https://github.com/openvinotoolkit/openvino) — Intel's inference toolkit shipped with Ubuntu · area: ai-llm
- [Omarchy](https://github.com/basecamp/omarchy) — Opinionated Arch-based setup that makes installing AI tools easy · area: devops-infra
- [Windows Subsystem for Linux](https://github.com/microsoft/WSL) — Runs Linux on Windows; discussed for its popularity with developers · area: devops-infra

## Worth learning next

- Running a local model on your own machine (quantisation choices, GPU vs NPU vs CPU) for offline dev workflows.
- Pinning CUDA, driver and Python versions in Docker images for GPU workloads.
- OS-level sandboxing options for running coding agents safely.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/ubuntu-and-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dd480b39954122)
