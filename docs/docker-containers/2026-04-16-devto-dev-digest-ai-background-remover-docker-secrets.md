---
title: "I Built a Free AI Background Remover with Next.js 16 & Cloudflare Workers — $0/mo | DEV Digest"
source: "DEV Community"
date: 2026-04-16
topic: docker-containers
tags: [docker, secrets-management, cloudflare-workers, nextjs, performance, digest]
link: ""
gmail_thread: "19d9741dd3eb4dfd"
---

## Summary

A DEV Community digest. The useful items for a backend engineer are a guide to replacing `.env` files with proper Docker secrets, and a Spanish post on Docker Hub pulls failing in Spain when Cloudflare was blocked there during a football match. It also has a $0-a-month AI background remover built on Next.js 16 and Cloudflare Workers, and a live demo on why most web apps are slower than they need to be. The rest are a humour piece on browser tabs and a new series on contributing to Forem, DEV's open-source platform.

## Key takeaways

- Secrets in `.env` files or baked-in environment variables leak through images, `docker inspect` and logs; mount them as Docker/Compose secrets (files under `/run/secrets`) instead. (from issue text)
- Blocking at a shared CDN layer can break unrelated services: when Cloudflare was blocked in Spain during a match, `docker pull` from Docker Hub failed. Keep a registry mirror or pull-through cache so deploys don't depend on one path. (from issue text)
- A side project can run at zero monthly cost on Cloudflare Workers' free tier if it stays within the free limits. (from issue text)

## Links

- [I Built a Free AI Background Remover with Next.js 16 & Cloudflare Workers — $0/mo](https://dev.to/_51c72dc747ba876dd3294/i-built-a-free-ai-background-remover-with-nextjs-16-cloudflare-workers-0mo-5b0p) — Finishing a side project as a free background remover on Next.js 16 and Cloudflare Workers. (not read: fetch limit)
- [The Emotional Terror of Closing a Browser Tab](https://dev.to/the_nortern_dev/the-emotional-terror-of-closing-a-browser-tab-122k) — Humour piece on tab hoarding and a straining laptop. (not read: fetch limit)
- [Stop Using .env Files for Docker Secrets — Try This Instead](https://dev.to/md_umair_88fd7c1b0fa06f96/stop-using-env-files-for-docker-secrets-try-this-instead-2de1) — Why `.env` files and hardcoded variables are weak secret storage in Docker and what to use instead. (not read: fetch limit)
- [Most Apps Are Slower Than They Need to Be — Here's Why (Live Demo)](https://dev.to/sylwia-lask/most-apps-are-slower-than-they-need-to-be-heres-why-live-demo-2hh8) — A live demo of how much modern browsers can do and where apps waste performance. (not read: fetch limit)
- [The Open Sourcerer of Forem: Beyond the UI](https://dev.to/francistrdev/the-open-sourcerer-of-forem-beyond-the-ui-4k7p) — First post in a series on contributing to Forem's codebase. (not read: fetch limit)
- [Docker pull falla en España por Cloudflare y un partido de fútbol](https://dev.to/jtorchia/docker-pull-falla-en-espana-por-cloudflare-y-un-partido-de-futbol-nadie-habla-del-patron-real-1j74) — (Spanish) Cloudflare blocking during a football match broke Docker Hub pulls for developers in Spain; the author looks at the underlying pattern for teams that deploy from there. (not read: fetch limit)

## Packages and tools

- [Next.js](https://www.npmjs.com/package/next) — React framework; version 16 used for the background remover. · area: web-frameworks
- [Cloudflare Workers](https://workers.cloudflare.com/) — Edge serverless platform hosting the tool at no monthly cost. · area: devops-infra
- [Forem](https://github.com/forem/forem) — Open-source platform that runs DEV Community. · area: web-frameworks

## Worth learning next

- Docker and Compose secrets versus Kubernetes Secrets and AWS Secrets Manager for a Node.js service.
- Registry mirrors and pull-through caches (ECR pull-through cache) to keep CI deploys working when Docker Hub is unreachable.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d9741dd3eb4dfd)
