---
title: "Kontigo: Y Combinator's Venezuelan Sanctions Evasion Startup"
source: "Fintech Business Weekly (Jason Mikula)"
date: 2026-01-11
topic: investing-finance
tags: [fintech, stablecoins, sanctions, compliance, banking-as-a-service]
link: "https://fintechbusinessweekly.substack.com/p/kontigo-ycombinators-venezuela-sanctions"
gmail_thread: "19bad5b78ec039e9"
---

## Summary

An investigative report on Kontigo, a Y Combinator-backed "USDC neobank for Latinos" that the author argues functions as one of two licensed crypto exchanges the Maduro government used to channel oil revenue (largely paid by China in crypto) into Venezuela at a favourable exchange rate. It traces Venezuela's sanctions history since 2015, the failed state "petro" token and the PdVSA-crypto embezzlement scandal, then shows how Kontigo offered Venezuelans JPMorgan Chase virtual accounts through the third-party provider Checkbook, Visa cards issued via Rain, and on- and off-ramps through Stripe's Bridge and Lead Bank, apparently without the banks noticing. It closes with the company's suspicious post-invasion "hack" and a warning that stablecoin infrastructure is repeating the layered third-party risks of banking-as-a-service.

## Key takeaways

- Under capital controls the most profitable business is buying dollars at the official rate and selling at the informal one: Kontigo charged about 540 bolívares per USDC against an official rate near 330, a spread of roughly 210 per dollar.
- Layered infrastructure hides risk: Kontigo reached JPMorgan Chase virtual accounts through Checkbook's "marketplace" wallet product, and AML checks get diluted when each layer (Bridge, Lead Bank, card issuers) only sees part of the flow.
- Banks over-rely on a partner being FinCEN-registered as a money services business and assume that means it is regulated like a bank.
- Check growth claims against public data: Kontigo claimed over $1B in payment volume and 1M monthly users, but its public wallets showed about $93M of inflows on Ethereum and $190.6M on Base; volume was reportedly double-counted and "users" were wallets.
- A take rate far above what the business model allows (claimed revenue against claimed volume) is a red flag.
- "Self-custody" claims mean little if users can't see or control their private keys ("not your keys, not your crypto").
- The author expects more failures in stablecoins, as in BaaS ("when you see one cockroach, there are probably more"), and hopes consumers aren't the ones who pay, as they did with Synapse.

## Links

