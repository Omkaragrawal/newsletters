---
title: "How an AI Bug Hunter Works"
source: "The AI Engineer"
date: 2026-10-15
topic: ai-engineering
tags: [testing, fault-injection, idempotency, webhooks, coding-agents, authorization]
link: "https://theaiengineer.substack.com/p/how-an-ai-bug-hunter-works"
gmail_thread: "1a13cf78c451af4d"
---

## Summary

An AI bug hunter is an agent that tries to break a running copy of your app instead of reading the code. It works in a sandbox where risky external services are replaced by test modes, emulators, fakes or stubs, and attacks in three ways: injecting faults such as slow, failed or duplicated calls; fuzzing endpoints from the OpenAPI schema; and signing in as two users to look for authorization gaps. A finding only counts once a test reproduces it: red on every run before the fix and green on every run after, with the test committed before the fix and kept read-only for the fixing agent. The article then covers four ways such tests still mislead you: stale stand-ins, race conditions, guessed expected results, and differences between the sandbox and production.

## Key takeaways

- The running example is a Stripe webhook delivered twice that ships an order twice; idempotent handlers that record processed event IDs prevent it.
- Prefer stand-ins in the order fake, stub, mock: the more canned answers you write, the less a passing test proves.
- Schema-based fuzzers (e.g. Schemathesis) find inputs nobody wrote, such as a quantity of -1 that causes a 500 instead of a 400.
- Test with two users and have one request the other's data; single-user tests never find broken object-level authorization.
- A dedupe check followed by a later write is still a race; run concurrent tests many times and then force the interleaving to make it fail reliably.
- Use scheduled contract tests against the provider's real test mode so stubs don't drift from the real event shape.
- Sandbox behaviour differs from production (e.g. Stripe test mode retries for hours, live mode for days), so replay production timing and copy feature flags for money-moving flows.
- A finding is proven only when its reproduction test fails on every run before the fix (3 of 3) and passes on every run after; commit the failing test first and keep test files read-only for the fixing agent. Flagging is cheap: of five "confirmed" AI-reported curl vulnerabilities, one was real.

## Links

