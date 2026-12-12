---
title: "Software engineering at Google & CS education with Titus Winters"
source: "The Pragmatic Engineer"
date: 2026-10-29
topic: engineering-career
tags: [refactoring, code-review, testing, engineering-culture, developer-productivity]
link: "https://newsletter.pragmaticengineer.com/p/software-engineering-at-google-and"
gmail_thread: "1a187e684832988d"
---

## Summary

This podcast write-up with Titus Winters, lead author of "Software Engineering at Google", covers how a small Google team refactored a 250M-line C++ codebase without LLMs, why Google made automated tests mandatory, and how its readability review program worked at scale. Titus also discusses AI's mixed effect on productivity (more code and more outages but flat feature output) and argues that the undergraduate CS curriculum is badly outdated. It ends with advice for new engineers on using AI as a tool and standing out through deep, unusual projects.

## Key takeaways

- Large-scale refactoring recipe: parse every build target to an AST (via MapReduce), match exact call patterns, generate edits, let old and new APIs coexist, shard edits by directory, block reintroduction of the old pattern, then delete the old API.
- Google mandated a test with every change after Search fell to quarterly releases; test coverage later restored the cadence.
- Code review needs an owner (domain knowledge) and a readability-certified reviewer (language expertise); the readability program trained 10,000+ engineers at a time.
- "Fear is not an acceptable basis for engineering": if valuable changes can't be made safely, the codebase is unsustainable, so invest in safety nets.
- Engineers Titus talks to report code output up sharply, outages up about 30%, and features shipped flat; the bigger value of AI is enabling projects that were previously too ambitious.
- Testing and verification matter more than ever for new grads but are largely missing from CS curricula; grading prompts and tests may teach more than grading code.
- Treat AI as a tool you direct ("Andrew's axe"), and stand out by going deep on a passion project rather than chasing the same trends as everyone else.

## Links

### About the guest

