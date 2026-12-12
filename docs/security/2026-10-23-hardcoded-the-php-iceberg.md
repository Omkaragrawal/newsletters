---
title: "The PHP iceberg"
source: "Hard Coded"
date: 2026-10-23
topic: security
tags: [vulnerability-management, patching, supply-chain-security, security-news]
link: "https://hardcoded.insightmediagroup.io/the-php-iceberg"
gmail_thread: "1a16950f3b98adfe"
---

## Summary

The lead story recaps the week of PHP2Shell, two critical unauthenticated remote code execution flaws present in every PHP version since 5.4, found by researchers using AI models. Official fixes shipped a day early, after the CVE IDs leaked, and only for PHP 8.2 and newer. Reports said exploitation attempts began days before public disclosure, so either details leaked or attackers already knew the decade-old bugs and raced the patch. AI labs said such findings will rise sharply, and the author expects a long tail of compromised unpatched sites. The rest of the issue is a roundup of general tech news.

## Key takeaways

- Unsupported runtime versions may get no official patch at all; staying on an old PHP (or Node.js) line means depending on third-party or community backports.
- Exploitation can start before disclosure, so patch windows for internet-facing runtimes need to be hours or days, not weeks.
- Defenders face a timing squeeze: patch fast enough to beat exploits, but not so blindly that a compromised dependency release (the issue cites a LiteLLM supply-chain incident) is pulled in.
- AI-assisted code auditing is surfacing long-hidden bugs in mature open-source code at scale, so expect more critical advisories.
- A side item: a certificate authority's intermediate TLS certificates were generated with tiny private keys, were compromised and then blocked by browsers.

## Links

### PHP2Shell

