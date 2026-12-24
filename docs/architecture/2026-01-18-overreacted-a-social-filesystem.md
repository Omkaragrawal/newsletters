---
title: "A Social Filesystem"
source: "Overreacted (Dan Abramov)"
date: 2026-01-18
topic: architecture
tags: [protocol-design, data-modeling, schema-evolution, at-protocol, event-driven]
link: "https://overreacted.io/a-social-filesystem/"
gmail_thread: "19bd13222e61b941"
---

## Summary

Dan Abramov explains the AT Protocol (the protocol behind Bluesky) by analogy with files on a personal computer: your documents outlive the app that made them because the file format, not the app, is the contract. In "open social", each user owns a repository (an "everything folder") of JSON records such as posts, likes and follows, and apps become derived views that index many users' repositories. The post walks through record design, record keys, Lexicon schemas, reverse-DNS collections, five attempts at a stable identity ending in DIDs, `at://` URIs, signed Merkle-tree repositories and event streams, with live examples (pdsls, Sidetrail, teal.fm, Blento, a custom For You feed).

## Key takeaways

- Store only what the user actually authored in their record; derived data such as like or reply counts is computed by apps from other users' records that link back. This is the same "source of truth plus derived views" split as event sourcing or CQRS.
- Record keys are TIDs: 13-character, base32-sortable, locally generated timestamp IDs, so sorting keys alphabetically sorts them chronologically and no central ID service is needed. Singletons use fixed keys like `self`.
- Schemas (Lexicons) can only evolve in backward-compatible ways: a change must never make old valid records invalid; a breaking change means a new collection name (for example `fm.teal.alpha.feed.play`).
- "There is no lexicon police": anyone can write anything into any collection, so every app treats records as untrusted input and validates on read, ignoring junk.
- Identity must survive host and handle changes: hosts and domains can be lost, so the protocol uses a DID (usually did:plc, derived from the hash of a signed genesis operation) that resolves to current hosting, handle and public key. The PLC registry is still a central directory, though its operations are signed and auditable.
- Repositories are hash trees of signed commits, so relays can retransmit change events with proofs and apps can verify data they did not get from the source host.

## Links

