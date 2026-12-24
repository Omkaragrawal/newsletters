---
title: "How to Evaluate AI Fluency in Technical Interviews"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-03-29
topic: engineering-career
tags: [hiring, interviews, ai-interview, ai-assisted-coding, engineering-management]
link: "https://newsletter.eng-leadership.com/p/how-to-evaluate-ai-fluency-in-technical"
gmail_thread: "19d3ac7cc4737796"
---

## Summary

Guest author Hamid Moosavian (director of software engineering at Xe) argues that AI-resistant interview processes are outdated now that most developers use AI daily; the useful signal is how a candidate works with AI, not whether they can avoid it. He defines four fluency levels (avoidant, dependent, competent, advanced), lists the habits that separate strong users, and describes how Meta, Canva and Intuit let candidates use AI in an IDE while interviewers watch prompting, verification and reasoning. The piece ends with how to evaluate fluency in each interview format and how to weight it in a scorecard. The web post is paywalled part-way; this note is from the full email.

## Key takeaways

- Four levels: 0 avoidant (refuses AI), 1 dependent (accepts the first suggestion, can't debug it), 2 competent (uses AI for boilerplate, tests and refactors, reviews critically), 3 advanced (knows when not to use AI, uses it to probe edge cases, works fine without it).
- Strong habits: context-rich prompts (stack, file paths, constraints, expected status codes), small increments tested and committed often, line-by-line review, and security checks such as verifying package names, since up to 20% of AI suggestions reference packages that don't exist.
- Interview signal comes from process: giving context before prompting, iterating on suggestions, catching AI mistakes live and explaining reasoning independently; weak signals are accepting output unread and stalling when the AI is wrong.
- Use realistic tasks ("build an auth endpoint", "debug this performance issue") instead of isolated algorithm puzzles, provide the AI tools so you test fluency rather than tool access, and raise problem difficulty when AI is allowed.
- Add an AI-fluency row (1 avoids or misuses, 4 uses strategically and knows when not to) weighted 10-40% by seniority; system design, debugging and communication still dominate.
- For take-homes, assume heavy AI use and debrief on where AI helped and where the candidate overrode it.

## Links

- [96% of engineers don't fully trust AI output, yet only 48% verify it](https://newsletter.eng-leadership.com/p/96-engineers-dont-fully-trust-ai) — The earlier issue cited for rising AI adoption: Sonar's survey shows most engineers use AI daily, few fully trust it, and only about half always check AI-assisted code before committing. (summary from this repo's existing note on it)

## Packages and tools

- [Joi](https://www.npmjs.com/package/joi) — Schema validation library used in the example prompt for an Express.js registration endpoint. · area: data-validation
- [Express](https://www.npmjs.com/package/express) — Node.js web framework in the example prompt. · area: web-frameworks
- [GitHub Copilot](https://github.com/features/copilot) — AI pair programmer that candidates may use in AI-enabled interviews. · area: ai-llm
- [HackerRank](https://www.hackerrank.com/) — Assessment platform that can enable an AI assistant and show candidates' prompts. · area: testing
- [Codility](https://www.codility.com/) — Technical screening platform with an AI-assist option. · area: testing

## Worth learning next

- Practising AI-assisted live coding for your own interviews: narrate context, verify output, and explain where you override the tool.
- Package-hallucination ("slopsquatting") risks and how to verify dependencies suggested by AI in Node.js projects.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-to-evaluate-ai-fluency-in-technical
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d3ac7cc4737796)
