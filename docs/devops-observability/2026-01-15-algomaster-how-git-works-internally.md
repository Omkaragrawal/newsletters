---
title: "How Git Works Internally"
source: "AlgoMaster (Ashish Pratap Singh)"
date: 2026-01-15
topic: devops-observability
tags: [git, version-control, data-structures, compression]
link: "https://blog.algomaster.io/p/how-git-works-internally"
gmail_thread: "19bc12190311ea31"
---

## Summary

A deep dive into Git's internals: Git is a content-addressable store of objects keyed by the SHA-1 of their content. Blobs hold file bytes, trees map names and modes to blobs and subtrees, and commits point to a root tree plus parent commits. The post walks through the .git layout, the working directory / index / repository split, how commits, branches, HEAD, fast-forward and three-way merges and rebases work, and how pack files with delta compression keep repositories small.

## Key takeaways

- Same content means same hash means stored once: a blob has no filename or metadata, so renaming a file creates a new tree but reuses the blob, and copies of the same file cost nothing extra.
- Commits are snapshots, not diffs: each commit points to a full tree; diffs are computed on demand, which is why checkout is fast (Git rebuilds the working tree from one snapshot instead of replaying history).
- A branch is a 41-byte file under .git/refs/heads holding a commit hash; HEAD normally points to a branch (ref: refs/heads/main), and a detached HEAD points straight at a commit, so new commits there can be lost unless you branch.
- Objects live in .git/objects/<first 2 hex>/<remaining 38>, zlib-compressed; the index (.git/index) is the draft of the next commit, which is what lets you split unrelated changes into separate commits.
- Three-way merge uses the merge base plus both tips; only lines changed on both sides conflict. Rebase replays your commits onto the new base, producing new hashes (F1 becomes F1'), and the originals stay recoverable through the reflog.
- Pack files (.pack plus .idx) bundle objects with delta compression during gc, push, fetch and clone: a 1 MB file changed 100 times can shrink from tens of MB of loose objects to a couple of MB.

## Packages and tools

- [Git](https://git-scm.com) — Distributed version control system; plumbing commands like `git cat-file -t/-p` reveal object types and contents · area: devops-infra

## Worth learning next

- Run `git cat-file -p HEAD`, then on its tree and a blob, to walk the object graph of a real repo; then try `git count-objects -v` before and after `git gc`.
- Interactive rebase and the reflog, so rewriting history in a shared Node.js repo is safe.

## Source

- Issue on the web: https://blog.algomaster.io/p/how-git-works-internally
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bc12190311ea31)