- [Excalidraw](https://excalidraw.com/) — Browser whiteboard used as an example of an app that reads and writes an open file format. (not read: from issue text)
- [File over app](https://stephango.com/file-over-app) — Steph Ango argues that digital work lasts only when saved as files you own in readable formats, since every app is eventually obsolete.
- [AT Protocol](https://atproto.com/) — Home of the protocol the post describes. (not read: from issue text)
- [Bluesky](https://bsky.app/) — The largest app built on the protocol. (not read: from issue text)
- [Leaflet](https://leaflet.pub/), [Tangled](https://tangled.org/), [Semble](https://semble.so/), [Wisp](https://wisp.place/) — Other apps that store their data in users' AT Protocol repositories (publishing, git hosting, link curation, static sites). (not read: from issue text)
- [Open Social](https://overreacted.io/open-social/) — Earlier post arguing that, like open source beat closed software, social data should live in user-owned repositories any app can read, so users can leave a platform without losing their graph.
- [TID spec](https://atproto.com/specs/tid) — Defines Timestamp Identifiers: 64-bit sortable IDs written as fixed 13-character base32-sortable strings, used for record keys and repo revisions.
- [Why not RDF in the AT Protocol?](https://www.pfrazee.com/blog/why-not-rdf) — Paul Frazee explains choosing a document model over RDF and adding namespaced IDs, references and open unions on top of JSON-Schema-like types to create Lexicon.
- [MLF](https://mlf.lol/) and [typelex](https://typelex.org/) — Alternative syntaxes for writing Lexicon schemas. (not read: from issue text)
- [jacquard](https://tangled.org/nonbinary.computer/jacquard) — Rust bindings generated from Lexicons. (not read: from issue text)
- [standard.site](https://standard.site/) — A shared lexicon effort for cross-site syndication of long-form posts. (not read: from issue text)
- [UFOs](https://ufos.microcosm.blue/) and [Lexicon Garden](https://lexicon.garden/) — Tools to discover which collections exist on the network and to browse published lexicons; [adding lexicons](https://lexicon.garden/help/adding-lexicons) covers the DNS setup for publishing one. (not read: from issue text)
- [goat](https://github.com/bluesky-social/goat) — Bluesky's CLI, used here as a lexicon linter. (not read: from issue text)
- [pdsls](https://pdsls.dev/) — File-manager-style browser for any user's repository; the post links [the author's own repo](https://pdsls.dev/at://danabra.mov). (not read: from issue text)
- [did:plc specification](https://web.plc.directory/spec/v0.1/did-plc) — did:plc is a self-certifying DID controlled by priority-ordered rotation keys; each change is a signed operation chained to the previous one, logged by a directory, with a 72-hour window in which a higher-priority key can override.
- [PLC directory organisation](https://docs.bsky.app/blog/plc-directory-org) — Bluesky's plan to spin the PLC directory out into an independent body. (not read: from issue text)
- [PLC is not perfect](https://updates.microcosm.blue/3lz7nwvh4zc2u) — A community critique of the current PLC setup. (not read: from issue text)
- [Sidetrail query example](https://tangled.org/danabra.mov/sidetrail/blob/main/data/queries.ts#L131) — Code showing handle resolution inside the author's app. (not read: from issue text)
- [Merkle tree](https://en.wikipedia.org/wiki/Merkle_tree) — The hash-tree structure repositories use so their contents can be verified. (not read: from issue text)
- [Relays are affordable to run](https://whtwnd.com/bnewbold.net/3lo7a2a4qxg2l) — A note on the real cost of running a relay that rebroadcasts repository events. (not read: from issue text)
- [pdsfs](https://tangled.org/oppi.li/pdsfs/) — Mounts a repository as a FUSE filesystem. (not read: from issue text)
- [Publishing on the Atmosphere](https://tynanistyping.offprint.app/a/3mcsvjjceei23-publishing-on-the-atmosphere) — A writer's take on publishing through the protocol. (not read: from issue text)
- [Sidetrail](https://sidetrail.app/) and [its source](https://tangled.org/danabra.mov/sidetrail), including [the ingester](https://tangled.org/danabra.mov/sidetrail/blob/main/ingester/src/handler.ts) — The author's app; the ingester syncs records into a local database and deletes rows when records are deleted. (not read: from issue text)
- [Introducing Tap](https://docs.bsky.app/blog/introducing-tap) — Bluesky's tool for syncing a filtered slice of the network into an app's own store. (not read: redirect)
- [Constellation](https://constellation.microcosm.blue/) — A shared backlink index so apps can pool resources instead of each indexing everything. (not read: from issue text)
- [teal.fm](https://teal.fm/), the [teal.fm relay demo](https://teal-viewer.finfet.at/) and its [play lexicon](https://github.com/teal-fm/teal/blob/25d6d8d1d9a2bb2735c74fb4bab5d35f808d120e/lexicons/fm.teal.alpha/feed/play.json) — A music-scrobbling project whose records third-party scrobblers already write, displayed by a community viewer. (not read: from issue text)
- [lex-gql](https://tangled.org/chadtmiller.com/lex-gql) and [its relay example](https://tangled.org/chadtmiller.com/lex-gql/blob/main/examples/relay/src/TrackItem.tsx) — Generates a GraphQL API from lexicons, used by the teal.fm demo. (not read: from issue text)
- [Blento](https://blento.app/) — A link-in-bio page that reads the user's own records, offered as a replacement for [Bento, which is shutting down](https://bento.me/home/bento-sunset). (not read: from issue text)
- [For You feed](https://bsky.app/profile/spacecowboy17.bsky.social/feed/for-you) — A popular third-party Bluesky feed run from a home computer; a feed is [just an endpoint](https://github.com/bluesky-social/feed-generator?tab=readme-ov-file#some-details) returning a list of `at://` URIs. (not read: from issue text)

## Packages and tools

- [@atproto/lex](https://www.npmjs.com/package/@atproto/lex) — Generates TypeScript types and validators from Lexicon schemas. · area: data-validation
- [goat](https://github.com/bluesky-social/goat) — AT Protocol CLI, including a lexicon linter. · area: cli-terminal
- [pdsls](https://pdsls.dev/) — Web explorer for AT Protocol repositories and records. · area: utilities
- [pdsfs](https://tangled.org/oppi.li/pdsfs/) — Mounts an AT Protocol repository as a FUSE filesystem. · area: utilities
- [lex-gql](https://tangled.org/chadtmiller.com/lex-gql) — Builds a GraphQL layer over lexicon-defined records. · area: http-networking
- [Tap](https://docs.bsky.app/blog/introducing-tap) — Syncs selected AT Protocol repositories and collections into an app's database. · area: messaging-queues
- [feed-generator](https://github.com/bluesky-social/feed-generator) — Starter kit for custom Bluesky feeds served as an endpoint of `at://` URIs. · area: web-frameworks
- [jacquard](https://tangled.org/nonbinary.computer/jacquard) — Rust AT Protocol library with lexicon-generated bindings. · area: utilities

## Worth learning next

- Event sourcing and CQRS: apps as derived read models over an append-only log of user records.
- Backward-compatible schema evolution (Avro/Protobuf rules, expand-contract) and validate-on-read for untrusted input.
- Content-addressed data structures (Merkle trees) and how they make replicated data verifiable.

## Source

- Issue on the web: https://overreacted.io/a-social-filesystem/
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bd13222e61b941)
