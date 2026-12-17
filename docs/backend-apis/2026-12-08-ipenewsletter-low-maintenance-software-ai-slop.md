---
title: "How to Build Low-Maintenance Software in an Era of AI Slop"
source: "Last Week in Plain English"
date: 2026-12-08
topic: backend-apis
tags: [api-design, error-handling, vendor-lock-in, post-quantum, digest]
link: "https://ipenewsletter.substack.com/p/the-solo-devs-guide-to-low-maintenance-software"
gmail_thread: "1a254fd840a4fd6c"
---

## Summary

A solo-developer issue on keeping attention free: compare SaaS prices at 5x and 10x volume rather than the first paid tier, wrap every third-party API in one place, and update existing doc pages instead of adding new URLs. It adds a checklist for writing safe helper functions around external APIs, a look at how AI assistants pick tools to recommend, and a news roundup (a 3.3x Puppeteer speedup in Node.js, ty 1.0, the NSA cryptography warning, GPTBot blocking and citations). The examples use the authors' own email product, so read the pricing comparisons with that in mind.

## Key takeaways

- Wrap each third-party API once, behind your framework's driver or adapter slot, so retries, failover (for example primary provider then SES) and API quirks such as one-recipient-per-request live in one 40-line wrapper instead of twenty route files.
- Helper checklist: keep the URL and secret in one helper, validate inputs before the network call (for example with Zod), document what a function is not for, use restricted single-purpose API keys and a sandbox route for tests, and always include the response body when you throw on a 400 or 403.
- Price tools at 5x and 10x your current volume: the cheapest starter tier is rarely cheapest later, and bundled features you never use still cost learning and maintenance time.
- In Puppeteer, concurrent pages in one browser context queue on Chromium's shared HTTP cache lock; one `createBrowserContext()` per task took throughput from 2.82 to 9.23 tasks/s at 50 pages.
- The NSA advisory suggests 256-bit elliptic curves (P-256, X25519, Ed25519) may be weaker than believed; move key exchange to hybrid ML-KEM (X25519MLKEM768) first and treat RSA 3072 or P-384 only as stopgaps.
- AI assistants rewrite queries and add the big competitors' names, and prefer URLs that name the buyer (`/for/startups`) and plain-text `/pricing.md` pages.

## Links

### From the workshop

