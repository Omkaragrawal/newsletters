---
title: "DEV Community: Scanning Tread Wear Indicators: Two ONNX Detectors (Grid + Heatmap) | DEV Digest"
source: "DEV Community"
date: 2026-12-03
topic: databases
tags: [row-level-security, multi-tenancy, vector-search, docker-desktop, onnx, digest]
link: ""
gmail_thread: "1a23c5e92bca0ec9"
---

## Summary
This DEV Community digest has several database and infrastructure lessons. The strongest is a multi-tenant bug where a missing column default in a signup trigger put new users into a shared tenant as admins, even though row-level security worked as designed. Other items cover a 66,000-document hybrid search engine on Qdrant, why Docker Desktop on Mac looks so memory-hungry, measurements from a $1 VPS, and a CPU-only ONNX vision pipeline.

## Key takeaways
- Row-level security only protects you if tenant assignment is right; a fallback default in a signup trigger can silently grant cross-tenant admin rights.
- Remove risky default values and test tenant provisioning under concurrent inserts.
- Hybrid search can combine dense and sparse vectors, structure-aware chunking and domain synonyms, and skip LLM generation entirely when exact sourcing matters.
- Docker Desktop's large memory figure on Apple Silicon is often guest page cache and memory the VM has not handed back, not live container use.
- Small ONNX models can run on CPU and be combined (a gate classifier plus grid and heatmap detectors) for reliable results.

## Links

- [Scanning Tread Wear Indicators: Two ONNX Detectors (Grid + Heatmap)](https://dev.to/silver_kernel/scanning-tread-wear-indicators-two-onnx-detectors-grid-heatmap-2g17) — Two lightweight ONNX models find tyre wear indicators in photos, one by grid classification and one by heatmap segmentation, behind a classifier that rejects unusable images. Everything runs on CPU and the outputs are merged into a confidence signal. (summary from the issue)
- [Docker Desktop using too much memory on Mac? What the VM is holding](https://dev.to/zernonia/docker-desktop-using-too-much-memory-on-mac-what-the-vm-is-holding-34hc) — Explains that the Linux VM behind Docker Desktop holds page cache and unreturned memory, which inflates Activity Monitor numbers, and gives commands to tell whether it really hurts performance and how to set limits. (summary from the issue)
- [How one column default made strangers admins of each other's data](https://dev.to/yooku98/how-one-column-default-made-strangers-admins-of-each-others-data-and-the-12-tests-that-keep-it-521o) — A signup trigger that left out a column sent unassigned users into a shared legacy tenant with admin rights. The fix removed the fallback default and hardened provisioning against race conditions, backed by 12 tests. (summary from the issue)
- [Why I built my own networking card](https://dev.to/michaeltruong/why-i-built-my-own-networking-card-3jja) — A developer builds a custom digital business card as a small web app for sharing a profile at events. (summary from the issue)
- [Our first measurement report: 33 studies from a $1 VPS host](https://dev.to/sarrph/our-first-measurement-report-33-studies-from-a-1-vps-host-106p) — Reports 33 measurements from cheap Linux servers, including deploy speed, automated attacks, IPv6 adoption, resource use, network tuning, payment fees and reliability over several weeks. (summary from the issue)
- [Building a 66,000-Document Hybrid Search Engine with Qdrant (and Zero LLM Generation)](https://dev.to/davvikq/building-a-66000-document-hybrid-search-engine-with-qdrant-and-zero-llm-generation-2d1p) — A retrieval-only search engine over translated religious rulings that uses structure-aware chunking, dense plus sparse vector fusion, curated synonyms and startup validation to keep recall high without generated answers. (summary from the issue)

## Packages and tools

- [Qdrant](https://qdrant.tech) — Vector database used for the dense and sparse hybrid search engine · area: databases-orms
- [ONNX Runtime](https://onnxruntime.ai) — Runtime for running the tread-wear detection models on CPU · area: ai-llm
- [Docker Desktop](https://www.docker.com/products/docker-desktop) — Local container runtime whose Mac VM memory use is explained · area: devops-infra

## Worth learning next
- Write tests that create users concurrently and assert each lands in the right tenant with the right role.
- Try hybrid dense and sparse retrieval in a vector database for a search feature that must quote sources exactly.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a23c5e92bca0ec9)
