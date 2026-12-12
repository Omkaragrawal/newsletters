---
title: "The encryption panic"
source: "Hard Coded"
date: 2026-12-04
topic: security
tags: [post-quantum-cryptography, cryptography, tls, security-news]
link: "https://hardcoded.insightmediagroup.io/the-encryption-panic"
gmail_thread: "1a241d30fd499cc5"
---

## Summary

A day-by-day recap of a week in which reports of AI-assisted cryptanalysis led to government and industry warnings about public-key cryptography. As reported, published research against the NIST post-quantum lattice standards was impractical, yet US agencies and nine major tech companies jointly urged organisations to speed up migration to NIST post-quantum cryptography (PQC). The author's conclusion is that the exact date of "Q-Day" matters less now; teams should start migrating.

## Key takeaways

- Reported research on attacks against ML-KEM and ML-DSA applies only to key sizes far larger than those used in practice and needs huge quantum computation; cryptographers called its scale "galactic".
- CISA, the NSA and ONCD said that undisclosed AI-lab discoveries affect some cryptography in use but are not an immediate, widespread threat. They still urged a fast upgrade, and the NSA asked for faster PQC adoption for national security systems.
- Major cloud and platform vendors jointly backed moving to the NIST PQC standards as soon as possible; one CEO's advice was to assume anything using RSA or elliptic-curve cryptography is affected.
- Google says Chrome will stop trusting certification authority keys that use ECDSA P-256 from March 15, 2027.
- "Harvest now, decrypt later" attacks on stored encrypted data are expected to accelerate, so long-lived sensitive data is most at risk.

## Links

### The encryption panic

