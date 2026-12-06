# Sum up 6 December's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/minhoqqqq/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/minhoqqqq/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

One image summing up the world news of Sunday 6 December 2026, for the
[make.fun bounty "Sum up 6 December's world news in one image"](https://make.fun/bounty/news-image-20261206).

## The image

`entry.png` (1024x1024, PNG, 383,934 bytes) is the newspaper-style version
with a photo on top of each story card, approved by the user after the
"after's polls close" typo in the Gambia card was fixed to "after polls
close". Large date header, event strip, six main stories and
an "Also on Sunday 6 December" list, with six more short items below
the main stories:

1. Ukraine — Russian strikes kill at least 12; Kaniv dam targeted
2. United States — Firing squad executes Fort Hood gunman
3. Pakistan — Reko Diq mine siege ends: 8 hostages dead
4. Saudi Arabia / Yemen — Saudis say Houthi missile downed over Riyadh
5. Gaza — Israel kills Hamas military chief in Gaza
6. The Gambia — Gambia votes as Barrow seeks third term

## How it runs

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png`. It runs with no network and writes the same bytes
every time.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
