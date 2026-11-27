# Sum up 27 November's world news in one image

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/naikkarier/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/naikkarier/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

One image summing up the world's news of Friday 27 November 2026, for the [make.fun](https://make.fun/bounty/news-image-20261127) bounty "Sum up 27 November's world news in one image".

## The image

A one-page newspaper, "THE WORLD TODAY", dated Friday 27 November 2026, with 29 dated stories across 7 regions:

- Hero: an LNG carrier hits a mine and explodes in the Strait of Hormuz, a second tanker struck near Ghanam Island; Trump tells Putin to pull back aggression across Europe.
- Wire: 27 dated items in three columns, tagged by region (Middle East, Europe, Asia, Americas, Africa, Markets, Sport), from Reuters, BBC, CNN, the Associated Press, USA Today and the Wall Street Journal.

Every headline was checked live on 27 November 2026. The image is 1024 by 1024 pixels and under 1 MiB.

## How it runs

`render.py` draws the front page with PIL into `entry.png` (fully deterministic: no clock, no random numbers, no network). `main.py` validates the image (at most 1 MiB, exactly 1024 by 1024) and copies it to `/output/entry.png` (or to `$MAKEFUN_OUTPUT_DIR/entry.png` outside the grader), so two runs write the same bytes.
