---
title: "Software Supply Chains: The Backend's New Attack Surface"
source: "The Backend Developers"
date: 2026-10-28
topic: security
tags: [supply-chain-security, npm, python, ci-cd, secrets-management]
link: "https://thebackenddevelopers.substack.com/p/software-supply-chains-the-backends"
gmail_thread: "1a17f5139cfda113"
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

## Links

- [Supply Chain Attacks 2026: npm, PyPI, VS Code, AI Agents, 0 CVEs](https://phoenix.security/accelerating-supply-chain-attacks-npm-pypi-vsx-ai-enabled-2026/) — Source for the article's framing that malicious packages need no CVE, only an install, across npm, PyPI, VS Code extensions and AI agent tooling. (summary from the article)
- [Supply Chain Attack Statistics 2026](https://www.stingrai.io/blog/supply-chain-attack-statistics-2026) — A statistics roundup on supply-chain attack volumes. (summary from the article)
- [Four More Supply Chain Attacks Hit npm and PyPI](https://blog.gitguardian.com/shai-hulud-npm-pypi-supply-chain-attacks/) — GitGuardian covers four attacks on npm and PyPI between June and mid-July 2026: a PyPI worm variant, typosquatted payment SDKs stealing CI secrets, a stolen npm token used to backdoor Jscrambler packages, and a hijacked AsyncAPI pipeline that published malware with valid provenance. It argues all four went after developer and build credentials, so teams need a secrets inventory before an incident.
- [CI/CD Incidents](https://www.stepsecurity.io/incidents) — StepSecurity's tracker of CI/CD and package compromise incidents. (summary from the article)
- [Software Supply Chain Attacks in 2026 and What the Data Shows](https://tuxcare.com/blog/supply-chain-broke-in-2026/) — A data-driven look at 2026 supply-chain attacks. (summary from the article)
- [The Evolving Software Supply Chain Attack Surface](https://www.sonatype.com/state-of-the-software-supply-chain/2026/open-source-malware) — Sonatype reports more than 454,600 new malicious open-source packages found in 2025, for a known total above 1.2 million across npm, PyPI, Maven Central, NuGet and Hugging Face. It describes a shift to organised campaigns against developers and build tools, including state-linked groups, self-replicating npm worms like Shai-Hulud, and risks from malicious AI models and coding agents.
- [Supply Chain Attacks Impact NPM, PyPI, Docker Hub](https://linuxsecurity.com/features/supply-chain-attacks-npm-pypi-docker) — Covers attacks across npm, PyPI and Docker Hub. (summary from the article)
- [The npm Threat Landscape: Attack Surface and Mitigations](https://unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/) — Unit 42 tracks how npm attacks escalated after the September 2025 Shai-Hulud worm, with 2026 campaigns stealing developer and CI/CD credentials and using stolen tokens to republish packages. It lists mitigations such as install cooldowns, disabling lifecycle scripts and provenance checks.
- [Slopsquatting: When AI Invents Packages Attackers Own](https://www.digitalapplied.com/blog/slopsquatting-ai-hallucinated-packages-supply-chain-defense) — Explains slopsquatting, where attackers register package names that AI assistants hallucinate. (summary from the article)
- [Supply Chain Attacks 2024-2026: XZ, npm, and PyPI Lessons](https://thebrightbyte.com/playbook/expertise/supply-chain-attacks-xz-npm-pypi) — Lessons from the XZ backdoor and npm and PyPI incidents. (summary from the article)
- [Dependency Confusion Attacks: Detection and Defense Guide](https://nohack.net/dependency-confusion-substitution-attacks-defense/) — Explains dependency confusion, where a public package shadows an internal name, and how to defend against it. (summary from the article)
- [How to Automate Vulnerability Remediation in 2026](https://www.endorlabs.com/learn/vulnerability-remediation-automation) — Endor Labs guide to automating dependency vulnerability fixes. (summary from the article)
- [curl | bash | hacked: The Unseen Dangers in Your Dev Lifecycle](https://javapro.io/2026/03/25/curl-bash-hacked-the-unseen-dangers-in-your-dev-lifecycle/) — On the risks of piping install scripts straight into a shell. (summary from the article)
- [npm Supply Chain Attack: North Korea Hits Mastra AI 2026](https://tech-insider.org/npm-supply-chain-attack-2026/) — Reports an npm attack attributed to North Korean actors that targeted the Mastra AI ecosystem. (summary from the article)
- [Slopsquatting and Typosquatting: How to Detect AI-Hallucinated Malicious Packages](https://cloudsmith.com/blog/slopsquatting-and-typosquatting-how-to-detect-ai-hallucinated-malicious-packages) — Cloudsmith's guide to spotting typosquatted and hallucinated package names. (summary from the article)

## Packages and tools

- [pip](https://pip.pypa.io/) — Python package installer; installing a source package can run setup.py code with the user's permissions. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Node.js package manager whose lifecycle scripts (postinstall and friends) run on install. · area: build-tooling
- [setuptools](https://pypi.org/project/setuptools/) — Python packaging library used in the article's malicious setup.py example. · area: build-tooling
- [requests](https://pypi.org/project/requests/) — Popular Python HTTP library, used as a typosquatting target example. · area: http-networking
- [urllib3](https://pypi.org/project/urllib3/) — Python HTTP library, another typosquatting target example. · area: http-networking
- [colorama](https://pypi.org/project/colorama/) — Python terminal colour library, cited with the "colorma" typosquat. · area: cli-terminal
- [LiteLLM](https://pypi.org/project/litellm/) — LLM gateway library named among packages hit by supply-chain compromises. · area: ai-llm
- [elementary-data](https://pypi.org/project/elementary-data/) — Data observability package named among compromised packages. · area: observability
- [Dependabot](https://github.com/dependabot) — GitHub's automated dependency update tool, part of the defence layers discussed. · area: security
- [Snyk](https://snyk.io/) — Dependency and code security scanner, part of the defence layers discussed. · area: security
- [Sigstore](https://www.sigstore.dev/) — Signing and transparency-log tooling for verifying package provenance. · area: security
- [SLSA](https://slsa.dev/) — Framework of supply-chain integrity levels for build provenance. · area: security
- [JFrog Artifactory](https://jfrog.com/artifactory/) — Artifact registry vendor named in the defence discussion around controlling where packages are pulled from. · area: devops-infra
- [StepSecurity](https://www.stepsecurity.io/) — CI/CD security company whose public incident tracker the article cites. · area: security
- [GitHub Copilot](https://github.com/features/copilot) — AI coding assistant named, with ChatGPT, as a source of hallucinated package names that slopsquatters register. · area: ai-llm

## Worth learning next

- npm equivalents: `--ignore-scripts`, scoped private registries to prevent dependency confusion, and lockfile review for new transitive deps.
- Keeping long-lived cloud credentials off developer machines and CI (OIDC federation to AWS, short-lived tokens).

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/software-supply-chains-the-backends
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a17f5139cfda113)
