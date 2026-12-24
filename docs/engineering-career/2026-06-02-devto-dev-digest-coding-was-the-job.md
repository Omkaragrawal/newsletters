---
title: "I Thought Coding Was The Job | DEV Digest"
source: "DEV Community"
date: 2026-06-02
topic: engineering-career
tags: [soft-skills, ai-generated-code, debugging, websockets, push-notifications, digest]
link: ""
gmail_thread: "19e8945c1fd64f0b"
---

## Summary

A DEV Community digest of seven posts. The lead piece argues that code is only part of a developer's job and that communication and managing client expectations decide whether projects succeed. Two posts look at AI-written code: one finds debugging it took ten times longer than generating it, another says agents handle about 80% of code well but seniors are still needed for the edge cases and state rules in the rest. The others cover a karaoke app rebuilt around a Bun workspace and shared WebSocket contracts, a list of developer tools, and why mobile push notifications fail to arrive.

## Key takeaways

- Code you didn't write yourself carries hidden assumptions and vague names; without your own mental model of it, debugging production failures costs far more than the time saved generating it.
- Agents are strong on scaffolding and boilerplate but optimise for completion over correctness, missing edge cases and illegal state transitions; keep senior review on high-stakes logic such as payments in regulated systems.
- Push notifications often fail outside your app: FCM and APNs sit in between, delivery needs a live device connection and a valid registration token, and OS battery and background-data limits drop messages.
- Defining WebSocket message contracts in one shared package of a monorepo keeps multi-device clients (screen plus phone remotes) in sync.

## Links

- [I Thought Coding Was The Job](https://dev.to/itsugo/i-thought-coding-was-the-job-4bo7) — Why interpersonal skills, clear communication and handling shifting client expectations matter as much as code, in freelance and corporate work. (not read: fetch limit)
- [What was your win this week?](https://dev.to/devteam/what-was-your-win-this-week-i1) — DEV's weekly community thread for sharing small and large wins. (not read: fetch limit)
- [I Spent 10x Longer Debugging AI Code Than Writing It](https://dev.to/harsh2644/i-spent-10x-longer-debugging-ai-code-than-writing-it-15h4) — How AI-generated code's hidden assumptions and naming raised debugging and maintenance load. (not read: fetch limit)
- [I Rebuilt My Karaoke App So Everyone's Phone Could Be a Remote](https://dev.to/lehuygiang28/i-rebuilt-my-karaoke-app-so-everyones-phone-could-be-a-remote-4k8b) — VKara, a browser karaoke app on YouTube's library, rebuilt with a Bun workspace and central WebSocket contracts so phones act as synced remotes. (not read: fetch limit)
- [18 developer tools every developer should use in 2026](https://dev.to/edisonpappi/18-developer-tools-i-use-to-improve-my-workflow-70a) — A list of utilities for spotting wasted re-renders, previewing many screen sizes and turning data structures into diagrams. (not read: fetch limit)
- [AI Agents Are Great at 80% of Our Code. The Other 20% Is Why We Still Need Seniors.](https://dev.to/mickyarun/ai-agents-are-great-at-80-of-our-code-the-other-20-is-why-we-still-need-seniors-3lh5) — Where agents fall short in a regulated codebase: edge cases, illegal state transitions and financial correctness. (not read: fetch limit)
- [Why Mobile Push Notifications Don't Arrive: 3 Critical Reasons](https://dev.to/merbayerp/why-mobile-push-notifications-dont-arrive-3-critical-reasons-akl) — Infrastructure causes of lost pushes: FCM and APNs, stale tokens and OS power management. (not read: fetch limit)

## Packages and tools

- [Bun](https://bun.sh/) — JavaScript runtime whose workspaces structure the rebuilt karaoke app · area: runtime
- [Firebase Cloud Messaging](https://firebase.google.com/docs/cloud-messaging) — Google's push delivery service for Android and web · area: messaging-queues

## Worth learning next

- Reviewing AI-generated code for state machines and edge cases in payment flows
- Designing typed WebSocket message contracts shared across clients
- Push notification delivery: token lifecycle and retry handling

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e8945c1fd64f0b)
