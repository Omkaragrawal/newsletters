---
title: "Coding Challenge #149 - BLAKE3 Hash"
source: "Coding Challenges"
date: 2026-12-05
topic: security
tags: [cryptography, hashing, coding-challenge, tdd]
link: "https://codingchallenges.substack.com/p/coding-challenge-149-blake3-hash"
---

## Summary

A step-by-step challenge to build your own `b3sum`, the command-line tool for the BLAKE3 cryptographic hash. It goes from the compression function to single-block and single-chunk hashing, the chunk tree for arbitrary input, extended output, a real CLI with streaming and error handling, keyed hashing (MAC) and key derivation, and finally the official test vectors.

## Key takeaways

- BLAKE3 (2020) is much faster than SHA-2/SHA-3 and is built from add, XOR and rotate, a few constants and a tree; it shares SHA-256's IV.
- The compression function mixes an 8-word chaining value, a 16-word block, a 64-bit counter, block length and flags over 7 rounds of the G function with a fixed message permutation; words are little-endian and arithmetic wraps at 32 bits.
- Chunks are up to 1,024 bytes (16 x 64-byte blocks); short final blocks are zero-padded but the real length is passed in; chunk start/end/parent/root flags must be set exactly right.
- Longer inputs form a tree: each chunk hashed with its index as counter, parents combine pairs, the left subtree holds the largest power-of-two number of chunks; only the root compression gets the root flag.
- Output is extendable (repeat root compression with an output counter); keyed mode uses a 32-byte key as the starting chaining value; derive-key mode hashes a context string first and uses the result as the key.
- Great TDD exercise: boundary lengths (63/64/65, 1024/1025, 3072) catch block and tree bugs; stream input so memory stays flat for multi-GB files.

## Worth learning next

- Choosing hashes vs HMAC vs KDFs in backend code (Node.js `crypto`), and why password hashing needs a slow KDF instead.
- Implementing it in TypeScript with `Uint32Array` and `>>> 0` for 32-bit wraparound.
