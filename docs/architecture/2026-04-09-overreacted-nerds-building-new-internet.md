---
title: "The nerds are building a new internet"
source: "Overreacted (Dan Abramov)"
date: 2026-04-09
topic: architecture
tags: [at-protocol, protocol-design, conference-talks, npmx]
link: ""
gmail_thread: "19d6ef3c73ea78d4"
---

## Summary

Short post from Dan Abramov after AtmosphereConf 2026. His talk on Inlay, a project for remixable social UI components that live directly on the AT Protocol, is now online. He points to his earlier explainers on atproto, a set of attendee write-ups on the conference, and the npmx keynote as the best entry point, and links the full talk playlist.

## Key takeaways

- Inlay explores UI components stored as data on the AT Protocol, so social apps can share and remix each other's components rather than only each other's records.
- The atproto ecosystem feels like early React: everything composes with everything, nobody knows the best patterns yet, and people ship fast.
- For a backend engineer the interesting idea is the data model: user-owned repositories of typed records that any app can read and write, with apps as views over shared data.
- The npmx keynote is recommended as a start; it is nominally about an npm registry browser built on atproto, but really about the community.

## Links

- [Inlay (source on Tangled)](https://tangled.org/danabra.mov/inlay/tree/main) — Repository for Inlay, Dan's social-components project on atproto. (not read: fetch limit)
- [Open Social](https://overreacted.io/open-social/) — Dan's essay on why open social protocols let users own their data and move between apps. (not read: fetch limit)
- [A Social Filesystem](https://overreacted.io/a-social-filesystem/) — Dan's explainer framing atproto as a filesystem of user-owned records that apps read and write (see the existing note on it).
- [Why I'm betting on ATProto (and why you should, too)](https://longform.social/post/did:plc:4hodhjl2kposuchzvpiviwps/3mjpdo4ylyy23) — Brittany Ellich's post-conference case for building on atproto. (not read: fetch limit)
- [AtmosphereConf 2026 talk playlist](https://www.youtube.com/playlist?list=PLyIg0j_mbb2s6ZU_r5_9xsDJJBda8Tuv_) — Every recorded talk, including Dan's Inlay talk and the npmx keynote. (not read: failed)
- [AtmosphereConf schedule](https://atmo.rsvp/p/atmosphereconf.org) — Schedule that can be filtered to recorded sessions. (not read: fetch limit)
- Other write-ups linked in the issue (only tracking links in the mail): "In the Atmosphere" by Tom, "State of the Atmosphere (CONF 2026)" by Brookie, "Reflections on AtmosphereConf" by Laurens, and "The nerds are building a new internet, and I could feel it in the room" by Tim, all attendee reflections on the conference's energy. (not read: failed)

## Packages and tools

- [npmx](https://npmx.dev) — Alternative npm registry browser built on atproto, subject of the conference keynote · area: build-tooling
- [Tangled](https://tangled.org) — Git hosting built on the AT Protocol, where Inlay lives · area: devops-infra

## Worth learning next

- The AT Protocol data model (repos, lexicons, records) and how it compares with event sourcing.
- How npmx reads registry data and what an atproto-backed developer tool looks like.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d6ef3c73ea78d4)
