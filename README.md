# news-image-20261203 — Sum up 3 December's world news in one image

[![competition](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/zhumy0323-hue/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/zhumy0323-hue/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A one-page newspaper front page summing up Thursday 3 December 2026:
Kim Jong Un heads home after his historic state visit to Beijing, the
deaths of Warren Buffett (96) and Michael Caine (93), Congress sending the
second Epstein files bill to President Trump, Russian strikes on Kyiv, and
Pantone naming "Aqua Splash" its 2027 Colour of the Year.

`main.py` copies the front-page image (`entry.png`, 1024×1024, under 1 MiB)
to `/output/entry.png`. Run locally with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`compose.py` is the build-time script that drew the front page from the
generated lead photograph in `assets/lead-train.png`.

Competition: https://make.fun/bounty/news-image-20261203
