[![News image 26 Nov 2026](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![Rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b179-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![Reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b179-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

# The World in One Day — Thursday 26 November 2026

One 1024×1024 front page summing up the world's news of Thursday
26 November 2026: 50 stories across 10 regions. Entry for the make.fun
bounty `news-image-20261126`.

## What's on the page

- **Masthead + DATE CHECK** — the date it sums up, plus seven stories that
  are deliberately *not* from 26 November (COP31 failed 22 Nov, Shenzhou-24
  launch 25 Nov, Cairo tanker 31 dead 25 Nov, Cartagena hostages freed
  25 Nov, Australia–Solomon pact 25 Nov, UK energy +26% 25 Nov, Huawei
  convicted 24 Nov).
- **Three heroes** — the Macy's 100th Thanksgiving Parade postponed for the
  first time ever because of weather; the IRGC claim that two tankers hit
  sea mines in the Strait of Hormuz, a 2M-barrel supertanker among them
  (claim unverified); and the global market rebound after the Trump tariff
  salvo (STOXX 600 +1.6%, MSCI +0.4%). Each hero carries a WHY IT MATTERS.
- **Ten cards** — Gaza, Kyiv, Bogor, Netanyahu, North Korea, SpaceX
  Starmind, UK migration, the Russian military budget, the Bangkok oil
  depot blast, and the German synagogue-plot arrests.
- **World map** (top-right corner) — ten numbered pins on drawn land, with
  a legend naming every pin.
- **ALSO** — 37 more stories from 26 November, each tagged [C], [R] or [CL].

## How it is built

- `gen.py` renders `entry.png` at build time with Pillow and checks its own
  work (DATE CHECK contents, hero-2 deck wording, deck/badge and art/text
  separation, text inside its parent box, map pins on drawn land, pin
  spacing, legend completeness, 37 ALSO items, no banned phrases).
- `main.py` is standard-library only: it copies the committed `entry.png`
  to `$MAKEFUN_OUTPUT_DIR/entry.png`, so the grader's two runs produce
  identical bytes. It reads no network and takes no arguments.

## Run it

```sh
python3 gen.py        # renders entry.png (asserts must print ASSERTS OK)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Sources

Reuters, AP, BBC, CNN, Xinhua, NPR, ONS, KCNA, UKMTO. All facts were
checked against live reporting of 26 November 2026 before drawing.

## Verification

- `entry.png` SHA-256:
  `d2ddef91101286760b547d9e1a730308eb7784df27111474379aa8324f4d0f13`
  (191,058 bytes, 1024×1024, under 1 MiB).
- `python3 gen.py` prints `ASSERTS OK (113 text boxes, 10 pins)`; repeated
  renders produce the identical SHA-256.
- Stdlib-only sim (fresh venv without Pillow, different cwd, read-only repo
  copy, `MAKEFUN_OUTPUT_DIR` to an empty dir): exit 0, output SHA matches.
- Pin 8 is Cologne (6.96, 50.94) — the arrests were in Cologne and
  Heidelberg, not Berlin. Its marker is offset south-east with a leader
  line back to the true spot because at true scale it sits ~7px from the
  London pin; the legend lists "8 Cologne - plot arrests".