- [Notify pricing](https://notify.cx/pricing) — The authors' email API pricing page used in the volume comparison. (not read: from issue text)
- [Transactional email API pricing tiers](https://notify.cx/docs/transactional-email-api-pricing) — Tier documentation showing how cost changes with volume. (not read: from issue text)
- [Cheapest email API for side projects 2026](https://notify.cx/blog/cheapest-email-api-for-side-projects-2026) — Cost comparison at 10K, 50K and 100K emails a month. (not read: from issue text)
- [Laravel Rust](https://laravel.com/rust/) — Rust port of the Laravel framework used for the wrapper example. (not read: from issue text)
- [Laravel Rust mail module](https://laravel.com/rust/docs/mail) — Ships only Resend, SES, log and failover drivers, with no SMTP. (not read: from issue text)
- [Using Notify with PHP Laravel](https://notify.cx/docs/how-to-use-notify-with-laravel) — Custom mail driver guide. (not read: from issue text)
- [Migrate from SMTP](https://notify.cx/docs/migrate-from-smtp) — Moving from SMTP settings to a single HTTPS call. (not read: from issue text)
- [SMTP vs email APIs in 2026](https://notify.cx/blog/smtp-vs-email-apis-2026) — Argues plain HTTPS works on new runtimes where SMTP ports and SDKs break. (not read: from issue text)
- [Agent frameworks recipe](https://notify.cx/docs/recipe-agent-frameworks-send-email) — Guide expanded in place to cover account setup, project rules and a fetch helper. (not read: from issue text)
- [Notify MCP page](https://notify.cx/mcp) — MCP server for setting up the account from an editor. (not read: from issue text)

### Discoverability playbook

- [Obsurfable](https://obsurfable.com/) — Tool used to track how five AI assistants answer a category prompt. (not read: from issue text)
- [All five LLM answers for "best email APIs for startups"](https://explorer.obsurfable.com/prompts/best-email-apis-for-startups-and-indie-hackers-620d219d) — The tracked answers behind the three rules. (not read: from issue text)
- [Resend vs Postmark vs SES vs Notify](https://notify.cx/blog/resend-vs-postmark-vs-ses-vs-notify) — Comparison page with competitor names in the title. (not read: from issue text)
- [Email for startups](https://notify.cx/email-for-startups) — Example of a buyer-named URL. (not read: from issue text)
- [UseCarly: Resend pricing](https://www.usecarly.com/blog/resend-pricing/) — Third-party pricing tracker an assistant drew on. (not read: from issue text)
- [Flexprice: Resend pricing guide](https://flexprice.io/blog/detailed-resend-pricing-guide) — Another pricing tracker cited. (not read: from issue text)
- [CheckThat: Postmark pricing](https://checkthat.ai/brands/postmark/pricing) — Pricing directory entry cited. (not read: from issue text)

### Bits and bytes

- [Why concurrent Puppeteer scraping is slow in Node.js](https://plainenglish.io/web-scraping/why-concurrent-puppeteer-scraping-is-slow-in-nodejs-and-how-to-get-a-33x-speedup-cxygwe) — Traces the slowdown to an HTTP cache lock in Chromium's shared browser context and fixes it with a context per task, giving about 3.3x throughput.
- [ty 1.0](https://astral.sh/blog/ty-1.0) — Astral's Rust-based Python type checker and language server goes stable; OpenAI's migration saw a median 24x speedup and 73% less peak memory.
- [NSA advises immediate transition to post-quantum cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) — The advisory behind the week's cryptography news. (not read: from issue text)
- [Filippo Valsorda on the NSA advisory](https://words.filippo.io/nsa-advisory/) — Reads it as implying 256-bit elliptic curves are likely weakened by classical cryptanalysis; inventory ECC use and move key exchange to hybrid ML-KEM first, then ML-DSA.
- [Google replaced Chrome's signing key before the NSA advisory](https://www.xda-developers.com/google-rushed-replace-cryptographic-signing-key-chrome-before-nsa/) — Chrome moved to a post-quantum signing key 11 days earlier. (not read: from issue text)
- [Blocking GPTBot cuts ChatGPT citations by about 30%](https://obsurfable.com/resources/articles/blocking-gptbot-cuts-chatgpt-citations-thirty-percent-december-2026) — Analysis finding sites that block the training crawler get fewer citations. (not read: from issue text)
- [Nvidia and SpaceX datacenters in space](https://www.nextplatform.com/compute/2026/12/02/nvidia-partners-with-spacex-to-launch-datacenters-into-space/5313880) — A 72-GPU system designed for orbit, first launch planned for 2027. (not read: from issue text)
- [Amazon Ergo](https://www.aboutamazon.com/amazon-ergo) — Amazon's open-weights coding model, whose license bars modifying it to bypass safety rules. (not read: from issue text)
- [Advent of Code 2026](https://adventofcode.com/2026) — Daily coding puzzles for December. (not read: from issue text)

## Packages and tools

- [puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome control for Node.js; use one browser context per concurrent task to avoid the shared cache lock · area: testing
- [cheerio](https://www.npmjs.com/package/cheerio) — HTML parsing used in the scraping benchmark · area: utilities
- [zod](https://www.npmjs.com/package/zod) — Schema validation for checking inputs before an API call · area: data-validation
- [ty](https://github.com/astral-sh/ty) — Rust-based Python type checker and language server, now 1.0 · area: build-tooling
- [Amazon SES](https://aws.amazon.com/ses/) — Low-cost AWS email sending, usable as a failover driver · area: http-networking
- [Resend](https://resend.com/) — Email API compared on price at volume · area: http-networking
- [Postmark](https://postmarkapp.com/) — Transactional email service in the comparison · area: http-networking
- [Notify](https://notify.cx/) — The authors' HTTPS-only transactional email API · area: http-networking
- [Laravel Rust](https://laravel.com/rust/) — Rust version of Laravel with a pluggable mail driver slot · area: web-frameworks

## Worth learning next

- Adapter pattern for external providers in Node.js (email, payments, SMS) with retries, failover and typed errors.
- Hybrid post-quantum TLS (X25519MLKEM768) support in Node.js, AWS load balancers and CloudFront.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/the-solo-devs-guide-to-low-maintenance-software
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a254fd840a4fd6c)
