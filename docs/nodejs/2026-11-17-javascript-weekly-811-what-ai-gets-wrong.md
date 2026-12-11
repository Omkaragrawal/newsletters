---
title: "JavaScript Weekly #811: The top 10 things AI gets wrong in web development"
source: "JavaScript Weekly"
date: 2026-11-17
topic: nodejs
tags: [javascript, nodejs, supply-chain, csp, error-handling]
link: "https://javascriptweekly.com/issues/811"
---

## Summary

A JavaScript ecosystem roundup. The items most relevant to a backend Node engineer are new Node.js security releases, a third-party script supply-chain attack that CSP helped contain, an article on how much of an Error object survives serialisation and logging, and a Chrome team checklist of mistakes coding agents make in web code.

## Key takeaways

- Node.js 26.13.1, 24.22.3 and 22.23.5 are security releases fixing an HTTP/2 flaw that lets clients crash a server and an HTTPS bug that can leak other connections' memory; patch servers promptly.
- A compromised A/B-testing vendor injected a malicious script into major sites; Content Security Policy and Subresource Integrity limited the damage where configured.
- JSON.stringify(err) can return {} because Error properties are non-enumerable; check how stack, cause chains and worker boundaries survive in loggers such as Pino and Winston.
- Coding agents often fall back on dated patterns and miss modern platform features and security defences (passkeys, XSS protections), so review their output with a checklist.
- AWS released an official local emulator covering many service APIs, aimed partly at agent-driven development and testing.

## Worth learning next

- Error serialisation and cause chains in Pino for structured Node.js logging.
- A CSP and SRI policy for any frontend your APIs serve.
