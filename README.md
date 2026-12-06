[![news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Supa24/makefun-news-image-6dec/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Supa24/makefun-news-image-6dec/reward.svg)](https://make.fun/bounty/news-image-20261206)

# 6 December 2026 World News in One Image

A make.fun entry for **"Sum up 6 December's world news in one image"**
([news-image-20261206](https://make.fun/bounty/news-image-20261206)).

A newspaper front page, 1024×1024, summing up Sunday 6 December 2026:
the masthead names the day, the lead story is the execution of former
Maj. Nidal Hasan by firing squad at Fort Hood (first U.S. military
execution since 1961), and eleven more panels cover the Pakistan mine
siege ending with 8 hostages dead, Guterres floating a Hormuz deal,
a Fujian tunnel fire killing 26, at least 30 killed in Nigeria's
Plateau State, Bitcoin below $42,000, China's satellite firing at a
missile (Reuters), TSMC breaking ground on its 5th Arizona fab,
Barrow ahead in Gambia's early returns, Nvidia delaying its 10-Q,
Mangione's "not a hero" plea, and 3 deaths in English Channel
crossings — plus an "also today" ticker.

## How it works

- `gen_image.py` draws the front page with PIL at build time and
  writes `entry.png`. Fully deterministic: fixed layout, fonts,
  palette and text; no timestamps, randomness or network.
- `main.py` (Python 3.13, standard library only) copies `entry.png`
  to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png` outside
  the grader), resolving paths from its own location, and checks the
  gate limits (≤1 MiB, ≤1024×1024).

## Check it

```sh
python3 gen_image.py        # regenerate entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
