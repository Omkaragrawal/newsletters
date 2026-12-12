---
title: "Bytes: Pouring One Out for PHP"
source: "Bytes"
date: 2026-10-24
topic: security
tags: [vulnerabilities, patching, nodejs, security-news]
link: "https://bytes.dev/archives/532"
gmail_thread: "1a16a0983ce45098"
---

## Summary

Bytes #532 is dedicated to php2shell, the PHP flaws that let attackers get a shell on any unpatched server regardless of the application running on it. The attack sends a multipart POST padded with huge numbers of headers and empty file fields and no content length, so PHP runs out of memory mid-parse and leaves the attacker's fake data structures in memory. The shutdown cleanup then follows a planted pointer and runs the payload with the server's permissions. The fix is upgrading to the patched 8.2-8.5 releases, with a WAF only as a stopgap. The issue warns JavaScript developers that Node.js also just shipped a high-severity fix in its Brotli decoder.

## Key takeaways

- Bugs in the runtime itself put every app on it at risk, so runtime versions need the same patch urgency as application dependencies.
- Error and cleanup paths (out-of-memory during parsing, shutdown handlers) are a real attack surface when they walk half-built state.
- Request parsing limits (header counts, multipart field counts, required content length) are a defensive layer worth enforcing at the proxy.
- WAF rules can block known exploit patterns while you patch, but upgrading is the only complete fix.
- The same week's Node.js release fixed more than Brotli: DNS name truncation, TLS hostname and IP certificate check bypasses, and predictable `crypto.randomUUID()` output, so all three active lines (22, 24, 26) need the patch.
- Expect a steady stream of security releases; the newsletter jokes that Q4 feature plans will give way to patching.
- Other items: OpenAI's coordinated-disclosure programme for package maintainers, TanStack AI 1.0, and a library that imports .sql files into TypeScript with inferred types.

## Links

### The Main Thing

