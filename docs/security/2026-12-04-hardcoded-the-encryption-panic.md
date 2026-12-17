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

- [Cryptography Incident Review Group forms amid AI encryption rumors](https://cyberscoop.com/cryptography-incident-review-group-ai-encryption-rumors/) — CyberScoop reports that 21 academic and industry cryptographers formed the Cryptography Incident Review Group to advise on disclosure and preparedness, amid speculation about AI-assisted attacks on encryption that no public finding had verified.
- [Cryptography Incident Review Group](https://cirg.org/) — The group's site says it reviews new cryptanalysis and advises on disclosure and resilience; its one statement is an initial assessment of Anthropic's lattice cryptography findings, dated 30 November 2026.
- [Anthropic to announce it has cracked encryption designed to protect against quantum computers](https://www.theguardian.com/technology/2026/nov/30/anthropic-to-announce-it-has-cracked-encryption-designed-to-protect-against-quantum-computers) — The Guardian's report, ahead of publication, that Anthropic would show a quantum algorithm against ML-KEM. (not read: failed)
- [ML-KEM (Wikipedia)](https://en.wikipedia.org/wiki/ML-KEM) — ML-KEM, formerly Kyber, is the key encapsulation mechanism NIST standardised in 2024 as FIPS 203, letting two parties agree on a shared secret in a way meant to resist quantum computers.
- [NIST](https://www.nist.gov/) — Home page of the US national metrology institute, which develops measurement science, standards and technology.
- [Cryptographer says Anthropic result does not appear to affect Bitcoin or Ethereum](https://www.theblock.co/news/ecosystems/2026-11-30-cryptographer-says-forthcoming-anthropic-result-does-not-appear-to-affect-bitcoin-or-ethereum-448079) — Cryptographer Nadim Kobeissi says he has seen the result Anthropic planned to publish, believes it was found by prompting Claude, and says it does not involve RSA or appear to affect Bitcoin or Ethereum as deployed.
- [RSA cryptosystem (Wikipedia)](https://en.wikipedia.org/wiki/RSA_cryptosystem) — RSA, published in 1977 by Rivest, Shamir and Adleman, is a public-key scheme for encryption and signatures whose security rests on the difficulty of factoring the product of two secret primes.
- [Anthropic AI research on lattice encryption](https://www.npr.org/2026/11/30/nx-s1-6058206/anthropic-ai-lattice-advanced-encryption) — NPR on Anthropic's theoretical papers, which speed up attacks on ML-KEM and ML-DSA only for key sizes far larger than anyone uses. (not read: failed)
- [OpenAI tells researchers to steer clear of cryptography-breaking math](https://www.theinformation.com/articles/openai-tells-researchers-steer-clear-cryptography-breaking-math) — The Information on an internal instruction at OpenAI not to point its models at problems that could break cryptography. (not read: paywall)
- [CISA](https://www.cisa.gov/) — Home page of the US agency that works to reduce cyber and physical security risks, with training, services, guidance and joint statements.
- [NSA](https://www.nsa.gov/) — Home page of the agency that leads US government cryptology, covering foreign signals intelligence and cybersecurity.
- [Office of the National Cyber Director](https://www.whitehouse.gov/oncd/) — The White House office created by the FY2021 NDAA to coordinate national cyber policy, led by a Senate-confirmed director who advises the President.
- [Joint statement on recent advances in cryptographic and cybersecurity capabilities](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities) — CISA, NSA and ONCD say AI companies have disclosed findings that affect some cryptography in use, that the threat is not immediate, and that infrastructure should be upgraded quickly. (not read: failed)
- [NSA advises immediate transition to post-quantum cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) — The NSA urges owners and vendors of National Security Systems to speed up the move to post-quantum cryptography, citing recent discoveries, harvest-now-decrypt-later risk, and the need to inventory dependencies and prioritise CNSA 2.0.
- [Joint statement on post-quantum cryptography (Anthropic)](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) — Nine tech companies, including Anthropic, Amazon, Google and Microsoft, endorse US government guidance to adopt NIST's post-quantum algorithms quickly and pledge to help organisations migrate.
- [Crypto prices sink as US tech companies sound quantum security alarm](https://www.reuters.com/legal/government/crypto-prices-sink-us-tech-companies-sound-quantum-security-alarm-2026-12-03/) — Reuters on crypto markets falling on fears for the elliptic curve signatures that secure blockchains. (not read: failed)
- [NSA asks AI labs to pause cryptographic research](https://www.nytimes.com/2026/12/03/us/cybersecurity-encryption-ai-nsa.html) — The New York Times on the NSA asking Anthropic and OpenAI to halt such research and limit it to a small team working with the agency. (not read: failed)
- [Undisclosed AI breakthroughs behind NSA alert (FT)](https://www.ft.com/content/319cf763-44ce-4597-bfd6-518d73038f39) — The Financial Times reports that unpublished findings, not the released papers, prompted the NSA's warning. (not read: failed)
- [Keeping HTTPS connections safe in Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/) — Chrome will stop trusting CA keys using ECDSA P-256 in chains to its Root Store from 15 March 2027, and is working with CAs on Merkle Tree Certificates for post-quantum authentication, planned for early 2027.
- [Elliptic Curve Digital Signature Algorithm (Wikipedia)](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) — ECDSA applies elliptic-curve cryptography to the Digital Signature Algorithm, giving DSA-level security with much shorter keys, but reusing or badly generating the per-signature random value can leak the private key.
- [Harvest now, decrypt later (Wikipedia)](https://en.wikipedia.org/wiki/Harvest_now,_decrypt_later) — The strategy of storing encrypted data now in the expectation that future advances such as quantum computing will decrypt it, a concern for data that must stay secret for decades.

### Tech news

- [Samsung gears up to debut its first humanoid robot](https://www.reuters.com/world/asia-pacific/samsung-electronics-gears-up-debut-its-first-humanoid-robot-2026-11-29/) — Reuters on Samsung showing a humanoid prototype to its board ahead of a CES 2027 debut. (not read: failed)
- [SpaceX denies Iran used Starlink against US forces](https://www.cnbc.com/2026/11/29/elon-musk-spacex-starlink-iran-us-military.html) — CNBC on SpaceX disputing a report about Iranian use of Starlink. (not read: failed)
- [Starlink and the US-Iran war](https://www.cnbc.com/2026/11/28/elon-musk-starlink-us-iran-war.html) — CNBC's earlier coverage of questions about Starlink terminals in Iran during the conflict. (not read: failed)
- [Iran calls seized Starlink gear lawful spoils of war](https://www.washingtonpost.com/world/2026/11/30/iran-calls-seized-starlink-gear-lawful-spoils-war/) — The Washington Post on Iran's statement about Starlink devices that reached the country. (not read: failed)
- [AWS Quick adds docs, sheets and slides](https://theaieconomy.substack.com/p/aws-quick-docs-sheets-slides) — AWS's Quick workspace, which grew out of QuickSight, is getting native document, spreadsheet and slide apps in staged previews; AWS argues that agents working on live-connected files matter more than the apps themselves.
- [Google backtracks on controversial AI training policy](https://techcrunch.com/2026/11/30/google-backtracks-on-controversial-ai-training-policy/) — Google will add a standalone setting to keep search history out of AI training without turning history off, rolling out globally after criticism from consumer groups and a law firm investigation.
- [Tacit's silent dictation headphones](https://www.nytimes.com/2026/12/01/technology/tacit-ai-dictation.html) — The New York Times on a startup's prototype that uses radio waves and AI to turn mouthed words into text. (not read: failed)
- [AWS is making Anthropic's Claude available on-premises for the first time](https://techcrunch.com/2026/12/02/aws-is-making-anthropic-claude-available-on-premises-for-the-first-time/) — At re:Invent, AWS and Anthropic said enterprises can run Claude in their own data centres through AWS AI Factories and Bedrock, with Nitro v7 hardware isolating prompts and outputs from both companies.
- [Nvidia counsel testifies about Jensen Huang and alleged spy](https://www.cnbc.com/2026/12/02/nvidia-tim-teter-jensen-huang-china-congress.html) — CNBC on testimony that an alleged Chinese agent asked Huang for a job, a detail he had not mentioned. (not read: failed)
- [Apple faces shortages of iPhone Duo screens and repair parts](https://www.bloomberg.com/news/articles/2026-12-02/apple-faces-shortages-of-iphone-duo-screens-and-other-repair-parts-amid-cracks) — Bloomberg on repair part shortages as foldable iPhones come back with cracked or bulging displays. (not read: failed)
- [OpenAI and SpaceX reach deal to bring OpenAI models to Grok Build](https://www.reuters.com/business/media-telecom/openai-spacex-reach-deal-bring-openai-models-grok-build-2026-12-03/) — Reuters on OpenAI keeping its models in the coding tool formerly called Cursor. (not read: failed)
- [DeepSeek sets limits on open-source models](https://www.reuters.com/legal/litigation/chinas-deepseek-sets-limits-open-source-models-global-ai-safety-fears-mount-2026-12-03/) — Reuters on DeepSeek saying it may stop releasing weights for its top models over safety concerns. (not read: failed)

### The weekly

- [Neuralink cover story (Life)](https://new.life.com/stories-details/neuralink-noland-arbaugh-cover-story) — Life profiles Noland Arbaugh, the first Neuralink implant recipient in 2024, who controls a cursor by thought, and traces the company's development, FDA approval and the ethical debate around it.
- [An interview with AWS CEO Matt Garman](https://stratechery.com/2026/an-interview-with-aws-ceo-matt-garman-about-awss-past-and-future/) — Stratechery's interview covering AWS custom chips, its DuckDB acquisition for agent analytics, and other re:Invent topics. (not read: paywall)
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
