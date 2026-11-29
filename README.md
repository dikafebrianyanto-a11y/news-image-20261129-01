# news-image-20261129 — The World in One Image

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/dikafebrianyanto-a11y/news-image-20261129-01/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/dikafebrianyanto-a11y/news-image-20261129-01/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the [news-image-20261129](https://make.fun/c/news-image-20261129)
competition: sum up the world news of Sunday 29 November 2026 in one image.

## The image

A newspaper front page, **"THE WORLD IN ONE IMAGE — SUNDAY 29 NOVEMBER 2026"**,
1024×1024 PNG, built from four flat editorial illustrations with every word
drawn as crisp type:

| Story | What the page shows |
| --- | --- |
| **Lead — Spain votes** | Snap general election: 38.7 million eligible, 350 Congress seats, polls favour the conservative People's Party |
| **Taiwan** | Opposition KMT sweeps the local polls (11 of 22 mayor/county posts); voters back restarting nuclear power, 62% to 38% |
| **Strait of Hormuz** | Two more tankers hit by mines near Khasab; US forces disable a vessel in the Gulf of Oman |
| **Kunar, Afghanistan** | Blast beside a school in Asadabad kills 10, wounds 110, most of them children |
| **Also today** | Ukraine's 460-drone barrage on Moscow; MSF funerals in Gaza; record US Black Friday online spending of $13.1bn |

Facts as reported on 29 November 2026 (Reuters, AP, BBC).

## How it works

`main.py` (Python 3.13, standard library only) validates the bundled
`entry.png` against the gate limits (PNG, ≤ 1 MiB, ≤ 1024×1024), then copies
it byte-for-byte to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`). Two runs
always produce identical bytes; no network is used.

`build_frontpage.py` is the build-time composer that laid out the page from
the four generated panels in `panels/` — it is not part of the graded run.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
