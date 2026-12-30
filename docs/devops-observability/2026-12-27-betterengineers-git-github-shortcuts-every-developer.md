---
title: "Git & GitHub Shortcuts: Commands Every Developer Should Know"
source: "Better Engineering from Better Engineers"
date: 2026-12-27
topic: devops-observability
tags: [git, github, developer-productivity]
link: "https://betterengineers.substack.com/p/and"
gmail_thread: "1a2b57d7b748e819"
---

## Summary

A Git cheat sheet framed around one day of work on an e-commerce app: setting up a repo, the add-commit-push loop, branching alongside a teammate, undoing mistakes, stashing work for an urgent production fix, managing remotes, and inspecting history to find who introduced a bug. Each step lists the handful of commands that cover it.

## Key takeaways

- Know which undo is safe: `git revert <commit>` adds a new commit and is safe on shared branches, while `git reset --hard` and `git clean -fd` throw away work and cannot be undone easily.
- `git stash` / `git stash pop` lets you drop unfinished work to fix an urgent bug without a half-done commit; `apply` keeps the stash, `pop` removes it.
- `git bisect` binary-searches history for the commit that introduced a bug, and `git blame` shows who last touched each line.
- `git push -u origin <branch>` sets the upstream once so later `push`/`pull` need no arguments; `git push origin --delete <branch>` removes a remote branch.
- `git restore` discards unstaged changes, while `git reset <file>` only unstages.

## Links

- [Git & GitHub Shortcuts](https://betterengineers.substack.com/p/and) — The post itself, read from the email; it has no other content links.

## Packages and tools

- [Git](https://git-scm.com/) — Distributed version control; the commands covered. · area: devops-infra
- [GitHub](https://github.com/) — Hosting and collaboration for Git repositories. · area: devops-infra

## Worth learning next

- Practise `git bisect run` with a test script to find a regression automatically.
- Learn `git reflog` for recovering from a bad reset or rebase.

## Source

- Issue on the web: https://betterengineers.substack.com/p/and
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2b57d7b748e819)