### Background and sanctions
- [2025 Sanctions Year in Review (Castellum.AI)](https://www.castellum.ai/2025-sanctions-year-in-review-report) — Report on sanctions activity in 2025 that the author used for context. (not read: fetch limit)
- [Kontigo went from $1M to $10M ARR (CEO's blog)](https://jesusviews.substack.com/p/kontigo-went-from-1m-to-10m-arr-in) — The CEO's growth claims the article questions. (not read: fetch limit)
- [Updated criminal indictment (US Department of Justice)](https://www.justice.gov/opa/media/1422326/dl) — Indictment naming Maduro, his wife and son. (not read: fetch limit)
- [Executive Order 13692 (UCSB Presidency Project)](https://www.presidency.ucsb.edu/documents/executive-order-13692-blocking-property-and-suspending-entry-certain-persons-contributing) — Obama's 2015 order that began the Venezuela sanctions programme. (not read: fetch limit)
- [Obama declares Venezuela a national security threat (TIME)](https://time.com/3737536/barack-obama-venezuela-sanctions/) — Coverage of the 2015 sanctions. (not read: fetch limit)
- [Executive Order 13808 (OFAC)](https://ofac.treasury.gov/media/5476/download) — 2017 order targeting Venezuelan government and PdVSA debt. (not read: fetch limit)
- [Executive Order 13827 (GovInfo)](https://www.govinfo.gov/content/pkg/DCPD-201800171/pdf/DCPD-201800171.pdf) — 2018 order banning dealings in the petro. (not read: fetch limit)
- [Executive Order 13850 (OFAC)](https://ofac.treasury.gov/media/5516/download) — 2018 order covering the gold and later oil sectors. (not read: fetch limit)
- [Why did Maduro move gold to Switzerland? (Euronews)](https://www.euronews.com/business/2026/01/07/flight-of-the-bullions-why-did-maduro-move-gold-to-switzerland) — On Venezuela flying 127 tons of gold to Switzerland. (not read: fetch limit)
- [Executive Order 13884 (Federal Register)](https://www.federalregister.gov/documents/2019/08/07/2019-17052/blocking-property-of-the-government-of-venezuela) — 2019 order blocking Venezuelan government property. (not read: fetch limit)
- [Executive Order 13857 (GovInfo)](https://www.govinfo.gov/content/pkg/DCPD-201900053/pdf/DCPD-201900053.pdf) — 2019 order widening the definition of the Venezuelan government. (not read: fetch limit)
- [OFAC expands Venezuela-related sanctions (LBKM Law)](https://www.lbkmlaw.com/news-events-OFAC-Expands-Venezuela-Related-Sanctions.html) — December 2025 designations. (not read: fetch limit)
- [Venezuela inflation (Trading Economics)](https://tradingeconomics.com/venezuela/inflation-cpi) — Inflation data showing persistent triple-digit rates. (not read: fetch limit)
- [Venezuela launches the petro (BBC)](https://www.bbc.com/news/business-43133853) — 2018 launch of the state cryptocurrency. (not read: fetch limit)
- [PDVSA-Crypto: an unprecedented fraud (Transparencia Venezuela, PDF)](https://transparenciave.org/wp-content/uploads/2024/03/PDVSA-CRYPTO-An-precedented-Fraud-with-Tremendous-Economic-and-Social-Impact-_OCT2023.pdf) — Report estimating about $17B stolen in the PdVSA-crypto scheme. (not read: fetch limit)
- [Bitcoin miners trapped in alleged $20B corruption scheme (Forbes)](https://www.forbes.com/sites/digital-assets/2023/04/20/bitcoin-miners-trapped-in-alleged-20-billion-corruption-scheme-in-venezuela/) — The high-end estimate of the scandal. (not read: fetch limit)
- [Venezuela arrests 21 in corruption crackdown (Reuters)](https://www.reuters.com/world/americas/venezuela-arrests-21-corruption-crackdown-11-more-wanted-2023-03-25/) — Arrests after the scandal. (not read: failed)
- [Rotating savings and credit association (Investopedia)](https://www.investopedia.com/terms/r/rotating-credit-and-savings-association.asp) — Explains the ROSCA model Kontigo first described itself as. (not read: fetch limit)
- [Garry Tan named YC president (TechCrunch)](https://techcrunch.com/2022/08/29/garry-tan-is-the-next-president-and-ceo-of-y-combinator/) — YC leadership background. (not read: fetch limit)
- [YC standard deal](https://www.ycombinator.com/deal) — $500k for 7%. (not read: fetch limit)

### How the money moved
- [Banco de Venezuela (OFAC sanctions list)](https://sanctionssearch.ofac.treas.gov/Details.aspx?id=26590) — Sanctioned bank Kontigo off-ramped to. (not read: fetch limit)
- [Banco Bicentenario del Pueblo (OFAC sanctions list)](https://sanctionssearch.ofac.treas.gov/Details.aspx?id=26589) — Another sanctioned Venezuelan bank. (not read: fetch limit)
- [Binance P2P in Venezuela (Binance Square)](https://www.binance.com/en/square/post/25354546894785) — Peer-to-peer crypto market that matched buyers and sellers before exchanges were licensed. (not read: fetch limit)
- [Stablecoin startups spark trouble at JPMorgan (The Information)](https://www.theinformation.com/articles/stablecoin-startups-spark-trouble-jpmorgan) — First report of the Checkbook virtual-account route. (not read: paywall)
- [Virtual account management (J.P. Morgan)](https://www.jpmorgan.com/insights/treasury/liquidity-management/virtual-account-management) — How the bank describes virtual accounts. (not read: fetch limit)
- [Checkbook marketplace docs](https://docs.checkbook.io/docs/products/marketplace/) — Checkbook's embedded "marketplace" product for paying users on a platform's behalf. (not read: fetch limit)
- [Checkbook marketplace payments guide](https://docs.checkbook.io/guides/marketplace/payments/) — Docs on creating wallets for marketplace users. (not read: fetch limit)
- [Stripe closes $1.1B Bridge deal (CNBC)](https://www.cnbc.com/2025/02/04/stripe-closes-1point1-billion-bridge-deal-prepares-for-stablecoin-push-.html) — Stripe's stablecoin infrastructure acquisition. (not read: fetch limit)
- [Kontigo raises $20M seed (Business Insider)](https://markets.businessinsider.com/news/stocks/kontigo-raises-20m-seed-round-to-build-the-bank-of-the-future---a-fast-growing-stablecoin-neobank-1035665859) — Funding announcement listing investors. (not read: fetch limit)
- [Kontigo wallet on Etherscan](https://etherscan.io/address/0x4e80aE5a5f4979fa0947E643b32776a355033107#tokentxns) — Public wallet showing about $93M of inflows. (not read: fetch limit)
- [Kontigo wallet on Basescan](https://basescan.org/address/0x4e80aE5a5f4979fa0947E643b32776a355033107#tokentxns) — Public wallet showing about $190.6M of inflows on Base. (not read: fetch limit)
- [Treasury action against Binance (US Treasury)](https://home.treasury.gov/news/press-releases/jy1925) — Binance's own sanctions history, for context. (not read: fetch limit)
- [The Synapse-Evolve disaster, one year on (Fintech Business Weekly)](https://fintechbusinessweekly.substack.com/p/the-synapse-evolve-disaster-one-year) — The BaaS collapse in which end users lost access to funds. (not read: fetch limit)

### State actors and crypto
- [Russia's use of crypto schemes (RAND)](https://www.rand.org/pubs/commentary/2025/08/russias-use-of-crypto-schemes.html) — Sanctions evasion via crypto. (not read: fetch limit)
- [Iran's Revolutionary Guard and cryptocurrency (Washington Post)](https://www.washingtonpost.com/world/2026/01/09/iran-irgc-revolutionary-guard-cryptocurrency/) — Same pattern in Iran. (not read: paywall)
- [China's facilitation of sanctions evasion (USCC)](https://www.uscc.gov/research/chinas-facilitation-sanctions-and-export-control-evasion) — Congressional commission research. (not read: fetch limit)
- [Venezuela's economy under Maduro (New York Times)](https://www.nytimes.com/2025/10/26/world/americas/trump-maduro-venezuela-economy.html) — Reports oil sold to China for crypto and funnelled through two authorised exchanges. (not read: failed)
- [New forms of corruption and money laundering (Transparencia Venezuela, PDF)](https://transparenciave.org/wp-content/uploads/2025/10/Nuevas-formas-de-corrupcion-y-lavado-de-dinero.pdf) — Report documenting the exchange-rate gap. (not read: fetch limit)
- [Central bank exchange rates (BCV)](https://www.bcv.org.ve/tasas-informativas-sistema-bancario) — Official rate of about 330 bolívares per dollar. (not read: fetch limit)

### Thing to Know and Other Good Reads
- [RFI on a Reserve Bank payment account prototype (Federal Register)](https://www.federalregister.gov/documents/2025/12/23/2025-23712/request-for-information-and-comment-on-reserve-bank-payment-account-prototype) — Federal Reserve request for comment. (not read: fetch limit)
- [Regulation Z non-application to earned wage access (Federal Register)](https://www.federalregister.gov/documents/2025/12/23/2025-23735/truth-in-lending-regulation-z-non-application-to-earned-wage-access-products) — CFPB rule on EWA products. (not read: fetch limit)
- [In the shadow of bank runs: SVB and stablecoins (FEDS Notes)](https://www.federalreserve.gov/econres/notes/feds-notes/in-the-shadow-of-bank-run-lessons-from-the-silicon-valley-bank-failure-and-its-impact-on-stablecoins-20251217.html) — Fed research on stablecoin run risk. (not read: fetch limit)
- [Banks in the age of stablecoins (FEDS Notes)](https://www.federalreserve.gov/econres/notes/feds-notes/banks-in-the-age-of-stablecoins-implications-for-deposits-credit-and-financial-intermediation-20251217.html) — Possible effects on deposits and credit. (not read: fetch limit)
- [Presidentially-connected firms and regulatory independence (SSRN)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5387414) — Todd Phillips' paper. (not read: fetch limit)
- [Trump's 10% credit-card cap (Bloomberg)](https://www.bloomberg.com/news/articles/2026-01-10/trump-s-call-for-10-credit-card-cap-aims-at-banks-crown-jewels) — On the proposed interest-rate cap. (not read: paywall)
- [Jenius Bank employees say the bank is closing (Banking Dive)](https://www.bankingdive.com/news/jenius-bank-employees-say-bank-is-closing-smbc/809256/) — SMBC's digital bank winding down. (not read: fetch limit)
- [Digital asset markup: what will it take to get to yes? (Open Frontier)](https://openfrontier.substack.com/p/digital-asset-markup-what-will-it) — Todd Phillips expects the Senate Banking crypto market-structure markup to pass on party lines, says the bill is incomplete without the Agriculture Committee's CFTC piece, and urges senators to say what they need for 60 votes.
- [Bearer bonds missing in action (Fintech Takes)](https://network.fintechtakes.com/library/d87e29dc-b95f-47b8-9e26-fe7360176155) — Fintech Takes Banking piece. (not read: fetch limit)
- [Fintech Recap: a look back at 2025 (Fintech Business Weekly)](https://fintechbusinessweekly.substack.com/p/fintech-recap-wrapped-a-look-back) — Podcast episode reviewing 2025. (not read: fetch limit)

## Packages and tools

- [Checkbook](https://checkbook.io/) — Digital check and payouts platform whose "marketplace" wallets gave Kontigo users JPMorgan Chase virtual account details. · area: utilities
- [Rain](https://www.rain.xyz/) — Crypto cards-as-a-service issuer behind Kontigo's Visa cards; shut the programme after being contacted. · area: utilities
- [Bridge (Stripe)](https://www.cnbc.com/2025/02/04/stripe-closes-1point1-billion-bridge-deal-prepares-for-stablecoin-push-.html) — Stablecoin infrastructure for fiat-to-stablecoin on- and off-ramps, working with Lead Bank. · area: utilities
- [Chainalysis](https://www.chainalysis.com/) — Blockchain analytics firm quoted on crypto use in sanctioned states. · area: security

## Worth exploring next

- KYC, AML and sanctions screening in payment systems, especially for nested or third-party flows.
- Banking-as-a-service and stablecoin on/off-ramp architecture, and where compliance responsibility sits in each layer.
- Reading on-chain data (Etherscan, Basescan) to verify a company's volume claims.

## Source

- Issue on the web: https://fintechbusinessweekly.substack.com/p/kontigo-ycombinators-venezuela-sanctions
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bad5b78ec039e9)
