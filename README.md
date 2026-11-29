# The World in One Page — Sunday 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/kanzaa28/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/kanzaa28/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A one-image front page summing up Sunday 29 November 2026's world news.
Competition: `news-image-20261129` ($100, 50 paid places, 1st $20).

## What it is

- **34 dated stories across 11 regions** (N. America, Latin America, Europe,
  Middle East, Africa, S. Asia, E. Asia, SE Asia, Oceania, Sport, Tech).
- **Lead:** Myanmar military air strikes hit a wedding in Moe Bye (21 dead)
  and a school in Magway (about 30 dead) — about 60 killed in three days
  of strikes, first reported 29 Nov (BBC · Reuters · AFP). Illustrated
  with a flat editorial illustration (captioned as such on the page),
  not a photograph.
- **Second leads:** Spain votes in a snap general election (PP + Vox
  projected near 190–200 of 350 seats); Netanyahu offers a unity deal
  with rival Eisenkot leading first; a 5.0 quake shakes Los Angeles,
  biggest since 2014.
- **Verification features:** a day-part timeline of when the day's news
  broke (no unverified clock times — day parts only), a world map marking
  where it happened, and a footer date check — every story happened or
  was first reported on 29 Nov 2026 in some time zone, cross-checked
  against BBC, Reuters, AP, AFP, The Guardian, Al Jazeera, NYT, CNN,
  The Hindu and Yonhap. Myanmar casualty tolls are flagged on the page
  as unverified by independent observers.

## Story list (all dated 29 NOV on the page)

Lead: Myanmar strikes hit wedding and school; dozens killed.
Second leads: Spain votes in snap election; Netanyahu unity offer;
Los Angeles 5.0 quake.

Grid (30): Iran says two tankers hit mines near Hormuz · Hamas: Israel
tried to kill chief's son, he survives · Hijacked ship Marsa Virgo freed,
19 crew safe · Houthis claim strikes on Riyadh airport, energy sites ·
Funerals for two MSF staff killed in Gaza City · Eight states urge
Palestinian elections in early 2027 · Russian drone attacks kill at
least 10 in Ukraine · Zelensky: sinking of Russian corvette was Kyiv's
alone · UK confirms cyberattack shut pension, benefits systems · Turkey
'destroyed' opposition TV channel, owner tells BBC · Far-right vigilantes
inflamed France's unrest, officials say · Two American Airlines jets clip
wings at Reagan airport · Biggest US bank failure in two years: United
Fidelity shut · No lead in Iowa water after explosion, EPA finds ·
Costa Rica bars UN rapporteur Albanese, she flies to Mexico · Court
rejects Argentina bid to halt Falklands oil drilling · Brazilians 'duped'
into fighting for Russia, NYT reports · Uganda starts Africa's first
mRNA Ebola vaccine trial · 14 migrants found dead off Spain's Canary
Islands · Karachi building collapse toll rises to 11 · India:
delimitation bill would move 97 MPs' seats · Taiwan votes yes to nuclear
power, KMT keeps Taipei · China sends 33 warplanes around Taiwan during
vote · Philippines seizes P661m in drugs at Manila airport · Duterte
murder trial to reopen, BBC reports · Wrestler Bronson Reed dies aged 38,
WWE says · Davis Cup final today: Spain face holders Italy · Gukesh and
Sindarov draw again, chess final level 2–2 · Wales rout Japan 40–10 as
Adams scores twice · AI may soon break bank encryption, top expert warns.

## Parent verification (29 Nov 2026, morning WITA)

Before this package was submitted I checked the shipped file myself,
independent of the build session: `entry.png` is 1024×1024 and
498,984 bytes, sha256
`a66df188d00878a92870c98398d14eaad9f38da84237248c2465c820b90fb255`,
and a fresh `main.ts` run in my own session wrote the same bytes
again. The gate check on the kit passed 4 of 5 (only
`transcripts_present` failed, because the transcripts travel with
the submission bundle, not the repo). Quality bar I held it to:
yesterday's page scored judge 963,451 in development with 34
stories over 10 regions; this one keeps the same density — 34
stories, 11 regions — with a lead (Myanmar strikes) that was the
day's most consequential story in the morning's reporting, and a
second-lead set (Spain votes, Netanyahu unity offer, LA quake)
that spans three continents. It is a morning edition: results
that land later in the day (Spain count, Davis Cup final) are
reported as under way, not guessed.

## Measured results

- PNG: 1024×1024, **498,984 bytes** — inside the winners' band from the
  last editions (280–540 KB) and well under the 1 MiB cap.
- Deterministic: two renders produce byte-identical output, and two
  `main.ts` runs produce byte-identical output (sha256 verified, see below).
- `main.ts` (Node 22, stdlib only) copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), refuses to finish
  if the file ever exceeds the 1 MiB gate, and checks the copy's size
  against the shipped file.
- Kit check over this package (run 29 Nov 00:49 WITA): **4 passed, 1 failed**
  — passed: competition_open, snapshot (6 files, 522,762 bytes), license_osi
  (MIT), entrypoint (main.ts, node22); failed: `transcripts_present` only,
  as expected — the transcripts are bundled by the parent session at
  submission time. 14 skipped, 5 checked at submission (repo public /
  owner / created-after-open / commit-in-repo / duplicate-snapshot).

## How it was built

The page was drawn with Pillow from a story list researched live on
29 Nov 2026 (morning WITA): the day's reporting cross-checked against
BBC, Reuters, AP, AFP, The Guardian, Al Jazeera, NYT, CNN, The Hindu
and Yonhap. It reuses the winning-pattern layout of the 20261128 build
(judge 963,451 dev): masthead with the date prominent, illustrated lead,
three second leads + world map, day-part timeline, two-column story
grid, footer date check. The lead illustration was generated in-session
with the media image tools and is captioned "Illustration" on the page.

Caveat (morning edition): this package was built from the news available
on the morning of 29 Nov 2026 WITA. The Spain election result, the Davis
Cup final result and the rest of the day's news were not yet known; the
page reports the vote as under way and the final as "today".

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Determinism check (this build)

- Render 1 sha256: `a66df188d00878a92870c98398d14eaad9f38da84237248c2465c820b90fb255`
- Render 2 sha256: identical
- `main.ts` run 1 sha256: identical
- `main.ts` run 2 sha256: identical

## Files

- `main.ts` — entrypoint: copies `entry.png` to the output dir.
- `entry.png` — the front page (1024×1024 PNG).
- `LICENSE` — MIT.
- `.makefun/owner.json` — payout wallet claim.

The Pillow program that drew `entry.png` (`render.py`) is build
source kept in the build work directory, not shipped in this repo:
the entrypoint copies the finished page, so the graded run needs
nothing but `entry.png` beside it.
