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

- [Software Engineering at Google (O'Reilly)](https://www.oreilly.com/library/view/software-engineering-at/9781492082781/) — O'Reilly's listing for the 2020 book by Titus Winters, Tom Manshreck and Hyrum Wright on the practices that keep a codebase sustainable over time, with a table of contents spanning teamwork, code review, testing, version control and deprecation.
- [Software Engineering at Google: free online edition](https://abseil.io/resources/swe-book) — Abseil's page for the free HTML edition of Software Engineering at Google, which explains why the book's practices matter most for shared infrastructure code and links to the O'Reilly print copy.
- [ClangFormat](https://clang.llvm.org/docs/ClangFormat.html) — The official docs for clang-format, which formats C, C++, Java, JavaScript, JSON, Objective-C, Protobuf and C# code; they cover choosing a style by flag or .clang-format file, ignoring files, editor plugins, and scripts that format only changed lines.

### Mentions during the episode

- [QBasic](https://en.wikipedia.org/wiki/QBasic) — Wikipedia's article on QBasic, Microsoft's 1991 BASIC interpreter and IDE for hobbyists, a slimmed-down QuickBASIC 4.5 with structured features like subroutines that shipped with MS-DOS and Windows until Windows 2000.
- [Universal Plug and Play](https://en.wikipedia.org/wiki/Universal_Plug_and_Play) — Wikipedia's article on UPnP, the HTTP, XML and SOAP-based protocols (with SSDP discovery) that let home-network devices find each other and set up services automatically, including media sharing and router port mapping, and why its weak security makes it a poor fit for business networks.
- [Remote procedure call](https://en.wikipedia.org/wiki/Remote_procedure_call) — Wikipedia's article on remote procedure calls: how a program runs a subroutine on another machine as if it were local, with client and server stubs packing messages, the history from 1970s systems and Sun RPC onward, why remote calls are slower and less reliable, and a list of systems such as gRPC and Java RMI.
- [Abstract syntax tree](https://en.wikipedia.org/wiki/Abstract_syntax_tree) — Wikipedia's article on abstract syntax trees, the tree structure compilers build to capture code's essential structure without punctuation, used for semantic analysis, code generation, linters, refactoring tools and transpilers, with examples from Clang, Babel, ESLint and Python's ast module.
- [MapReduce](https://en.wikipedia.org/wiki/MapReduce) — Wikipedia's article on MapReduce, the model where a map step groups input into key-value pairs and a reduce step summarises each group while the framework handles distribution, shuffling and failures; it covers Google's and Hadoop's use, critiques from database researchers and its poor fit for iterative work.
- [Zero Token Architecture (Kelsey Hightower, PlatformCon)](https://www.youtube.com/watch?v=A7WFt2JQ5sg) — A PlatformCon talk by Kelsey Hightower referenced in the discussion of AI and platform engineering (summary from the article)
- [Google SRE books](https://sre.google/books/) — The books page of Google's SRE site, listing the rewritten second edition of Site Reliability Engineering, Building Secure and Reliable Systems and The Site Reliability Workbook, several of which can be read free online.
- [Craig Silverstein](https://en.wikipedia.org/wiki/Craig_Silverstein) — Wikipedia's biography of Craig Silverstein, the first person Larry Page and Sergey Brin hired at Stanford, covering his Harvard years and his time as Google's director of technology until he left for Khan Academy in 2012.
- [DORA](https://dora.dev) — The home page of DORA, the long-running research programme on what drives software delivery and operations performance, with its latest report on the return from AI-assisted development and tools such as the Quick Check and DORA Core.
- [Postmortem culture: learning from failure](https://sre.google/sre-book/postmortem-culture/) — Chapter 15 of Google's SRE book, on writing blameless postmortems that record an incident's impact, response, root causes and follow-ups, when to trigger one, how drafts are reviewed and shared, and how Google rewards the practice.
- [The Psychology of Software Teams](https://www.amazon.com/dp/B0GQTCL1J4) — Cat Hicks' book on the human and psychological side of software teams (summary from the article)
- [Platform Engineering at Google](https://www.oreilly.com/library/view/platform-engineering-at/9781098169428/) — O'Reilly's page for the book by James Brookbank, Leah Hargreaves and Salim Virji on how Google's internal developer platform practice grew out of DevOps strain at scale, covering coupling, layered architecture, shared responsibility, platforms as products, AI, and how to launch a platform team.
- [The Mythical Man-Month](https://www.oreilly.com/library/view/mythical-man-month-the/0201835959/) — O'Reilly's listing for the anniversary edition of Fred Brooks' classic, drawn from leading IBM's OS/360 effort, on why large software projects hit management problems small ones don't and why conceptual integrity matters; this edition adds No Silver Bullet and Brooks' later reflections.
- [Prisoner's dilemma](https://en.wikipedia.org/wiki/Prisoner%27s_dilemma) — Wikipedia's article on the prisoner's dilemma, where betrayal is individually rational even though both players gain from cooperating, covering its 1950 RAND origins, the iterated game in which strategies like tit-for-tat let cooperation emerge, and uses in biology, economics and politics.
- [Adobe names a new CEO](https://daringfireball.net/linked/2026/09/04/adobe-new-ceo) — A short John Gruber link post on Adobe naming Anil Chakravarthy as CEO in place of Shantanu Narayen from December 1, with a sceptical aside that a customer-experience executive won't refocus Adobe on tools for artists and designers.
- [Yes, you can measure software developer productivity](https://www.mckinsey.com/capabilities/people-and-organization/our-insights/yes-you-can-measure-software-developer-productivity) — McKinsey's 2023 article arguing developer productivity can be measured at system, team and individual levels by building on DORA and SPACE and adding its own lenses (inner versus outer loop time, its Developer Velocity Index, contribution analysis, talent scores), while warning against lines-of-code style metrics.
- [Kent Beck video](https://www.youtube.com/watch?v=ddHQQtjIOpw) — A Kent Beck talk referenced in the productivity discussion (summary from the article)
- [Wisdom of the crowd](https://en.wikipedia.org/wiki/Wisdom_of_the_crowd) — Wikipedia's article on how the pooled judgement of a diverse, independent group can beat a single expert, from Galton's 1906 ox-weight contest to models in cognitive science, and how social influence, shared bias and manipulation can spoil it.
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
