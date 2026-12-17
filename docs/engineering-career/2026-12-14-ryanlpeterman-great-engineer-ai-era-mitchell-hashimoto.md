---
title: "How To Be A Great Engineer In The AI Era | Mitchell Hashimoto"
source: "The Peterman Pod"
date: 2026-12-14
topic: engineering-career
tags: [ai-assisted-engineering, code-review, agent-orchestration, fundamentals, performance]
link: "https://www.developing.dev/p/e079-mitchell-hashimoto"
gmail_thread: "1a274e053862c533"
---

## Summary

Ryan Peterman interviews Mitchell Hashimoto (HashiCorp co-founder, creator of Ghostty) on writing software with today's AI. Hashimoto decides how much AI-written code to read by how well specified and verified it is, runs dozens of agents through an orchestrator that splits work into small reviewable tasks, and argues that human judgment, product empathy and computer fundamentals are what stay valuable. The episode also covers how terminals, shells and PTYs fit together and the PTY read trick that doubled Ghostty's throughput.

## Key takeaways

- Worth reading for a concrete, senior answer to "should I still read AI code?": skip reading only where the spec is clear and a strong verification suite (tests, reference implementations, fuzzing) checks behaviour; review everything in low-level, critical code, where he finds a real logic problem in nearly every AI change.
- His agent workflow: an orchestrator model writes a plan of up to 100+ tasks, each sized to be human-reviewable as an atomic commit, dispatches them to worktrees across machines, and after he accepts a task a second agent runs an adversarial review before the branch is created.
- Throwaway code is fine for proofs of concept: an idea that used to need a three-week demo should be prototyped in an afternoon; production code still gets time and care.
- "AI psychosis" is miscalibrated judgment: always favouring fast recovery over avoiding failures, or shipping things that work but feel bad to use. Building the system that keeps producing good outcomes is still the hard part.
- Models are very senior technically but weak on user empathy (extra config steps, awkward onboarding), so delegating to them is a management skill: decide what needs your attention instead of micromanaging everything.
- Advice for new engineers: learn first principles (how computers, networks and operating systems work) and get very good at driving agents. Language choice matters less now; beginners should pick a large-ecosystem language.
- Performance lesson: macOS and Linux hand PTY data over in 1,024-byte reads regardless of buffer size; a dedicated reader thread with the right hand-off structure and busy-loop timings removed the syscall overhead and doubled all terminal workloads.

## Links

- [How To Be A Great Engineer In The AI Era | Mitchell Hashimoto](https://www.developing.dev/p/e079-mitchell-hashimoto) — The episode page with the full transcript, read from the email. The guest link, podcast-app links and timestamp links are tracking redirects that could not be resolved, so they are not listed separately.

## Packages and tools

- [Ghostty](https://github.com/ghostty-org/ghostty) — Hashimoto's terminal emulator (libghostty underneath), where all AI changes still get human review and the PTY read change doubled throughput. · area: cli-terminal
- [tmux](https://github.com/tmux/tmux) — Terminal multiplexer used to explain the layers of terminal, shell, SSH and one PTY per pane. · area: cli-terminal
- [Terraform](https://developer.hashicorp.com/terraform) — HashiCorp's infrastructure-as-code tool, his example of infrastructure software built to be pleasant for people as well as machines. · area: devops-infra
- [Zig](https://ziglang.org/) — Systems language Ghostty is written in, chosen over Rust because he enjoys writing it. · area: runtime
- [Odin](https://odin-lang.org/) — Niche language his company's Windows client is written in; his point is that fundamentals matter more than the language. · area: runtime

## Worth learning next

- How PTYs, shells and terminals interact (and what SSH and tmux add), as grounding for debugging CLI tools and containers.
- A review policy for AI-written code based on how well each area is specified and tested.

## Source

- Issue on the web: https://www.developing.dev/p/e079-mitchell-hashimoto
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a274e053862c533)
