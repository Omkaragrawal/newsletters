---
title: "Node Weekly #645: Node security releases to fix a Brotli flaw"
source: "Node Weekly"
date: 2026-10-29
topic: nodejs
tags: [node-weekly, nodejs-releases, security-releases, opentelemetry, typescript]
link: "https://nodeweekly.com/issues/645"
---

## Summary

This issue leads with Node.js 26 "Lithium" becoming the Active LTS line (supported until April 2029), with Node 24 moving to maintenance and Node 27's first alpha arriving under the new annual release schedule. It urges upgrading for the October security releases, which fix ten CVEs including "Node2Shell", a Brotli decoder flaw that can allow remote code execution when decompressing malicious data. It also covers an Express body-parser crash bug, OpenTelemetry JS 3.0, a debate about a JavaScript runtime monoculture after Deno's wind-down, and new tooling such as Reylo and dependency-cruiser.

## Key takeaways

- Node 26 is now the LTS line to target for production; Node 24 is in maintenance, and 22 stays in maintenance until April 2027.
- Upgrade to 26.12.1 / 24.22.1 / 22.23.4: CVE-level fixes include an out-of-bounds write in the bundled Brotli decoder reachable via node:zlib.
- Express's body-parser had a bug where trailing bytes after a gzipped body could crash a process (fixed in 2.4.0 and 1.20.9).
- Node merged an experimental flag to strip TypeScript types inside node_modules, only for packages marked private (e.g. monorepo workspaces).
- OpenTelemetry JS 3.0 ships dual ESM/CJS builds with strict exports maps (deep imports break) and merges the Node, web and base trace SDKs; a Node-org "microtel" repo prototypes built-in telemetry.
- GitHub Actions workflow lockfiles are GA, letting you pin actions and their dependencies.
- Tools: Reylo imports .sql files into TypeScript with inferred types (via TS 7.1 content mappers); dependency-cruiser enforces import rules in CI; Verdaccio 7 adds staged publishing and 2FA.

## Worth learning next

- Planning a Node LTS upgrade in Docker images and CI, and tracking security releases for zlib/HTTP parsing paths.
- Instrumenting Node.js services with OpenTelemetry (traces and metrics) and the 3.0 migration.
