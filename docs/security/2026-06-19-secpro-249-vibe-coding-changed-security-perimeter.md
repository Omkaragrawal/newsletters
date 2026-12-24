---
title: "#249: Vibe Coding Changed the Security Perimeter"
source: "SecPro"
date: 2026-06-19
topic: security
tags: [appsec, vibe-coding, guardrails, supply-chain-security, ai-coding-agents]
link: "https://secpro.substack.com/p/249-vibe-coding-changed-the-security"
gmail_thread: "19ee0a3f3be6c273"
---

## Summary

Part one of SecPro's "How Cybersecurity Changed in 2026" series argues that AI-assisted "vibe coding" broke the old AppSec model, where humans wrote code and security reviewed it. Code now appears far faster than manual review can scale, models reproduce insecure patterns from their training data, outputs vary between similar prompts, and authorship and intent are harder to trace. The response the piece describes is to shift left once more: security teams design the guardrails, rule files, approved workflows and policy-aware environments that shape what the AI generates, and treat generated code as a supply-chain problem.

## Key takeaways

- If code is produced ten times faster, review does not become ten times faster; security has to move from inspecting output to constraining how code is generated.
- Treat AI-generated code as supply chain: track which tools, models and prompts produced it, because ownership and the reasons behind a design choice are otherwise lost.
- Prompts and agent rule files are security artefacts: a shared rule set (approved auth methods, crypto libraries, dependency limits) applied to every AI-assisted project gives consistency across teams.
- LLM output is probabilistic, so two developers asking for the same feature can get different code; governance that relied on repeatable implementations needs automated checks instead.
- AI projects pull in more third-party packages, so software composition analysis and dependency monitoring matter more, not less.
- The AppSec role shifts from reviewer to designer of the development workflow, often built with platform engineering and wired into agents through MCP access to policies and vulnerability data.

## Links

### Further reading

- [Giving AppSec a Seat at the Vibe Coding Table](https://semgrep.dev/blog/2025/giving-appsec-a-seat-at-the-vibe-coding-table) — Semgrep on bringing security tooling into AI-assisted development instead of reviewing after the fact. (not read: fetch limit)
- [Safer Vibe Coding Through Security Rule Files](https://wiz.io/blog/safer-vibe-coding-rules-files) — Wiz Research on writing rules files that steer coding assistants toward secure code. (not read: fetch limit)
- [Secure Software Development Framework (SSDF)](https://csrc.nist.gov/Projects/SSDF) — NIST's set of secure development practices (SP 800-218) that the piece points to for process-level controls. (not read: fetch limit)
- [Use AI securely and responsibly](https://docs.cloud.google.com/architecture/framework/security/use-ai-securely-and-responsibly) — Google Cloud Architecture Framework guidance on securing AI systems and their use. (not read: fetch limit)

## Packages and tools

- [Semgrep](https://semgrep.dev/) — Static analysis that can run as a guardrail on AI-generated code, including through MCP. · area: security

## Worth learning next

- Writing a security rules file (CLAUDE.md or Cursor rules) for a Node.js codebase: auth, secrets, input validation, dependency policy.
- Software composition analysis in CI for npm projects (lockfile audits, provenance).

## Source

- Issue on the web: https://secpro.substack.com/p/249-vibe-coding-changed-the-security
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ee0a3f3be6c273)
