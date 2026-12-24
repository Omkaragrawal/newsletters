---
title: "AI made code easy. Trust is now the bottleneck."
source: "Branching Out (GitHub)"
date: 2026-07-21
topic: llm-usage
tags: [ai-code-review, code-review, github-copilot, testing]
link: ""
gmail_thread: "19f856b856e98606"
---

## Summary

GitHub's LinkedIn newsletter argues that with AI writing more code, the bottleneck has moved to reviewing and validating it, and the hardest part is spotting the tests and edge cases nobody wrote. It cites a study where developers were similarly confident in AI-generated test assertions whether they were right or wrong, then gives three ways to use Copilot during review: find missing tests, challenge hidden assumptions, and review for readability like a teammate would. The email version drops the example prompts, so only the advice survives here.

## Key takeaways

- Developers correctly judged 74% of correct AI-generated assertions but only 49% of incorrect ones, with similar confidence in both, so confidence is a poor signal of whether AI output is right.
- A PR can pass every test and still break in production because the test that mattered was never written; start review by asking what scenarios are untested, not just whether existing tests pass.
- Run an AI review (Copilot Code Review) on the PR before requesting a human review, aimed at edge cases and test gaps.
- Ask the assistant to list the assumptions baked into the implementation; missing tests usually trace back to an unstated assumption.
- Code is done when another developer can understand it: review naming, structure and clarity, not only correctness.

## Links

- [Review AI-generated code (GitHub Docs)](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) — GitHub's checklist: run builds, tests and CodeQL/Dependabot first, check the change fits requirements and conventions, reject code that would take longer to fix than rewrite, verify suggested packages exist and are maintained, watch for hallucinated APIs and for tests that were deleted or skipped instead of fixed, and pair human review with CI checks.
- [AI made code easy. Trust is now the bottleneck. (LinkedIn)](https://www.linkedin.com/pulse/ai-made-code-easy-trust-now-bottleneck-github-1s8ac) — The full article on LinkedIn, which includes the example Copilot prompts missing from the email. (not read: failed)

## Packages and tools

- [GitHub Copilot code review](https://github.com/features/copilot) — AI reviewer run on a pull request to flag missing edge cases, test gaps and clarity issues. · area: ai-llm
- [CodeQL](https://codeql.github.com/) — Static analysis for finding vulnerabilities in code, recommended as a first check on AI output. · area: security
- [Dependabot](https://github.com/dependabot) — Dependency update and vulnerability alerts for checking packages AI suggests. · area: security

## Worth learning next

- Mutation testing (for example Stryker for Node.js) to measure whether tests would actually catch a wrong change.
- A team review checklist for AI-written PRs: assumptions, untested paths, dependency sanity, deleted or skipped tests.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f856b856e98606)
