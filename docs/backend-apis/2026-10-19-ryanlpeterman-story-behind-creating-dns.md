---
title: "The Story Behind Creating DNS | Paul Mockapetris"
source: "Developing Dev"
date: 2026-10-19
topic: backend-apis
tags: [dns, networking, caching, distributed-systems, ttl]
link: "https://www.developing.dev/p/e071-paul-mockapetris"
gmail_thread: "1a1544ede5ad7980"
---

## Summary

A podcast transcript in which Paul Mockapetris, the inventor of DNS, explains how the Internet went from one centrally maintained hosts file to a delegated, hierarchical naming system. He covers the design choices (a tree namespace of any depth, delegated management, lookups that walk down from the root), how TTL-based caching answered worries about performance, and how he migrated the network by loading the old host table into DNS every day. He also discusses why DNS is becoming more centralized at hyperscalers, the odd economics of country-code domains such as .nu and .ai, and how the RFC process changed once the IETF formed.

## Key takeaways

- Before DNS, every machine relied on a single hosts file maintained by the SRI NIC; registrations went through a growing phone-staffed office, which did not scale.
- DNS is a tree: resolution starts at the root, and each server only needs to know how to reach one level further down, so a resolver configured with the root servers can always find any name.
- There were three root servers at launch; today there are 13 root "clouds" of servers.
- Every answer carries a TTL, so resolvers cache records for seconds to a day; most lookups hit the cache and the network round-trips are paid rarely.
- Migration ran both systems side by side: the official host table was loaded into DNS daily, so DNS users saw everything while early adopters added names only to DNS.
- DNS hosting is drifting to a few large providers because running it has become complex; for big companies, faster resolution means more revenue.
- The original DNS RFCs (1983) predate the IETF (first met in 1986); RFCs now range from informational notes to standards-track documents with heavy process.

## Links

- [The Story Behind Creating DNS | Paul Mockapetris (YouTube)](https://www.youtube.com/watch?v=LT4iVeUoL18) — Video version of the roughly 54-minute interview, where Mockapetris walks through why he built DNS, the design choices behind it and how he got into computing.
- [Domain Name System (Wikipedia)](https://en.wikipedia.org/wiki/Domain_Name_System) — Reference article on the distributed naming service that turns domain names into IP addresses; it credits Mockapetris with the design, introduced in November 1983 and specified in RFCs 1034 and 1035, running on port 53 over UDP and TCP.
- [ARPANET (Wikipedia)](https://en.wikipedia.org/wiki/ARPANET) — Describes the US Defense Department network started in 1969, the first wide-area packet-switched network with distributed control, whose TCP/IP technology became the Internet's base before it was retired in 1990. Its growing host count is what made one shared hosts file unworkable.
- [Massachusetts Institute of Technology (Wikipedia)](https://en.wikipedia.org/wiki/Massachusetts_Institute_of_Technology) — Article on the private research university in Cambridge, Massachusetts, founded in 1861, including its Media Lab founded in 1985; Mockapetris studied physics there and worked with the Architecture Machine Group that became the Media Lab.
- [Name server (Wikipedia)](https://en.wikipedia.org/wiki/Name_server) — Explains that a name server answers directory lookups by turning names into identifiers such as IP addresses, either as an authoritative server for its zones or as a recursive resolver that caches answers for a set time. In the interview, the first DNS question is always which name server to ask.
- [Table d'hôte (Wikipedia)](https://en.wikipedia.org/wiki/Table_d'h%C3%B4te) — Explains the restaurant set menu offered at a fixed price, named after the host's shared table at French inns. The newsletter's auto-linker attached it to "host table", so it has nothing to do with the old Internet hosts file.
- [Root name server (Wikipedia)](https://en.wikipedia.org/wiki/Root_name_server) — Explains that root servers answer for the root zone and refer queries on to each top-level domain's servers; there are 13 logical identities (a to m), a limit from old UDP packet sizes, but anycast spreads them over about 1,950 physical instances. Mockapetris notes there were three at launch.
- [Bitcoin (Wikipedia)](https://en.wikipedia.org/wiki/Bitcoin) — Wikipedia's article on Bitcoin, the first decentralised cryptocurrency, covering its blockchain ledger, mining, fixed 21 million supply and halvings, and its contested history as money or speculation.
- [Anguilla (Wikipedia)](https://en.wikipedia.org/wiki/Anguilla) — Overview of the small British Overseas Territory in the Caribbean; it notes that .ai domain fees brought in about US$39 million in 2024, roughly a quarter of government revenue, which is Mockapetris's example of how odd country-code domain economics got.
- [Artificial intelligence (Wikipedia)](https://en.wikipedia.org/wiki/Artificial_intelligence) — Wikipedia's overview of AI: what the field is, its history of hype cycles and funding winters since 1956, the main techniques from search and logic to neural networks, and the risks people worry about today.
- [Request for Comments (Wikipedia)](https://en.wikipedia.org/wiki/Request_for_Comments) — Describes the numbered memo series, mostly published by the IETF, which began with RFC 1 in April 1969; each RFC carries one status (informational, experimental, best current practice, standards track or historic) and is never edited after publication. He recalls the early DNS RFCs being simply written and posted.
- [Internet Engineering Task Force (Wikipedia)](https://en.wikipedia.org/wiki/Internet_Engineering_Task_Force) — Describes the volunteer standards body behind protocols such as TCP/IP, run by working groups on rough consensus and running code, under the Internet Society since 1993; its first meeting was in January 1986 with 21 researchers, three years after the DNS spec.
- [IBM (Wikipedia)](https://en.wikipedia.org/wiki/IBM) — Article on the Armonk-based technology company founded in 1911, tracing it from punch-card tabulators and mainframes to cloud, AI and quantum work; as a student Mockapetris had a part-time job there with near-unlimited use of a big machine.
- [Large language model (Wikipedia)](https://en.wikipedia.org/wiki/Large_language_model) — Wikipedia's overview of large language models: how transformer-based LLMs are trained and used, their history from n-gram models to GPT and reasoning models, and limits such as hallucinations and bias.
- [SoftBank Group (Wikipedia)](https://en.wikipedia.org/wiki/SoftBank_Group) — Article on the Tokyo investment holding company founded by Masayoshi Son in 1981 as a software distributor, whose 2017 Vision Fund is described as the largest tech-focused venture fund; he tells a story about introducing SoftBank to a startup and how differently such investors think about scale.

## Packages and tools

- [Cloudflare](https://www.cloudflare.com/) — Named as one of the hyperscalers that now host a growing share of the world's DNS, a centralization trend he regrets. · area: http-networking

## Worth learning next

- How recursive resolvers, TTLs and negative caching interact with Node.js `dns.lookup` versus `dns.resolve`
- DNS-based service discovery and failover on AWS Route 53 and in Kubernetes CoreDNS

## Source

- Issue on the web: https://www.developing.dev/p/e071-paul-mockapetris
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1544ede5ad7980)
