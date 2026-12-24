---
title: "The Entire Computer Science Stack, Explained In 51 Images"
source: "System Design One"
date: 2026-01-24
topic: system-design
tags: [fundamentals, cpu, compilers, data-structures]
link: "https://newsletter.systemdesign.one/p/computer-science-101"
gmail_thread: "19bef9085ab42ff5"
---

## Summary

Guest post by Ashish Bamania (issue #115) that presents computer science as a stack of layers, each built on the one below, with one diagram per idea. The emailed part covers the bottom of the stack: transistors and logic gates, how gates combine into a CPU, the Turing machine and Church-Turing thesis as the theory of what computation is, and how compilers and interpreters translate languages into machine instructions. The email cuts off at the start of the data-structures section, so the higher layers (and most of the 51 images) are not covered in this note. A sponsor slot (an AI code-review tool) is left out.

## Key takeaways

- NAND and NOR are universal gates: any other gate, and so any computer, can be built from just one of them; the Apollo Guidance Computer was built almost entirely from 3-input NOR-gate chips.
- A CPU is three cooperating parts: the ALU does arithmetic and comparisons, registers hold in-flight data and the next-instruction pointer, and the control unit fetches, decodes and routes data between them and memory.
- The Church-Turing thesis says anything computable can be computed by a Turing machine, so every general-purpose computer can solve the same problems given enough time and memory; real machines are finite Turing machines.
- Compiled versus interpreted is a trade-off between speed and portability: compiled code (C, C++, Rust, Go) is translated once and runs fast but must be rebuilt per platform and per change; interpreted code (Python, JavaScript, Ruby) runs immediately everywhere but pays translation cost at run time.
- There are seven basic gates (AND, OR, NOT, NAND, NOR, XOR, XNOR) plus a buffer gate that passes its input through for amplification or isolation.

## Links

- Ashish Bamania's books: Systems Design In 100 Images and Computer Science In 100 Images — The guest author's illustrated books, recommended for fundamentals. (not read: link not resolved)
- Into AI and Into Quantum — The guest author's newsletters. (not read: link not resolved)
- Transistor — Reference page linked for how a transistor acts as an on/off switch. (not read: link not resolved)
- Apollo Guidance Computer — Reference page for the NOR-gate-built navigation computer. (not read: link not resolved)
- Alan Turing — Reference page for the 1936 Turing machine paper's author. (not read: link not resolved)
- Church-Turing thesis — Reference page for the thesis on what is computable. (not read: link not resolved)

## Worth learning next

- How JavaScript actually runs: V8's interpreter (Ignition) plus JIT compilers (TurboFan, Maglev), which blur the compiled-versus-interpreted line the post draws.
- CPU caches and registers in practice: why memory access patterns matter for backend performance.
- The rest of the stack the post continues into (data structures, operating systems, networking) as a refresher for system design interviews.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/computer-science-101
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bef9085ab42ff5)
