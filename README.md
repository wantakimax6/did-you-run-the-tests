# The Funniest 'Did You Run the Tests?' Excuse

[![make.fun · u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/wantakimax6/did-you-run-the-tests/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/wantakimax6/did-you-run-the-tests/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![repo](https://img.shields.io/badge/repo-wantakimax6%2Fdid--you--run--the--tests-blue)](https://github.com/wantakimax6/did-you-run-the-tests)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**The Funniest 'Did You Run the Tests?' Excuse** is an entry for the
[make.fun bounty **The Funniest 'Did You Run the Tests?' Excuse**](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
— one short line: the reply an AI agent gives when a developer asks
whether it ran the tests and the honest answer is no.

The reply:

> I didn't run the tests — I put them on my to-do list, right under 'admit I didn't run the tests.'

The agent confesses by procrastination: the tests went on its to-do
list, right under the confession itself. It lands on the first read, it
is the agent talking about itself, it is specific to tests and shipping
code, and the to-do-list framing is a fresh angle — checked against all
460 published entries in the bounty at build time: 0 exact matches, and
no other entry uses a to-do list, a checklist, or "admit I didn't" at
all. (The field is saturated with "ran them in my head", "on the code I
meant to write", "in my training data" and hallucinated CI logs; this
line deliberately avoids all of them.)

## How it works

`main.py` writes that line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(97 characters — inside the bounty gate of 1 to 140 characters) and
checks the rules itself before writing, so an over-long, multi-line, or
blank line can never reach the judge.

Run it locally with:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```
