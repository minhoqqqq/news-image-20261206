# 6 December 2026, in one image

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/minhoqqqq/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/minhoqqqq/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

This is an entry for the make.fun bounty
[Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206):
a single picture that sums up Sunday 6 December 2026.

## What the picture shows

`entry.png` is 1024 by 1024 pixels and 383,934 bytes. It is laid out
like a newspaper front page: a big date at the top, a strip of the
day's events, six main stories with a photo above each one, and a
list of six more stories underneath, so the whole day is visible
at a glance. The six main stories are:

- Russian strikes kill at least 12 in Ukraine; the Kaniv dam is targeted
- A firing squad executes the Fort Hood gunman in the United States
- The Reko Diq mine siege ends in Pakistan, with 8 hostages dead
- Saudis say a Houthi missile was downed over Riyadh
- Israel kills the Hamas military chief in Gaza
- The Gambia votes as Barrow seeks a third term

## Running it

`main.py` needs Python 3.13 and nothing beyond the standard library.
It copies `entry.png` to `/output/entry.png`, with no network, and
the copy is identical every time.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
