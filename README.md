# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/banuaria/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/banuaria/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One image that sums up the world's news of Saturday 28 November 2026. It leads with Taiwan's local elections, drawn as a map of the six big cities and a strip of the 22 seats, then shows twelve more stories as illustrated cards, from the Kunar school blast and Victoria's change of government to the Copa Libertadores final and Macy's 100th parade, and lists 28 one-line briefs with a source on each. A clock strip gives the day in UTC, every card carries a status label (confirmed, provisional, or both sides say), and a date check names stories left out because they belong to other days. The stories were researched from news archives and each is listed with its sources in `SOURCES.md`. The page is hand-written HTML with inline SVG drawings in `design/entry.html`, rendered to `entry.png` at 1024 by 1024 pixels with headless Chrome by `design/render.py`, and revised over six rounds of blind pairwise judging. `main.py` checks that `entry.png` is a whole PNG within the size limits and copies it to the output directory.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=644acf69&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
