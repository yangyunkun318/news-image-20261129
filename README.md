# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/yangyunkun318/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/yangyunkun318/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

THE WORLD — a newspaper front page summing up 29 November 2026 world news in one 1024×1024 image. Entry for the $100 make.fun bounty ["Sum up 29 November's world news in one image"](https://make.fun/bounty/news-image-20261129).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies the pre-rendered `entry.png` in this repository to the output directory, checking the PNG signature, the 1024×1024 dimensions, and the 1 MiB size limit.

## The six stories

Each story happened, or was first reported, on Sunday 29 November 2026 in some time zone:

1. **5.0 quake rattles Los Angeles** (lead) — A magnitude 5.0 earthquake struck off Manhattan Beach — 01:30 on 29 November in Asia-Pacific time — the strongest in the region since 2014. Dozens of aftershocks followed, the largest 4.5; no major damage was reported. (USGS, CNN, AP)
2. **Spain votes as far right eyes power** — Spaniards vote in a snap election today; polls point to a centre-right win, with the People's Party and far-right Vox set for a majority together — Vox in national government for the first time since the Franco era. (Reuters, Al Jazeera)
3. **Saudi stops two Houthi missiles** — Saudi air defences intercepted two Houthi ballistic missiles aimed at the Eastern Province on Sunday; the coalition said it destroyed the launch platform in Yemen used in the attack on Jazan. (Reuters, CGTN)
4. **Netanyahu offers rival first turn as PM** — Benjamin Netanyahu proposed a unity government in which rival Gadi Eisenkot serves first as prime minister; the two meet for talks in Herzliya on Sunday after weeks of deadlock. (Jerusalem Post, Haaretz, Reuters)
5. **Benefits system still offline after hack** — Britain's pensions and benefits system stayed offline on Sunday after a deliberate cyberattack on the Department for Work and Pensions; payments continue as normal, officials said, with no personal data compromised. (Reuters, The Times)
6. **Ecuador votes as floods disrupt polls** — Ecuador holds local elections today as El Niño floods swamp cities in Peru and Ecuador; at least 34 people have died and 47,000 have been affected across the region. (Al Jazeera, AP)

## How the image was made

`render.py` is the Pillow program that drew the front page (flat vector illustration plus real text, deterministic — same input, same bytes). Run it to regenerate `entry.png` from scratch:

```
python3 render.py
```

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
