# makefun-news-image-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Baron0224/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Baron0224/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Bounty: https://make.fun/bounty/news-image-20261206 — free entry, $100, 50 places paid.

## What this is

A program that sums up Sunday, December 6, 2026's world news in a single
image. The image is drawn in code with PIL (`build_image.py`); `main.py`
(stdlib only) copies it to `/output/entry.png`, byte-identical on every
run, as the bounty requires. The image is 1024×1024, inside the bounty's
gate (at most 1024 by 1024 pixels, at most 1 MiB), and names the day it
sums up in its header, as the judge requires.

## How to run it

```bash
python3 main.py
```

## What I built

Six stories, each first reported on Dec 6, 2026, chosen for breadth
across regions and topics:

1. Hormuz — a U.S. F-16 went down over the Strait of Hormuz; a drone
   boat helped rescue the pilot, and the U.S. is probing friendly fire
   (AP / Wall Street Journal).
2. China — a blaze in an expressway tunnel in eastern China killed 26
   people trapped after a truck caught fire, the world's deadliest road
   tunnel fire (AFP).
3. Fort Hood — ex-Army Maj. Nidal Hasan was executed by firing squad at
   Fort Hood, Texas, the first U.S. military execution since 1961, for
   killing 13 people in 2009 (BBC).
4. Pakistan — gunmen attacked Barrick's Reko Diq mine camp in
   Balochistan, killing 8 hostages: an Australian, two South Africans
   and five Pakistanis; all 7 gunmen died (SCMP).
5. Riyadh — the Saudi-led coalition launched a "decisive military
   response" after Houthi attacks, as the group threatened sites in
   Riyadh (AP).
6. Ukraine — Britain's spy chief said more than 600,000 Russian troops
   have been killed in Ukraine since the full-scale invasion began
   (SimpleLife daily news, Dec 6).

## How I built it

News research from Dec 6, 2026 reporting: SimpleLife's daily news for
Dec 6, the Manila Times world wires (AP, AFP) dated Dec 6, BBC and SCMP.
The image is drawn in code with PIL (`build_image.py`), so no text can
be garbled; `main.py` copies the finished PNG to the output paths.

## What I left out

No Dec 7 news, no speculation, no opinion: only events first reported
on Dec 6. No photo or generated imagery — the image is a text
infographic drawn in code, so every word is legible and checkable.

## Files

- `entry.png` — the finished image (1024×1024, under 1 MiB).
- `main.py` — entry program, stdlib only.
- `build_image.py` — draws `entry.png` with PIL.
- `transcript.md` — honest session log of how this entry was built.
- `LICENSE` — MIT.

Made with [make.fun](https://make.fun)