- [An update on recent Claude Code quality reports (Anthropic)](https://www.anthropic.com/engineering/april-23-postmortem) — Anthropic's postmortem tracing a period of weaker Claude Code results to three product-side changes rather than the model or API: a lower default reasoning effort, a caching bug that kept dropping Claude's earlier reasoning, and a system-prompt line asking for less verbose output that hurt coding. All were fixed or reverted by April 20, with stricter review and testing promised for prompt and model changes.
- [Receive Stripe events in your webhook endpoint (Stripe docs)](https://docs.stripe.com/webhooks) — Stripe's guide to receiving webhook events: register an HTTPS endpoint, verify the Stripe-Signature header, return 2xx quickly and process asynchronously. It warns that an endpoint may get the same event more than once (track processed event IDs), that order is not guaranteed, and that live mode retries for up to three days with backoff while sandbox events retry three times over a few hours; stripe trigger sends test events.
- [agent-skills (GitHub)](https://github.com/addyosmani/agent-skills) — A repository of 26 engineering skills for AI coding agents that package workflows, quality gates and checklists across planning, building, verifying, reviewing and shipping, with slash commands, specialist personas and setup adapters for Claude Code, Cursor, Codex and Gemini CLI.
- [How Airbnb Rolled Out 20+ Local Payment Methods in 360 Days (ByteByteGo)](https://blog.bytebytego.com/p/how-airbnb-rolled-out-20-local-payment) — ByteByteGo's write-up of Airbnb adding more than 20 regional payment methods (such as PIX and Naver Pay) after splitting its payment monolith into domain services, using a multi-step transaction framework, central YAML config, server-driven checkout widgets, a payment-provider emulator for testing and shared monitoring.
- [How AMEX Processes Millions of Daily Transactions With Millisecond Latency (ByteByteGo)](https://blog.bytebytego.com/p/how-amex-processes-millions-of-daily) — ByteByteGo on how American Express rebuilt its payment network around a Global Transaction Router written in Go with gRPC over HTTP/2, asynchronous logging and careful locking, backed by performance and chaos testing; the article cites the chaos testing as an example of deliberate fault injection.
- [Schemathesis](https://schemathesis.readthedocs.io/en/stable/) — Docs for Schemathesis, a property-based API testing tool that generates tests from OpenAPI or GraphQL schemas and gRPC service descriptions, chains calls into multi-step workflows and aims at the edge cases that break an API.
- [State of AI vs Human Code Generation Report (CodeRabbit)](https://www.coderabbit.ai/blog/state-of-ai-vs-human-code-generation-report) — CodeRabbit's study of 470 open-source pull requests (320 AI-assisted, 150 human-only) found about 1.7 times as many issues in AI-assisted code, with more logic, error-handling, security and readability defects; the article quotes its 1.91x figure for authorization-style bugs.
- [AI-authored code contains worse bugs than software crafted by humans (The Register)](https://www.theregister.com/2025/12/17/ai_code_bugs/) — The Register's report on CodeRabbit's study of 470 open-source pull requests, which found AI-written PRs carried about 1.7 times as many issues as human ones, with the widest gaps in security, logic and maintainability, and notes the study's limits.
- [Mythos finds a curl vulnerability (daniel.haxx.se)](https://daniel.haxx.se/blog/2026/05/11/mythos-finds-a-curl-vulnerability/) — curl's lead developer reports that Anthropic's Mythos model flagged five possible vulnerabilities in curl and only one, of low severity, held up; he calls the hype mostly marketing but still says AI code analyzers beat older tools and projects should use them.
- [The pressure (daniel.haxx.se)](https://daniel.haxx.se/blog/2026/05/26/the-pressure/) — curl's lead developer describes a record flow of good-quality security reports, now more than one a day, that is straining the small team, and asks companies that depend on curl to fund more developers.
- [ContractTest (martinfowler.com)](https://martinfowler.com/bliki/ContractTest.html) — Martin Fowler explains that test doubles for external services drift from the real thing, so teams should run contract tests against the real service on a schedule, often daily, and update the doubles (ideally through consumer-driven contracts) when one fails.
- [What is Pact good for? (Pact docs)](https://docs.pact.io/getting_started/what_is_pact_good_for) — Pact's own guidance: it fits integrations where your teams own both consumer and provider, both are actively developed and the provider controls its test data; it is a poor fit for public third-party APIs, pass-through services, functional or performance testing, or when the other side does not use Pact.
- [The Oracle Problem in Software Testing: A Survey (IEEE TSE, 2015)](https://discovery.ucl.ac.uk/1471263/) — UCL's open-access copy of the 2015 survey on the test oracle problem, explaining how specifications, models and metamorphic testing can decide whether output is correct, and why a human is the last resort when they cannot.
- [Bringing Code Review to Claude Code (Anthropic)](https://claude.com/resources/articles/code-review) — Anthropic's announcement of Code Review in Claude Code, where several agents hunt for bugs in each pull request, filter out false positives and post ranked comments; the share of its own PRs getting substantive comments rose from 16% to 54%.

## Packages and tools

- [Schemathesis](https://github.com/schemathesis/schemathesis) — Property-based API fuzzer that reads OpenAPI schemas, generates edge-case requests and gives a curl command to reproduce each failure. · area: testing
- [Pact](https://docs.pact.io/) — Consumer-driven contract testing tool; works only when the provider team also runs it. · area: testing
- [Stripe CLI](https://github.com/stripe/stripe-cli) — Stripe's command-line tool; `stripe trigger payment_intent.succeeded` fires a real test-mode event, used here for a scheduled contract check against a stub. · area: cli-terminal
- [curl](https://curl.se/) — Command-line HTTP client and library whose maintainers triaged an AI-generated vulnerability report. · area: http-networking
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's agentic coding CLI; one of its updates shipped a session-memory bug that passed every check. · area: ai-llm
- [CodeRabbit](https://www.coderabbit.ai/) — AI code review service whose report compared bug rates in AI-assisted and human-written pull requests. · area: ai-llm
- [agent-skills](https://github.com/addyosmani/agent-skills) — Collection of reusable skills for coding agents, cited as a source. · area: ai-llm

## Worth learning next

- Make a Node.js webhook handler idempotent with a unique constraint on event ID inside the same transaction as the side effect, and test it with concurrent duplicate deliveries.
- Try Schemathesis or a similar fuzzer against your Express or Fastify API's OpenAPI spec in CI.

## Source

- Issue on the web: https://theaiengineer.substack.com/p/how-an-ai-bug-hunter-works
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a13cf78c451af4d)
