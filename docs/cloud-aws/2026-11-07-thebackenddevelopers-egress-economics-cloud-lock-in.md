---
title: "Egress Economics: Why Cloud Exit Fees Are the New Vendor Lock-In"
source: "The Backend Developers"
date: 2026-11-07
topic: cloud-aws
tags: [aws, cost-optimization, finops, vendor-lock-in]
link: "https://thebackenddevelopers.substack.com/p/egress-economics-why-cloud-exit-fees"
gmail_thread: "1a1b4676a726326d"
---

## Summary
Cloud egress fees are being forced toward zero by the EU Data Act (cost-based by 2025, zero by January 2027), and several providers launched zero-egress programs ahead of the deadline. The post argues the lock-in has not gone away; it has moved from billing to architecture, because data gravity and managed-service dependencies make migration expensive in engineering time. It cites estimates that an unplanned cloud-to-cloud move costs 1.5 to 3 times the annual contract, then lists practical levers to cut transfer costs today and to design for "transactional exit".

## Key takeaways
- Published per-GB egress prices hide extra charges: cross-AZ transfer, NAT gateway processing, API surcharges, and lost volume discounts for bursty traffic.
- With exit fees disappearing, the real switching cost is labour: rewriting against proprietary APIs, running two environments in parallel and retraining the team.
- Biggest savings levers: private interconnects (can cut transfer costs by more than half), keeping chatty workloads in one AZ, compressing and deduplicating before transfer, and serving from a CDN edge.
- A boto3 Cost Explorer script grouped by service is a quick way to find which services drive data-transfer spend.
- OpenCost (Kubernetes-native) and Grafana's cloudcost-exporter give per-workload and near-real-time cost attribution instead of surprise monthly bills.
- Treat exit readiness as ongoing: open standards, portable APIs, data export clauses in contracts, and periodic exit drills.

## Links

