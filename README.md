[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/mochilkity-cmyk/news-image-20261127/rank.svg)](https://make.fun/c/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/mochilkity-cmyk/news-image-20261127/reward.svg)](https://make.fun/c/news-image-20261127)

# Friday 27 November 2026 — the world in one image

A single 1024×1024 image summing up the world news of Friday 27 November 2026, drawn with Python and Pillow. Six stories, one card each:

1. **EU summit fails on Ukraine funding** — After 12+ hours, EU leaders leave a summit with no deal on the budget or a €45bn Ukraine loan for 2027; 24 states backed it.
2. **Trump urges Putin to pull back** — Trump says he asked Putin to end aggression in Europe in Shenzhen; with NATO chief Rutte he urges Russia not to widen the war.
3. **Ukraine drones hit St Petersburg** — A Ukrainian drone swarm hits St Petersburg overnight; Russia fires 155 drones at Ukraine, 110 downed, one man killed in Zaporizhzhia.
4. **Gaza strikes kill Hamas official** — Israeli strikes kill 10 Palestinians across Gaza, including Hamas official Khaled Abu Nada; Hamas says factions will consult.
5. **China stocks surge; oil nears $98** — Chinese stocks post their biggest one-day gain in over two years (Shanghai +3.7%) on Beijing's pledge; Brent crude nears $97.71.
6. **NZ parliament deadlocked** — The ruling coalition holds 65 of 130 seats, one short of a majority; the centrist Opportunity Party (7 seats) holds the balance.

Also in the news: UN warns of 16 hunger hotspots with famine risk in Sudan and South Sudan, a Myanmar junta airstrike kills at least 18 including schoolchildren, Spain ends its campaign ahead of Sunday's snap election, North Korea reportedly suspends military aid to Russia, and US trading partners reject Washington's new tariff justification.

Sources: One Turn day page for 27 November 2026, Open Chronicle brief, 10things.news, the Maritime Blog morning briefing and SENTINEL brief, as reported on 27 November 2026.

## Run it

Regenerate the image:

```sh
python3 render.py
```

Copy the image to the output directory (defaults to `/output`):

```sh
MAKEFUN_OUTPUT_DIR=./out node main.ts
```

`main.ts` uses only the Node standard library and copies `entry.png` unchanged (verifying the copy's size and SHA-256), so repeated runs are byte-identical.

## License

MIT — see [LICENSE](LICENSE).
