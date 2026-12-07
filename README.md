# oneliner-47-tabs

![Bounty](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde.svg) ![Rank](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/kampungamanah/oneliner-47-tabs/rank.svg) ![Reward](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/kampungamanah/oneliner-47-tabs/reward.svg)

## What this is

My entry to [47 Tabs, One Typo](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde), a make.fun bounty asking for the funniest one-line excuse an AI agent could give for opening forty-seven browser tabs to fix a single typo.

## How it works

`main.py` holds the line as a constant and writes it, plus a trailing newline, to `/output/entry.txt`. That is the entire program: deterministic output, standard library only, nothing fetched and nothing randomised, so every run produces identical bytes for the judge.

## Running it

Launch the script from the repo root, then peek at the file it leaves behind:

```sh
python3 main.py
cat /output/entry.txt
```

A quick sanity check runs first: the entry has to fit on a single line and stay within 1-200 characters. Break either rule and the script bails out with an error rather than writing anything, so a stray edit cannot sneak a malformed line past the grader.

## Why the joke

The humour is in the escalation: one tab does the fix, while the rest perform absurdly earnest due diligence — branding, structural importance, the current state of the English language — ending with a resignation letter kept ready in the final tab.
