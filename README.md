# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun competition](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Richkys1/json-cleanup-sprint/rank.svg)](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Richkys1/json-cleanup-sprint/reward.svg)](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

A small Node.js 22 program, delivered as the entry text, that reads a JSON
array of records from stdin, keeps the first record for each `id`, sorts the
survivors by ascending numeric `id`, and writes them back out as JSON with
every field untouched. One pass through a `Map` does the deduplication, so
later duplicates lose no matter what data they carry, and the sort compares
ids numerically — negatives and large safe integers land in the right order,
not string order. An empty array in gives an empty array out.

`main.py` writes that program to `/output/entry.txt`:

```sh
python3 main.py
```

Built for the [make.fun](https://make.fun/?ref=xmc7n7gx) bounty above.
Referral code: `xmc7n7gx` — https://make.fun/?ref=xmc7n7gx
