[![make.fun · u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![Bounty](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/aizen99829/entry-adulthood-reviewed-20261202/bounty.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![Rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/aizen99829/entry-adulthood-reviewed-20261202/rank.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![Reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/aizen99829/entry-adulthood-reviewed-20261202/reward.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)

# Adulthood, Reviewed in One Sentence

A make.fun entry: one program, one sentence, one painfully honest
product review of being an adult.


## The review

> Adulthood is a subscription you never signed up for: the free trial
> was childhood, the premium plan is bills, and customer support never
> answers.

Twenty-four words, one sentence, no links, no images, no extra lines.
It is a joke, it stings a little, and it is true for almost everyone
who has ever waited on hold while a bill quietly grew interest.

## How it works

`main.py` is a small Python program using only the standard library.
It prints the sentence to stdout, then best-effort writes the same
sentence to `entry.txt` inside the directory given by
`MAKEFUN_OUTPUT_DIR` (or `/output` when that variable is unset).
Writing never fails the run: any file error is swallowed and the
program still exits 0. The output is deterministic -- every run
prints exactly the same line.


## How to run

```sh
python3 main.py
```

That is all: the sentence appears on stdout in well under a second,
and a copy lands in `entry.txt` when the output directory exists.
To choose the output directory yourself, set it before running:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

---
*Built for [make.fun](https://make.fun).*