- [Usage statistics of PHP for websites](https://w3techs.com/technologies/details/pl-php) — W3Techs' live usage figures for PHP as a server-side language, about two-thirds of sites whose backend is known, with the split across PHP versions, trend charts and examples of well-known PHP sites.
- [PHP warns admins of two critical flaws, emergency patches coming tomorrow](https://www.bleepingcomputer.com/news/security/php-warns-admins-of-two-critical-flaws-emergency-patches-coming-tomorrow/) — BleepingComputer's report of the PHP team's advance notice of two flaws rated 9.2 that reach back to PHP 5.4. (not read: failed)
- [Attack surface reduction (Anthropic research)](https://www.anthropic.com/research/attack-surface-reduction) — Anthropic's write-up of running Claude over about 5 million lines of code in 25 open-source projects and finding 493 issues. (not read: failed)
- [PHP news archive, 21 October 2026](https://www.php.net/archive/2026.php#2026-10-21-5) — PHP's official notice of the 8.5.12, 8.4.27, 8.3.36 and 8.2.35 releases. They fix two remote code execution bugs, one caused by memory corruption when running out of memory and one by stale global state, and the notice says no workaround fully protects you, so update.
- [Today's PHP security release and how we're strengthening PHP security](https://thephp.foundation/blog/2026/10/21/todays-php-security-release-and-how-were-strengthening-php-security/) — The PHP Foundation's explanation of the two flaws and why the fixes shipped a day early once the CVE ids leaked. (not read: failed)
- [Coordinated disclosure of critical vulnerabilities (OpenAI)](https://openai.com/index/coordinated-disclosure-of-critical-vulnerabilities/) — OpenAI's post on its effort to coordinate fixes for flaws its models find, with a five-stage disclosure process and a tool for checking which PHP version a site runs. It says more findings like PHP2Shell are coming.
- [Amazon threat intelligence identifies PHP2Shell exploitation before public disclosure](https://aws.amazon.com/blogs/security/amazon-threat-intelligence-identifies-php2shell-exploitation-prior-to-public-disclosure-in-madpot/) — AWS reports that its honeypot network caught an attacker trying the PHP2Shell bugs on 17 October, days before disclosure. (not read: failed)
- [Cloudflare CEO on PHP2Shell exploit attempts](https://x.com/eastdakota/status/2113079352682570051) — A post by Cloudflare's CEO saying its network had already seen thousands of exploit attempts ten hours before disclosure. (not read: failed)
- [The man who saved the internet from the PHP vulnerability](https://www.theatlantic.com/technology/2026/10/man-who-saved-internet-php-vulnerability/689123/) — The Atlantic's profile of Ondřej Surý, a maintainer who provides fixes for PHP versions the PHP team no longer patches. (not read: failed)
- [Anthropic's Claude and AI-driven vulnerability hunting](https://www.nbcnews.com/tech/security/anthropic-claude-mythos-ai-hackers-cybersecurity-vulnerabilities-rcna273673) — NBC News on how AI models are finding security flaws at a new scale, which the issue calls the new normal. (not read: failed)
- [LiteLLM release pipeline hacked to distribute info-stealer malware](https://www.bleepingcomputer.com/news/security/litellm-release-pipeline-hacked-to-distribute-info-stealer-malware/) — BleepingComputer on a supply chain attack that pushed malware through LiteLLM releases, cited as the risk of patching too fast. (not read: failed)

### Tech news

- [Anthropic Public Benefit Fund](https://www.anthropic.com/news/public-benefit-fund) — Anthropic's announcement that it is putting 5% of its shares into a public benefit fund, with more as its valuation rises. (not read: failed)
- [Elon Musk pledges a SpaceX share to every American child](https://www.cnbc.com/2026/10/19/elon-musk-spacex-shares-giveaway-kids.html) — CNBC on Musk's promise to give one SpaceX share to every child in the US in 2027. (not read: failed)
- [European carriers weigh joint satellite spectrum bid](https://qz.com/european-carriers-joint-satellite-spectrum-bid-101926) — Quartz on four large European telecoms exploring a joint direct-to-phone satellite service to rival Starlink. (not read: failed)
- [Musk, Starlink and Ukraine](https://www.wsj.com/world/ukraine-starlink-elon-musk-trump-dbc49193) — The Wall Street Journal's report that Musk acted on his own to limit Starlink service in ways that hurt Ukraine. (not read: failed)
- [People are using AI to make their smart TVs dumb again](https://techcrunch.com/2026/10/19/people-are-using-ai-to-make-their-smart-tvs-dumb-again/) — TechCrunch on hobbyists using AI coding tools to strip ads and tracking from smart TVs and speed them up. (not read: failed)
- [TikTok executives ignored child safety warnings, depositions show](https://www.npr.org/2026/10/20/nx-s1-6005809/tiktok-child-safety-money-laundering) — NPR on employee testimony that leaders brushed aside warnings about child exploitation on TikTok Live. (not read: failed)
- [Meta ordered to pay New Mexico over Cambridge Analytica](https://www.cnbc.com/2026/10/21/meta-new-mexico-cambridge-analytica-penalty.html) — CNBC on a court cutting Meta's penalty to $25 billion after a jury found it misled residents about data practices. (not read: failed)
- [GM is giving OnStar an AI makeover](https://techcrunch.com/2026/10/21/gm-is-giving-onstar-an-ai-makeover/) — TechCrunch on GM's planned voice assistant that controls car functions and reports on tyres, range and charging. (not read: failed)
- [Pentagon's Technology Support Office](https://www.politico.com/news/2026/10/22/technology-support-office-dod-tech-spyware-sabotage-01100327) — Politico on a quietly created Defense Department office for cyberattacks, sabotage and influence operations. (not read: failed)
- [The internet goes on high alert after discovery of 8 compromised TLS certs](https://arstechnica.com/security/2026/10/the-internet-goes-on-high-alert-after-discovery-of-8-compromised-tls-certs/) — Ars Technica on eight eMudhra intermediate certificates whose private keys were only a few bits long, and how browsers blocked them. (not read: failed)
- [eMudhra exits global digital certificates business](https://www.reuters.com/legal/litigation/indian-firm-emudhra-exits-global-digital-certificates-business-after-2026-10-22/) — Reuters on the Indian certificate authority leaving the TLS certificate market after the incident. (not read: failed)
- [Building medical superintelligence (Microsoft AI)](https://microsoft.ai/news/building-medical-superintelligence/) — Microsoft AI on its multi-agent diagnostic system, which it says beats doctors on accuracy at lower cost. (not read: failed)
- [Amazon refunds credit the Trump FTC](https://www.politico.com/news/2026/10/21/amazon-trump-midterms-settlement-01130666) — Politico on Amazon settlement refunds whose notices credit the president's FTC by name. (not read: failed)
- [a16z Crypto rebrands as a16z Frontier](https://fortune.com/2026/10/22/venture-giant-andreessen-horowitz-crypto-name-blockchain-fund-rebrands-a16z-frontier/) — Fortune on Andreessen Horowitz widening its crypto fund to AI, robotics and other new technology. (not read: failed)

### The weekly

- [Inside Anthropic's Long-Term Benefit Trust](https://www.wsj.com/tech/ai/anthropic-ipo-private-trust-188f41f7) — The Wall Street Journal on the five-person trust that holds no equity but picks most of Anthropic's board, and its two empty seats. (not read: failed)
- [Peter Thiel's Antichrist lectures](https://www.theverge.com/tech/1014252/peter-thiel-antichrist-lectures-analysis) — The Verge's analysis of leaked lectures in which Thiel discusses several public figures in religious terms. (not read: failed)
- [Palantir says it cannot shut off NATO AI system](https://www.reuters.com/business/media-telecom/palantir-says-it-cannot-shut-off-nato-ai-system-europeans-fear-us-tech-2026-10-22/) — Reuters interview in which a Palantir executive says customers keep full control of its software and there is no remote kill switch. (not read: failed)
- [Economists on AI and G20 growth (FT survey)](https://www.ft.com/content/c6aeb3a1-1874-4947-8ffc-4d993301244a) — The Financial Times poll of 94 economists, most of whom expect AI productivity gains in G20 countries while a third warn Africa may fall behind. (not read: failed)

## Packages and tools

- [PHP](https://www.php.net) — Server-side language; releases 8.5.12, 8.4.27, 8.3.36 and 8.2.35 fix the two PHP2Shell remote code execution flaws, and versions before 8.2 get no official fix · area: runtime
- [LiteLLM](https://github.com/BerriAI/litellm) — Python gateway for calling many LLM providers through one API; its release pipeline was hijacked to ship info-stealer malware · area: ai-llm
- [Claude Code](https://code.claude.com) — Anthropic's coding agent, mentioned as a tool people use to modify smart TVs · area: ai-llm
- [Semgrep](https://semgrep.dev) — Static analysis and code security scanner; its CEO comments on the patching dilemma · area: security

## Worth learning next

- Node.js release lines, end-of-life dates and how fast critical security releases are applied in your services
- Dependency pinning, lockfiles and staged rollouts that balance fast patching against supply-chain risk
- Container image rebuild and redeploy pipelines for urgent runtime patches on Kubernetes

## Source

- Issue on the web: https://hardcoded.insightmediagroup.io/the-php-iceberg
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a16950f3b98adfe)