- [Software Engineering at Google (O'Reilly)](https://www.oreilly.com/library/view/software-engineering-at/9781492082781/) — The O'Reilly listing for the book Titus Winters led, on how Google manages code, tests, reviews and change over time (summary from the article)
- [Software Engineering at Google: free online edition](https://abseil.io/resources/swe-book) — The free web edition of the same book, hosted on the Abseil site (summary from the article)
- [ClangFormat](https://clang.llvm.org/docs/ClangFormat.html) — Documentation for the clang-format code formatter, which exists thanks to work by Titus and his team (summary from the article)

### Mentions during the episode

- [QBasic](https://en.wikipedia.org/wiki/QBasic) — Wikipedia entry for the beginner BASIC environment Titus started programming with (summary from the article)
- [Universal Plug and Play](https://en.wikipedia.org/wiki/Universal_Plug_and_Play) — Wikipedia entry on the UPnP device-discovery protocols he worked with early in his career (summary from the article)
- [Remote procedure call](https://en.wikipedia.org/wiki/Remote_procedure_call) — Wikipedia entry on RPC, mentioned in his early systems work (summary from the article)
- [Abstract syntax tree](https://en.wikipedia.org/wiki/Abstract_syntax_tree) — Wikipedia entry on ASTs, the representation Google's refactoring tools parsed every build target into (summary from the article)
- [MapReduce](https://en.wikipedia.org/wiki/MapReduce) — Wikipedia entry on the batch processing model Google used to parse the whole C++ codebase for large-scale changes (summary from the article)
- [Zero Token Architecture (Kelsey Hightower, PlatformCon)](https://www.youtube.com/watch?v=A7WFt2JQ5sg) — A PlatformCon talk by Kelsey Hightower referenced in the discussion of AI and platform engineering (summary from the article)
- [Google SRE books](https://sre.google/books/) — Google's free collection of Site Reliability Engineering books (summary from the article)
- [Craig Silverstein](https://en.wikipedia.org/wiki/Craig_Silverstein) — Wikipedia entry for Google's first employee, who appears in the story of Google's early engineering culture (summary from the article)
- [DORA](https://dora.dev) — The DevOps Research and Assessment programme and its delivery-performance research, cited on measuring productivity (summary from the article)
- [Postmortem culture: learning from failure](https://sre.google/sre-book/postmortem-culture/) — The SRE book chapter on blameless postmortems at Google (summary from the article)
- [The Psychology of Software Teams](https://www.amazon.com/dp/B0GQTCL1J4) — Cat Hicks' book on the human and psychological side of software teams (summary from the article)
- [Platform Engineering at Google](https://www.oreilly.com/library/view/platform-engineering-at/9781098169428/) — O'Reilly book on how Google builds internal platforms (summary from the article)
- [The Mythical Man-Month](https://www.oreilly.com/library/view/mythical-man-month-the/0201835959/) — Fred Brooks' classic on software project management (summary from the article)
- [Prisoner's dilemma](https://en.wikipedia.org/wiki/Prisoner%27s_dilemma) — Wikipedia entry on the game theory problem, including the iterated version Titus uses to explain cooperation in codebases (summary from the article)
- [Adobe names a new CEO](https://daringfireball.net/linked/2026/09/04/adobe-new-ceo) — A Daring Fireball link post on Adobe's leadership change, mentioned in passing (summary from the article)
- [Yes, you can measure software developer productivity](https://www.mckinsey.com/capabilities/people-and-organization/our-insights/yes-you-can-measure-software-developer-productivity) — McKinsey's controversial 2023 article on developer productivity metrics, discussed alongside critiques of it (summary from the article)
- [Kent Beck video](https://www.youtube.com/watch?v=ddHQQtjIOpw) — A Kent Beck talk referenced in the productivity discussion (summary from the article)
- [Wisdom of the crowd](https://en.wikipedia.org/wiki/Wisdom_of_the_crowd) — Wikipedia entry on how aggregated independent estimates can beat individual experts (summary from the article)
- [Develop, Deploy, Operate](https://queue.acm.org/doi/full/10.1145/3733703) — An ACM Queue paper proposing a cost model across the development, deployment and operation of software, which Titus cites on the true cost of code (not read: failed)
- [CS2023 curricula](https://csed.acm.org/) — The ACM/IEEE-CS/AAAI computer science curriculum guidelines, referenced in his critique that undergrad CS is outdated (summary from the article)
- [GIMP](https://www.gimp.org) — The open-source image editor, mentioned as an example of a deep open-source project (summary from the article)
- [GTK](https://www.gtk.org) — The GUI toolkit that grew out of GIMP, mentioned in the same story (summary from the article)
- [LeetCode](https://leetcode.com) — The coding interview practice site, mentioned in advice for new grads (summary from the article)
- [Outliers](https://en.wikipedia.org/wiki/Outliers_%28book%29) — Wikipedia entry for Malcolm Gladwell's book and its 10,000-hour rule (summary from the article)
- [University of Waterloo co-operative education](https://uwaterloo.ca/co-operative-education/) — Waterloo's co-op programme of alternating study and work terms, cited as a better model for CS education (summary from the article)
- [A computer can never be held accountable](https://simonwillison.net/2025/Feb/3/a-computer-can-never-be-held-accountable/) — Simon Willison's post on the old IBM training slide saying a computer must never make a management decision, used to argue humans stay accountable for AI output (summary from the article)
- [Computing Education When Writing Code Is No Longer the Challenge](https://cacm.acm.org/opinion/computing-education-when-writing-code-is-no-longer-the-challenge/) — A Communications of the ACM opinion piece on how CS teaching must change when AI writes code, in line with Titus's view that tests and prompts should be graded (not read: failed)
- [ACM Digital Library entry](https://dl.acm.org/doi/10.1145/3808702) — The ACM Digital Library record for the same CACM article (summary from the article)

## Packages and tools

- [Abseil](https://github.com/abseil/abseil-cpp) — Google's open-source collection of foundational C++ libraries, which Titus's team built · area: utilities
- [Clang](https://clang.llvm.org) — The LLVM C/C++ compiler front end whose tooling powered Google's AST-based refactorings · area: build-tooling
- [clang-format](https://clang.llvm.org/docs/ClangFormat.html) — Automatic C/C++ code formatter · area: build-tooling
- [OpenRewrite](https://github.com/openrewrite/rewrite) — Open-source automated refactoring engine with recipes for large-scale code changes · area: build-tooling
- [BrontoSource](https://www.brontosource.dev/) — Tooling for automated large-scale code migrations, mentioned with OpenRewrite · area: build-tooling
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent, mentioned in the discussion of AI-assisted coding · area: ai-llm
- [Kubernetes](https://kubernetes.io/) — Container orchestration platform, mentioned in the platform engineering discussion · area: devops-infra

## Worth learning next

- Codemods and AST-based refactoring for JavaScript/TypeScript (jscodeshift, ts-morph) with expand-contract API migration.
- Building safety nets for fearless change: CI test gates, feature flags and canary deploys on Kubernetes.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/software-engineering-at-google-and
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a187e684832988d)
