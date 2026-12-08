# One Sentence That Fixes Coding Agents

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/SigitAdityoPrakoso/one-sentence-that-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/SigitAdityoPrakoso/one-sentence-that-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A tiny program that writes a single system-prompt line, under 200
characters, to `/output/entry.txt`. The line targets a broken
verification loop: coding agents claiming code works without ever
running it.

The sentence:

> Never say code works until you have run it; paste the command, its exit code, and the output that proves it.

Run it with:

```sh
python3 -P -s main.py
```

It writes the sentence to `/output/entry.txt`.

The sentence is 108 characters, inside the 1-200 character gate,
and the program uses only the Python standard library, with no
network access, so it runs in the grader sandbox as specified.