- [Cryptography Incident Review Group forms amid AI encryption rumors](https://cyberscoop.com/cryptography-incident-review-group-ai-encryption-rumors/) — CyberScoop on 21 well-known cryptographers forming a review group after months of rumours that AI labs had found ways to weaken common cryptography. (not read: failed)
- [Cryptography Incident Review Group](https://cirg.org/) — The group's own site, where it published its assessment of Anthropic's lattice results. (not read: failed)
- [Anthropic to announce it has cracked encryption designed to protect against quantum computers](https://www.theguardian.com/technology/2026/nov/30/anthropic-to-announce-it-has-cracked-encryption-designed-to-protect-against-quantum-computers) — The Guardian's report, ahead of publication, that Anthropic would show a quantum algorithm against ML-KEM. (not read: failed)
- [ML-KEM (Wikipedia)](https://en.wikipedia.org/wiki/ML-KEM) — Background on the lattice-based key encapsulation scheme, formerly Kyber, that NIST standardised for post-quantum use. (not read: failed)
- [NIST](https://www.nist.gov/) — The US standards agency that published the ML-KEM and ML-DSA post-quantum standards. (not read: failed)
- [Cryptographer says Anthropic result does not appear to affect Bitcoin or Ethereum](https://www.theblock.co/news/ecosystems/2026-11-30-cryptographer-says-forthcoming-anthropic-result-does-not-appear-to-affect-bitcoin-or-ethereum-448079) — The Block on a cryptographer who said he had seen the result and that it does not touch RSA or the curves used by major blockchains. (not read: failed)
- [RSA cryptosystem (Wikipedia)](https://en.wikipedia.org/wiki/RSA_cryptosystem) — Background on the widely used public-key algorithm for encryption and digital signatures. (not read: failed)
- [Anthropic AI research on lattice encryption](https://www.npr.org/2026/11/30/nx-s1-6058206/anthropic-ai-lattice-advanced-encryption) — NPR on Anthropic's theoretical papers, which speed up attacks on ML-KEM and ML-DSA only for key sizes far larger than anyone uses. (not read: failed)
- [OpenAI tells researchers to steer clear of cryptography-breaking math](https://www.theinformation.com/articles/openai-tells-researchers-steer-clear-cryptography-breaking-math) — The Information on an internal instruction at OpenAI not to point its models at problems that could break cryptography. (not read: failed)
- [CISA](https://www.cisa.gov/) — The US cybersecurity agency, one of three that issued the joint statement. (not read: failed)
- [NSA](https://www.nsa.gov/) — The US signals intelligence agency, which also issued its own post-quantum guidance. (not read: failed)
- [Office of the National Cyber Director](https://www.whitehouse.gov/oncd/) — The White House cyber office, the third signer of the joint statement. (not read: failed)
- [Joint statement on recent advances in cryptographic and cybersecurity capabilities](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities) — CISA, NSA and ONCD say AI companies have disclosed findings that affect some cryptography in use, that the threat is not immediate, and that infrastructure should be upgraded quickly. (not read: failed)
- [NSA advises immediate transition to post-quantum cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) — The NSA's call for national security systems to move to post-quantum algorithms now, warning that adversaries already store encrypted data to decrypt later. (not read: failed)
- [Joint statement on post-quantum cryptography (Anthropic)](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) — Nine large tech companies back the government guidance and commit to help organisations move to NIST's post-quantum standards. (not read: failed)
- [Crypto prices sink as US tech companies sound quantum security alarm](https://www.reuters.com/legal/government/crypto-prices-sink-us-tech-companies-sound-quantum-security-alarm-2026-12-03/) — Reuters on crypto markets falling on fears for the elliptic curve signatures that secure blockchains. (not read: failed)
- [NSA asks AI labs to pause cryptographic research](https://www.nytimes.com/2026/12/03/us/cybersecurity-encryption-ai-nsa.html) — The New York Times on the NSA asking Anthropic and OpenAI to halt such research and limit it to a small team working with the agency. (not read: failed)
- [Undisclosed AI breakthroughs behind NSA alert (FT)](https://www.ft.com/content/319cf763-44ce-4597-bfd6-518d73038f39) — The Financial Times reports that unpublished findings, not the released papers, prompted the NSA's warning. (not read: failed)
- [Keeping HTTPS connections safe in Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/) — Google's announcement that Chrome will stop trusting certificate authority keys that use ECDSA P-256 on 15 March 2027. (not read: failed)
- [Elliptic Curve Digital Signature Algorithm (Wikipedia)](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) — Background on ECDSA, the signature scheme used by most TLS certificates and blockchains. (not read: failed)
- [Harvest now, decrypt later (Wikipedia)](https://en.wikipedia.org/wiki/Harvest_now,_decrypt_later) — Background on the practice of collecting encrypted traffic today in the hope of breaking it in future. (not read: failed)

### Tech news

- [Samsung gears up to debut its first humanoid robot](https://www.reuters.com/world/asia-pacific/samsung-electronics-gears-up-debut-its-first-humanoid-robot-2026-11-29/) — Reuters on Samsung showing a humanoid prototype to its board ahead of a CES 2027 debut. (not read: failed)
- [SpaceX denies Iran used Starlink against US forces](https://www.cnbc.com/2026/11/29/elon-musk-spacex-starlink-iran-us-military.html) — CNBC on SpaceX disputing a report about Iranian use of Starlink. (not read: failed)
- [Starlink and the US-Iran war](https://www.cnbc.com/2026/11/28/elon-musk-starlink-us-iran-war.html) — CNBC's earlier coverage of questions about Starlink terminals in Iran during the conflict. (not read: failed)
- [Iran calls seized Starlink gear lawful spoils of war](https://www.washingtonpost.com/world/2026/11/30/iran-calls-seized-starlink-gear-lawful-spoils-war/) — The Washington Post on Iran's statement about Starlink devices that reached the country. (not read: failed)
- [AWS Quick adds docs, sheets and slides](https://theaieconomy.substack.com/p/aws-quick-docs-sheets-slides) — A report on Amazon's AI-first document, spreadsheet and presentation apps entering preview. (not read: failed)
- [Google backtracks on controversial AI training policy](https://techcrunch.com/2026/11/30/google-backtracks-on-controversial-ai-training-policy/) — TechCrunch on new controls that let users keep their search history out of Google's AI training data. (not read: failed)
- [Tacit's silent dictation headphones](https://www.nytimes.com/2026/12/01/technology/tacit-ai-dictation.html) — The New York Times on a startup's prototype that uses radio waves and AI to turn mouthed words into text. (not read: failed)
- [AWS is making Anthropic's Claude available on-premises for the first time](https://techcrunch.com/2026/12/02/aws-is-making-anthropic-claude-available-on-premises-for-the-first-time/) — TechCrunch on enterprises running Claude in their own data centres through AWS AI Factories and Bedrock. (not read: failed)
- [Nvidia counsel testifies about Jensen Huang and alleged spy](https://www.cnbc.com/2026/12/02/nvidia-tim-teter-jensen-huang-china-congress.html) — CNBC on testimony that an alleged Chinese agent asked Huang for a job, a detail he had not mentioned. (not read: failed)
- [Apple faces shortages of iPhone Duo screens and repair parts](https://www.bloomberg.com/news/articles/2026-12-02/apple-faces-shortages-of-iphone-duo-screens-and-other-repair-parts-amid-cracks) — Bloomberg on repair part shortages as foldable iPhones come back with cracked or bulging displays. (not read: failed)
- [OpenAI and SpaceX reach deal to bring OpenAI models to Grok Build](https://www.reuters.com/business/media-telecom/openai-spacex-reach-deal-bring-openai-models-grok-build-2026-12-03/) — Reuters on OpenAI keeping its models in the coding tool formerly called Cursor. (not read: failed)
- [DeepSeek sets limits on open-source models](https://www.reuters.com/legal/litigation/chinas-deepseek-sets-limits-open-source-models-global-ai-safety-fears-mount-2026-12-03/) — Reuters on DeepSeek saying it may stop releasing weights for its top models over safety concerns. (not read: failed)

### The weekly

- [Neuralink cover story (Life)](https://new.life.com/stories-details/neuralink-noland-arbaugh-cover-story) — Life's profile of Neuralink, with about 30 patients implanted and tens of thousands of applicants waiting. (not read: failed)
- [An interview with AWS CEO Matt Garman](https://stratechery.com/2026/an-interview-with-aws-ceo-matt-garman-about-awss-past-and-future/) — Stratechery's interview covering AWS custom chips, its DuckDB acquisition for agent analytics, and other re:Invent topics. (not read: failed)
- [Elizabeth Warren on Jensen Huang and a DOJ referral](https://thehill.com/homenews/senate/6258348-elizabeth-warren-jensen-huang-doj-referral/) — The Hill on the senator saying Huang lied to Congress. (not read: failed)

## Packages and tools

- [Google Chrome](https://www.google.com/chrome/) — Browser that will stop trusting certificate authority keys using ECDSA P-256 from 15 March 2027 · area: security
- [Amazon Bedrock](https://aws.amazon.com/bedrock/) — AWS's managed model service, now one route for running Claude on-premises · area: ai-llm
- [AWS AI Factories](https://aws.amazon.com/ai/ai-factories/) — AWS hardware and software installed in a customer's own data centre, which can now host Claude · area: devops-infra
- [Claude](https://www.anthropic.com/claude) — Anthropic's model family, available on-premises for the first time · area: ai-llm
- [Grok Build](https://cursor.com) — The AI code editor formerly called Cursor, which keeps access to OpenAI models under the new deal · area: ai-llm
- [DuckDB](https://duckdb.org) — In-process analytical SQL database that AWS has acquired for agent analytics · area: databases-orms

## Worth learning next

- Inventory where your services use RSA or ECDSA/ECDH (TLS certificates, JWT signing, KMS keys, SSH) and track PQC and hybrid key-exchange support in Node.js, OpenSSL and AWS services.
- Learn how hybrid TLS key exchange (e.g. X25519 with ML-KEM) works and how to enable it at load balancers and CDNs.

## Source

- Issue on the web: https://hardcoded.insightmediagroup.io/the-encryption-panic
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a241d30fd499cc5)
