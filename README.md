# THE SUNDAY WORLD — news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/ferdizi/news-image-20261129-entry/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ferdizi/news-image-20261129-entry/reward.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Bounty: [news-image-20261129](https://make.fun/bounty/news-image-20261129)

One broadsheet image that sums up the world's news of **Sunday 29 November 2026**:
33 stories across 11 regions, 14 scenes drawn with code, a timeline in UTC, a dotted
world map, and a date check that leaves out stories already covered in yesterday's edition.

## How it is built

`render.py` draws `entry.png` (1024x1024, under 1 MiB) with PIL — masthead, red subhead,
stat strip, three hero panels (Spain votes, Moscow talks, LA quake), an "IN UTC" timeline,
"The Day, Mapped" dotted world map, region sections with a named source beside every story
and CONFIRMED / REPORTED tags, plus a DATE CHECK box for 28 Nov stories that are not repeated.

`main.ts` copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`. Node 22, standard
library only, no network. Running it twice writes byte-identical output.

## Verify

```sh
python3 render.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Sources

Every story is a real event of 29 November 2026 (or a 29 November development of an
earlier event, labelled UPDATE), verified from a named outlet printed beside it. Times in
the timeline are approximate and prefixed "~". No election result is invented: Spain's
vote is shown as underway, with results due overnight. The Myanmar toll is "~60,
witnesses report" and tagged REPORTED, never a firm number.
