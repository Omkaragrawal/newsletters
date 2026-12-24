---
title: "Design the frontend of the Google drive"
source: "Learnersbucket's Newsletter"
date: 2026-06-03
topic: system-design
tags: [frontend-system-design, system-design-interview, websockets, offline-first, file-uploads]
link: "https://learnersbucket.substack.com/p/design-the-frontend-of-the-google"
gmail_thread: "19e8d2e89e4c3052"
---

## Summary

A short announcement post for a frontend system design article on building the Google Drive web app, the author's 24th in the series. The mail itself lists the ten features the article designs, each with the concrete mechanism behind it: chunked resumable uploads, a role-based sharing model, real-time sync, a virtualized file list, link sharing, previews, optimistic updates, offline support, drag-and-drop folders and version history. The full article is not linked from the post, so this note is built from that feature list (partial).

## Key takeaways

- Resumable uploads: split files over 5 MB into chunks, send them in parallel batches of 3, and persist the upload session id in IndexedDB so an upload survives a page refresh.
- Real-time sync splits by tab state: WebSocket pushes for active tabs, 60-second delta polling for backgrounded tabs, and a catch-up fetch on reconnect.
- Sharing uses four roles (Owner, Editor, Commenter, Viewer) with permissions inherited from parent folders, and the UI must show inherited and direct collaborators differently.
- Every mutation (rename, move, delete, role change) is applied optimistically and rolled back with an error toast if the API call fails.
- Offline mode: a service worker caches folder listings and thumbnails, and an IndexedDB mutation queue replays pending changes when the connection returns.
- Restoring an old version creates a new head version instead of overwriting history.
- Big folders stay fast with list virtualization (only visible rows in the DOM); drag-and-drop uses an enter counter to avoid flicker and webkitGetAsEntry() to walk dropped folders.

## Packages and tools

- [TanStack Virtual](https://tanstack.com/virtual) — Headless list and grid virtualization, used for the file list · area: frontend-ui

## Worth learning next

- Designing the backend side of resumable chunked uploads (S3 multipart upload, session ids, idempotent chunk writes).
- Fallback strategies between WebSockets and polling, and delta-sync APIs for reconnecting clients.

## Source

- Issue on the web: https://learnersbucket.substack.com/p/design-the-frontend-of-the-google
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e8d2e89e4c3052)
