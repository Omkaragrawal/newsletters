---
title: "Coding Challenge #150 - WebSocket Server"
source: "Coding Challenges"
date: 2026-12-12
topic: backend-apis
tags: [websockets, coding-challenges, networking, protocols, tdd]
link: "https://codingchallenges.substack.com/p/coding-challenge-150-websocket-server"
gmail_thread: "1a2697fc956de78c"
---

## Summary

A 15-step challenge to build a WebSocket server from raw TCP without a WebSocket library, following RFC 6455. It goes from parsing the HTTP upgrade request and computing the handshake accept key, through frame decoding, masking, pings, fragmentation, UTF-8 checks and the closing handshake, to concurrency, a chat mode, size limits, keepalive, and passing the Autobahn conformance suite in Docker.

## Key takeaways

- TCP is a stream: one read may hold part of a frame or more than one frame, so read exactly the bytes each frame needs and test the parser by feeding it one byte at a time.
- Handshake: `Sec-WebSocket-Accept` = base64(SHA-1(client key + fixed GUID `258EAFA5-E914-47DA-95CA-C5AB0DC85B11`)); reply 101, or 400 for a bad request, or 426 with `Sec-WebSocket-Version: 13` for an unsupported version.
- Payload length uses three encodings (7-bit up to 125, then 16-bit for 126, 64-bit for 127, big-endian). Reject oversize frames from the header length (close 1009) before reading the payload, or a client can make you allocate gigabytes.
- Client frames must be masked (XOR each byte with key[i mod 4]); unmasked frames, set RSV bits, reserved opcodes, fragmented or >125-byte control frames all get close code 1002.
- Control frames (ping) can arrive between fragments of a message and must be answered immediately without losing the message being assembled; text must be valid UTF-8 across fragment boundaries (else 1007).
- Real servers need keepalive pings with a pong timeout to find dead connections, and must free sockets and memory when clients vanish without a close frame.

## Links

- [RFC 6455: The WebSocket Protocol](https://datatracker.ietf.org/doc/html/rfc6455) — The protocol spec; sections 1.3 (handshake), 5.2 (framing), 5.5 (control frames) and 5.7 (example bytes) drive the challenge. (not read: from issue text)
- [RFC 7692: Compression Extensions for WebSocket](https://datatracker.ietf.org/doc/html/rfc7692) — The permessage-deflate extension suggested as a stretch goal. (not read: from issue text)
- [Autobahn TestSuite](https://github.com/crossbario/autobahn-testsuite) — Industry-standard WebSocket conformance suite run as a fuzzing client against your server, producing an HTML pass/fail report. (not read: from issue text)
- [Coding Challenges Shared Solutions](https://github.com/CodingChallegesFYI/SharedSolutions) — Repository where readers list their solutions. (not read: from issue text)

## Packages and tools

- [websocat](https://github.com/vi/websocat) — Command-line WebSocket client used to test echo, large messages and chat · area: cli-terminal
- [curl](https://curl.se) — Used to send the HTTP upgrade request and inspect handshake responses · area: cli-terminal
- [Docker](https://www.docker.com) — Runs the Autobahn test suite container · area: devops-infra
- [crossbario/autobahn-testsuite](https://hub.docker.com/r/crossbario/autobahn-testsuite) — Docker image of the Autobahn conformance tests (`wstest -m fuzzingclient`) · area: testing

## Worth learning next

- Build it in Node.js on `net.createServer` with a pure frame parser, then compare behaviour against the `ws` package under the Autobahn suite.
- Backpressure on WebSocket sends (socket `write()` returning false, buffered amount) for slow clients in chat mode.

## Source

- Issue on the web: https://codingchallenges.substack.com/p/coding-challenge-150-websocket-server
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2697fc956de78c)
