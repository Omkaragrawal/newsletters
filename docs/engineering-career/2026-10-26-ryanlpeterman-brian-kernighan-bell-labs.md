---
title: "Brian Kernighan: Inside Bell Labs, The Best Programmer, Why C Won"
source: "Developing Dev"
date: 2026-10-26
topic: engineering-career
tags: [engineering-culture, technical-writing, learning, career-growth]
link: "https://www.developing.dev/p/e072-brian-kernighan"
gmail_thread: "1a1785620379bcff"
---

## Summary

A podcast transcript in which Brian Kernighan, co-author of the original C book, describes working at Bell Labs and the people and tools that came out of it. He explains why a regulated AT&T monopoly could fund long-horizon research, what a typical day looked like, and why he calls Ken Thompson the best programmer he has met. He also covers why C hit a sweet spot, how awk was designed and built, his view on LLMs in computer science education, and how to explain technical work clearly. It is mostly history and career reflection rather than a technical tutorial.

## Key takeaways

- Bell Labs worked because AT&T's guaranteed, regulated revenue funded a stable research budget, so people could spend years on ideas; across many people, some ideas paid off.
- Ken Thompson wrote an editor, an assembler and an operating system (the first Unix) on a PDP-7 in about three weeks in 1969.
- C won by balancing efficiency and expressiveness: simple enough that you could see how it mapped to machine instructions on a 24K-byte machine, yet expressive enough to write an operating system.
- awk combined Aho's regular expressions, Weinberger's report-generation and database ideas, and first-class strings and numbers; Weinberger built it over a weekend using yacc and lex.
- To explain technical work, put yourself in the listener's shoes and use metaphors and examples; his classic Unix demo built a spell checker from piped commands.
- On LLMs in education: students skip office hours, which loses the high-bandwidth human contact that also leads to opportunities.
- In his language comparison exercise, awk was always the shortest program and C the fastest but hardest; for bigger programs today he would use Python.

## Links

- [Brian Kernighan (Wikipedia)](https://en.wikipedia.org/wiki/Brian_Kernighan) — Biography of the Toronto-born computer scientist who worked on Unix at Bell Labs, co-created AWK and AMPL, co-wrote The C Programming Language with Dennis Ritchie and The Go Programming Language with Alan Donovan, and has taught at Princeton since 2000.
- [Brian Kernighan: Inside Bell Labs, The Best Programmer, Why C Won (YouTube)](https://www.youtube.com/watch?v=sMllOlxVgD0) — Video version of the interview, covering Bell Labs culture, Ken Thompson, why C succeeded, the creation of awk and his views on LLMs in teaching. (not read: failed)
- [Bell Labs (Wikipedia)](https://en.wikipedia.org/wiki/Bell_Labs) — Article on the research lab founded in 1925 as Bell Telephone Laboratories and now owned by Nokia, credited with the transistor, the laser, information theory, Unix, C and C++, plus eleven Nobel Prizes and five Turing Awards.
- [AT&T (Wikipedia)](https://en.wikipedia.org/wiki/AT%26T) — Article on the telephone company that owned Bell Labs; its Bell System held a near-monopoly on US telephony until an antitrust settlement in 1982 split it up in 1984. That regulated monopoly is Kernighan's explanation for why the lab could fund long-horizon research.
- [Multics (Wikipedia)](https://en.wikipedia.org/wiki/Multics) — Article on the early time-sharing operating system begun in 1964 by MIT's Project MAC with General Electric and Bell Labs, whose ideas inspired Unix; Kernighan worked on it during a 1966 summer internship.
- [Compatible Time-Sharing System (Wikipedia)](https://en.wikipedia.org/wiki/Compatible_Time-Sharing_System) — Article on CTSS, the first general-purpose time-sharing system, demonstrated by Fernando Corbató at MIT in 1961 on modified IBM 7090-series machines; it influenced Multics and, indirectly, Unix, and Kernighan used it to write Multics software.

## Packages and tools

- [The One True Awk](https://github.com/onetrue-awk/awk) — The original awk implementation; he explains it merged Aho's regular expressions and Weinberger's report-generation ideas, and it is still what he writes small programs in. · area: cli-terminal
- [yacc](https://en.wikipedia.org/wiki/Yacc) — Steve Johnson's compiler-compiler, which let Weinberger define awk's grammar and build the first version over a weekend. · area: build-tooling
- [lex](https://en.wikipedia.org/wiki/Lex_%28software%29) — Lexical-analyser generator used with yacc to build the first awk. · area: build-tooling
- [Go](https://go.dev/) — Programming language whose Git repository jokingly starts with a "1972" commit attributed to him; the language itself began in 2008. · area: runtime
- [Python](https://www.python.org/) — The language he says he would pick today for anything bigger than a small awk script. · area: runtime
- [Lua](https://www.lua.org/) — Scripting language he picked up from the manual in about half an hour during his language comparison exercise. · area: runtime
- [Haskell](https://www.haskell.org/) — Functional language that took him weeks in the same exercise, the far end of his comparison. · area: runtime
- [Perl](https://www.perl.org/) — Scripting language that was usually the fastest of the scripting languages in his comparison. · area: runtime

## Worth learning next

- Unix pipes and small tools (awk, sort, uniq) for log analysis on servers and containers.
- Explaining a backend design to non-specialists: practise a short written design note with one example and one diagram.

## Source

- Issue on the web: https://www.developing.dev/p/e072-brian-kernighan
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1785620379bcff)
