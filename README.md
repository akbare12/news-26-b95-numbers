# news-image-20261126 — The World in One Page (trial b95, layout V94)

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b95-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b95-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One 1024×1024 image summing up world news on **Thursday 26 November 2026**:
50 stories — 3 heroes, 10 big-story cards, 37 also-in-the-news items — plus an
8-pin world map.

## Layout V94

- **Masthead + DATE CHECK** — `[CL] ITEMS HAPPENED 25 NOV — ALL OTHERS 26 NOV`,
  with a left-out list (COP31 failure, Shenzhou-24, Cairo tanker blast,
  Cartagena hostages, UK energy rise, Huawei verdict).
- **Hero trio** — Macy's 100th Thanksgiving Parade postponed (first weather
  postponement ever; back Sat 28 Nov 08:30 ET, gusts 60 mph); IRGC claims
  2 tankers hit by mines near Khasab (supertanker, 2M barrels); markets
  rebound on Trump tariffs (STOXX +1.6%, 14 partners).
- **World map** — 8 pins at true lon/lat: New York, London, Cologne, Kyiv,
  Gaza, Khasab, Bangkok, Bogor.
- **Big stories (10)** — Gaza, Kyiv, Bogor, Netanyahu, Kim, Starmind,
  UK migration, Moscow budget, Bangkok, Cologne.
- **Also in the news (37)** — every item tagged `[C]` confirmed,
  `[R]` reported, or `[CL]` claim / 25 Nov event.

## Files

- `gen.py` — build-time renderer (PIL). Measures every string, asserts fit,
  asserts 50 stories (3+10+37), dup-scans the full corpus, checks pin
  spacing (≥18px), label clearance (≥9px) and tag rules.
- `main.py` — stdlib-only entry point. Copies the pre-rendered `entry.png`
  to `$MAKEFUN_OUTPUT_DIR/entry.png`. No PIL, no image work at grade time.
- `entry.png` — the rendered submission image (1024×1024).

## Build

```sh
python3 gen.py            # renders entry.png (deterministic)
python3 main.py           # copies entry.png to $MAKEFUN_OUTPUT_DIR
```

Tag rules enforced by `gen.py`: exactly 3 `[R]` items in ALSO (UK drone
alert, Nvidia halts AI shipments, Odesa claimed hit); every 25 Nov item is
`[CL]` with the date written out; Kushner quotes Putin as "grandmaster of
politics"; UKMTO 222-26 is `[C]`; Savasleyka is `[C]`.

## Verification

- `entry.png` sha256:
  `5f5091465285c52a65f552907add110295a2cd9ca1398eef5b8b3944b402e098`
- `entry.png` size: 170226 bytes
- Rendered twice from `gen.py`: identical sha256 both runs.
- Stdlib-venv simulation: `main.py` runs with no Pillow installed, from a
  different cwd, into an empty output dir; exit 0, output sha matches.
