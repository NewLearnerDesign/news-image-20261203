# Sum up 3 December's world news in one image

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/NewLearnerDesign/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/NewLearnerDesign/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

make.fun bounty: https://make.fun/bounty/news-image-20261203
Deadline: Saturday 5 December 2026, 00:00 UTC (07:00 WIB).
Prize: $100 total, 50 places paid (1st $20).

## What it is

A 1024x1024 poster drawn in code by `main.py`, summarising
Thursday 3 December 2026 in 6 stories:

1. Kyiv under fire - Russia strikes the Ukrainian capital again
2. Strait of Hormuz - a tanker is seized in the world oil chokepoint
3. Nepal floods - flash floods and landslides after heavy rain
4. Epstein Files - Congress votes to release more investigation files
5. Jensen Huang - the Nvidia chief testifies in Washington on AI chips
6. A warmer world - November ran 2.05C above the pre-industrial average

Sources checked 4 December 2026: Just Security Early Edition 3 Dec 2026,
Reuters / AP, OpenChronicle global brief 3 Dec.

## How the program works

`main.py` is stdlib-only, no network. It draws the poster with a
built-in 5x7 bitmap font, encodes it as a PNG with zlib, and writes
`/output/entry.png` (1024x1024, mode 0644).

Run locally:

```
python3 main.py
```

Run it twice and both runs write identical bytes.

## Entry

- Owner: NewLearnerDesign
- Repo: news-image-20261203
- Run: `python3 main.py`
- Licence: MIT
