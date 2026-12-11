---
title: "Software Supply Chains: The Backend's New Attack Surface"
source: "The Backend Developers"
date: 2026-10-28
topic: security
tags: [supply-chain-security, npm, python, ci-cd, secrets-management]
link: "https://thebackenddevelopers.substack.com/p/software-supply-chains-the-backends"
---

## Summary

Argues that the package registry, not your application code, is now the main attack surface for backend teams: malicious packages need zero CVEs, only a successful install. It walks through how install-time hooks execute with the developer's full permissions, the main attack variants (typosquatting, dependency confusion, AI "slopsquatting"), Python persistence tricks that survive without the package ever being imported, and why developer laptops and CI runners are targeted for cloud credentials. It closes with a layered defence plan and a small script that baselines persistence files.

## Key takeaways

- Scale: Sonatype counted ~454,600 malicious open-source packages in 2025 (+75% YoY, >1.2M cumulative), from industrialised campaigns such as Shai-Hulud.
- Execution happens at install time (`setup.py`, `pyproject.toml` build backends, npm lifecycle scripts) before any scanning; a matching checksum only proves you got the attacker's exact payload.
- Variants: typosquatting (`request` vs `requests`), dependency confusion (a public package shadowing a private name when the public registry is a fallback), and slopsquatting (registering package names that AI assistants hallucinate).
- Python persistence: `sitecustomize.py` and `.pth` lines starting with `import` run on every interpreter start, even if the malicious package is never imported or is later uninstalled (pattern reported in the LiteLLM and elementary-data compromises).
- Targets are credentials: `~/.aws/credentials`, `GITHUB_TOKEN`, kubeconfig, CI secrets. Attacks go from laptop to cloud in hours, faster than weekly or daily scans.
- Defence in layers: SLSA/Sigstore provenance and SBOMs, blocking (not advisory) Dependabot/Snyk gates in CI, pre-arrival scanning at a registry proxy, manual review of build hooks for new or low-download dependencies, and runtime monitoring of persistence locations (hash and alert on new `.pth`/`sitecustomize` files).

## Worth learning next

- npm equivalents: `--ignore-scripts`, scoped private registries to prevent dependency confusion, and lockfile review for new transitive deps.
- Keeping long-lived cloud credentials off developer machines and CI (OIDC federation to AWS, short-lived tokens).
