# THE SUNDAY WORLD v2

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/ferdizi/news-image-20261129-entry/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ferdizi/news-image-20261129-entry/reward.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the [news-image-20261129 bounty](https://make.fun/bounty/news-image-20261129): one broadsheet front page, **THE SUNDAY WORLD v2**, covering Sunday 29 November 2026 with 48 dated stories across 12 regions and 27 fields — 12 numbered scenes drawn in code, a 6-number stat strip, a UTC timeline of the day, region-count chips, a dotted world map with pins 1–12, a dense 36-story list (13–48), and a date-check footer. Every story carries a verification label (OFFICIAL, CONFIRMED, REPORTED, or CLAIM) and its source; every story happened, or was first reported, on Sunday 29 November 2026.

## How it was built

`render.py` (Python 3, Pillow 10.2.0, Noto/DejaVu fonts) draws the whole 1024×1024 page with shapes — no photographs, no external images, no network. `main.ts` (Node 22 stdlib only) copies `entry.png` into `$MAKEFUN_OUTPUT_DIR/entry.png`; running it twice writes byte-identical output.

## Verify

```sh
python3 render.py
python3 -c "from PIL import Image; im = Image.open('entry.png'); print(im.size, im.mode)"
ls -l entry.png
MAKEFUN_OUTPUT_DIR=out node --experimental-strip-types main.ts
MAKEFUN_OUTPUT_DIR=out node --experimental-strip-types main.ts
sha256sum out/entry.png
```

## Sources

Reuters, AP, AFP, Al Jazeera, Interior Ministry of Spain, Federal Chancellery of Switzerland, ITF, JMIC, Xinhua, CGTN, CNE Ecuador, FIDE, USGS, NASA, OPEC+, ANIE, Yonhap, and the other outlets named beside each story on the page. Claims are labelled CLAIM and reported items REPORTED; nothing unverified is stated as fact.