- [Cloud Egress Fees Compared: AWS vs. Azure vs. GCP Pricing](https://lowcloud.io/en/blog/cloud-egress-fees) — lowcloud's comparison of internet egress rates at AWS, Azure and Google Cloud, explaining how exit fees feed lock-in, what the EU Data Act changes by 2027, and why to count cross-zone traffic in total cost.
- [Cloud Egress Pricing: AWS vs Azure vs GCP Breakdown](https://www.rack2cloud.com/cloud-egress-pricing-aws-azure-gcp/) — Rack2Cloud's field guide to how AWS, GCP and Azure price data leaving their networks, framing egress as a symptom of data gravity and comparing each provider's tiers and routing options at three traffic volumes.
- [What Is a Cloud Egress Fee? Definition](https://www.isvcosell.com/benchmarks/glossary/cloud-egress-fee) — A glossary entry defining egress fees, separating internet, inter-region and inter-zone transfer, and noting that negotiated rates fall well below the 8 to 12 cent list prices and that the EU Data Act only frees full exits.
- [AWS, Azure and GCP Egress Costs: How to Cut Cloud Egress Fees](https://corepathnetworkgroup.com/blog/escaping-cloud-egress-traps) — CorePath's guide to auditing cloud data-transfer charges from billing data, fixing avoidable traffic first, and noting that private links like Direct Connect or ExpressRoute do not remove transfer costs by themselves.
- [Cloud Egress Fees: AWS vs Google Cloud vs Azure Rates](https://zetservers.com/blog/cloud-egress-fees) — ZetServers compares European egress list rates at AWS, Google, Azure, Oracle and Cloudflare R2, flags easy-to-miss charges like NAT gateway and public IPv4 fees, and covers exit waivers and flat-rate ports.
- [Cloud egress fees explained: the data-transfer bill nobody quotes you](https://cloudprice.app/blog/cloud-egress-fees-explained-aws-gcp-azure) — cloudprice explains how egress, inter-region and inter-zone transfer can cost more than compute for download-heavy workloads, and suggests CDNs, co-locating services, compression and bundled transfer allowances.
- [Public Internet Egress Costs: AWS vs Azure vs GCP vs Hetzner](https://wz-it.com/en/blog/public-internet-egress-costs-comparison-aws-azure-gcp-hetzner/) — WZ-IT works out monthly internet egress costs at 1, 10 and 50 TB on AWS, Azure, GCP and Hetzner, showing Hetzner's 20 TB included traffic and per-TB overage make it far cheaper for traffic-heavy workloads.
- [What Is a Cloud Egress Fee? Definition (VendorBenchmark)](https://vendorbenchmark.com/glossary/cloud-egress-fee) — VendorBenchmark's glossary entry on egress fees, separating internet, inter-region and inter-zone transfer, with sample list and negotiated per-GB rates and a note on the EU Data Act's free egress for full exits.
- [Cloud Vendor Lock-In: Identify, Strategies and Mitigate (PDF)](https://www.ossbig.at/wp-content/uploads/2024/09/CAN_Final_Report-VendorLock-In.pdf) — A report on identifying and mitigating cloud vendor lock-in. (summary from the article)
- [Cloud Vendor Lock-In Dependency Creation: Industry Analysis and Policy](https://sparkco.ai/blog/cloud-computing-vendor-lock-in-dependency-creation) — Sparkco's long analysis of how cloud vendors build customer dependency through technical and contractual means, what it costs buyers, how regulators are responding, and governance and procurement practices to limit it.
- [Cloud Egress Fee War Winds Down as Data Gravity Question Sharpens](https://www.techreaderdaily.com/article/cloud-egress-fee-war-winds-down-as-data-gravity-question-sharpens) — News piece on providers cutting exit fees while data gravity becomes the real lock-in. (not read: failed)
- [Cloud Vendor Lock-In: Real Costs and Mitigation Strategies 2025](https://tcoiq.com/blog/cloud-vendor-lock-in-strategies.html) — Estimates of what lock-in really costs, a likely source for the 1.5 to 3x migration figure. (summary from the article)
- [Vendor Lock-In Exit Strategy: Enterprise Data Portability Guide](https://www.ainformat.com/detail/2707) — A guide to data portability and exit planning. (summary from the article)
- [Multi-Cloud, Vendor Lock-in, and Exit Strategies: Cloudflare, AWS, Azure, GCP](https://inventivehq.com/blog/multi-cloud-strategy-vendor-lock-in-cloudflare-aws-azure-gcp) — InventiveHQ looks at how lock-in arises across Cloudflare, AWS, Azure and Google Cloud through egress costs, proprietary APIs, skills and contracts, arguing for deliberate trade-offs since full independence is unrealistic.
- [2024 in Review: The Year Cloud Lock-In Started Losing](https://dsa-research.org/blog/2024-year-cloud-lockin-losing/) — A year-end review arguing that in 2024 the big clouds waived egress fees for departing customers, the EU Data Act's switching rules took effect, VMware licensing changes pushed users to open alternatives and relicensed projects were forked under neutral foundations. It warns that dependence on proprietary managed services is largely untouched, so this was a shift in momentum rather than an end to lock-in.

## Packages and tools

- [boto3](https://pypi.org/project/boto3/) — AWS SDK for Python; the article uses it to query Cost Explorer and group data-transfer spend by service. · area: devops-infra
- [AWS Cost Explorer](https://aws.amazon.com/aws-cost-management/aws-cost-explorer/) — AWS service for analysing spend, the data source for the boto3 script. · area: devops-infra
- [OpenCost](https://www.opencost.io/) — Kubernetes-native cost monitoring that attributes spend, including network, per workload. · area: observability
- [Grafana cloudcost-exporter](https://github.com/grafana/cloudcost-exporter) — Prometheus exporter that exposes cloud cost data for near-real-time dashboards. · area: observability
- [AWS Cost Optimization Hub](https://aws.amazon.com/aws-cost-management/cost-optimization-hub/) — AWS console feature that gathers cost-saving recommendations. · area: devops-infra
- [Amazon CloudFront](https://aws.amazon.com/cloudfront/) — AWS CDN, cited as a way to serve from the edge and cut origin egress. · area: devops-infra
- [PacketFabric](https://packetfabric.com/) — Network-as-a-service provider for private interconnects between clouds. · area: devops-infra
- [Kubernetes](https://kubernetes.io/) — Orchestrator whose workloads OpenCost attributes cost to. · area: devops-infra

## Worth learning next
- Map your AWS data-transfer line items (cross-AZ, NAT gateway, inter-region) and how VPC endpoints avoid NAT charges.
- Try OpenCost on a Kubernetes cluster to attribute network and compute cost per namespace or deployment.

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/egress-economics-why-cloud-exit-fees
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1b4676a726326d)