- [PHP2Shell: AI uncovers critical RCE vulnerabilities](https://www.wiz.io/blog/php2shell-php-rce) — Wiz Research's write-up of memory-safety flaws in the core PHP engine, rooted in how it handles fatal errors and memory allocation, that allow unauthenticated remote code execution and Heartbleed-style memory leaks on a decade of PHP versions; AI models made the old bugs much easier to find and exploit, and patching is the only real fix.
- [Cloudflare deploys protections against php2shell](https://blog.cloudflare.com/php-vulnerabilities-waf-protection/) — Cloudflare explains that it shipped default WAF rules for the two php2shell CVEs before public disclosure, working with the PHP project, OpenAI and Wiz, using both request and response signals to block exploits and stop leaked data; it still tells admins to upgrade PHP.
- [Node.js October 2026 security releases](https://nodejs.org/en/blog/vulnerability/october-2026-security-releases) — The advisory for 22.x, 24.x and 26.x patches: an overflow in the Brotli decoder that could allow remote code execution, plus DNS name truncation via a NUL byte, TLS hostname and IP certificate check bypasses, and predictable `crypto.randomUUID()` output across processes.

### Cool Bits

- [Patch the Planet](https://openai.com/index/coordinated-disclosure-of-critical-vulnerabilities/) — OpenAI describes its programme for coordinating fixes when AI agents uncover critical open-source vulnerabilities, using the PHP bugs as the first case, with a five-stage process from validation and maintainer outreach to government coordination and published guidance.
- [Another year, another $1,000,000 to open source maintainers](https://blog.sentry.io/another-year-another-1-000-000-to-open-source-maintainers/) — Sentry raised its yearly open-source budget from $750,000 to $1,000,000 and explains how it split the money between individual maintainers (mostly via thanks.dev) and foundations such as the Python Software Foundation.
- [The Open Source Pledge](https://opensourcepledge.com/) — An initiative asking companies to pay at least $2,000 per employed developer each year to the open-source maintainers they depend on; it reports more than $9.7 million raised so far.
- [Motion scopeMotion](https://motion.dev/docs/scope-motion) — Docs for `scopeMotion()`, which groups animations, gestures and scroll or inView listeners so they can be stopped or cancelled together, scopes selectors to a root element, sets default transitions and runs setup only while a media query matches.
- [TanStack AI 1.0](https://tanstack.com/blog/tanstack-ai-1-0) — TanStack AI reaches 1.0 with stable core APIs, 23 provider adapters, support for several UI frameworks, rewritten docs and an experimental agent harness for background tasks and persisted sessions.
- [Reylo](https://reylo.dev/) — Colin McDonnell's library that lets you import `.sql` files into TypeScript with result and parameter types inferred from your live database (Postgres, MySQL, SQLite, SQL Server, ClickHouse), plus a CLI that writes and runs migrations.
- [dquickts](https://github.com/stencil-hq/dquickts) — A fork of the QuickJS engine that runs `.ts` files directly with no transpile step and adds durable execution: it can pause a program, serialise its whole heap and resume it later in another process.
- [Kimi K3.1 Pro](https://www.kimi.ai/blog/kimi-k3-1-pro) — Moonshot's launch post for an open-weight model with a 1M-token context, strong coding, 3D and financial-research benchmark results, a faster Highspeed variant and lower hallucination rates.
- [Ideas Behind GPU Lexer](https://shud.in/thoughts/ideas-behind-gpu-lexer) — Shu Ding explains gpu-lexer, a 28 kB WebGPU model that highlights code in any language by learning shared syntax patterns instead of shipping a grammar per language, trading perfect accuracy for size.

## Packages and tools

- [PHP](https://www.php.net/) — Server-side language; php2shell fixed in 8.5.12, 8.4.27, 8.3.36 and 8.2.35. · area: runtime
- [Laravel](https://laravel.com/) — PHP web framework whose apps are exposed when the underlying PHP is unpatched. · area: web-frameworks
- [WordPress](https://wordpress.org/) — PHP CMS, one of the biggest platforms at risk from php2shell. · area: web-frameworks
- [Cloudflare WAF](https://www.cloudflare.com/application-services/products/waf/) — Web application firewall with default rules that block php2shell exploit attempts as a stopgap. · area: security
- [Node.js](https://nodejs.org/) — JavaScript runtime; October 2026 security releases fix a Brotli decoder overflow plus DNS, TLS and randomUUID issues. · area: runtime
- [motion](https://www.npmjs.com/package/motion) — Animation library (formerly Framer Motion); 14.5 adds `scopeMotion` and `useScopeMotion` for grouped cleanup and scoping. · area: frontend-ui
- [@tanstack/ai](https://www.npmjs.com/package/@tanstack/ai) — Provider-agnostic AI toolkit; 1.0 brings stable core APIs, 23 adapters and an experimental agent harness. · area: ai-llm
- [Reylo](https://reylo.dev/) — Imports `.sql` files into TypeScript with types inferred from the live database, plus a migration CLI. · area: databases-orms
- [dquickts](https://github.com/stencil-hq/dquickts) — QuickJS fork with native TypeScript and durable, resumable execution. · area: runtime
- [QuickJS](https://bellard.org/quickjs/) — Small embeddable JavaScript engine that dquickts forks. · area: runtime
- [Kimi K3.1 Pro](https://www.kimi.ai/blog/kimi-k3-1-pro) — Open-weight LLM with 1M-token context aimed at coding and agent work. · area: ai-llm
- [gpu-lexer](https://shud.in/thoughts/ideas-behind-gpu-lexer) — Tiny WebGPU model for grammar-free syntax highlighting in the browser. · area: frontend-ui

## Worth learning next

- The Node.js security release process and how to track and roll out fixes such as the Brotli decoder CVE
- Hardening request parsing limits in Node.js servers and ingress proxies (body size, header count, multipart limits)
- Automating base-image and runtime upgrades in Docker builds

## Source

- Issue on the web: https://bytes.dev/archives/532
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a16a0983ce45098)
