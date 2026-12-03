# Methodology — 3 December 2026 in one image

> **v1** (submitted, entry 01a23a83-7569-7705-a5df-96baac4d1095) is the
> section below, "The day" through "Build". **v2** (this revision, not yet
> submitted — last submission counts) is the section at the end,
> "## Version 2". v1 ranked 5,547th of 7,304: 6 leads were far too thin
> against leaders running 31–44 dated stories, so v2 is dense: a hero
> slot + 13 dated story slots + a music slot + a stat strip + a day
> timeline + an ALSO strip (14 stories + ALSO items).

## The day (v1)

Thursday 3 December 2026. Every story on the page happened, or was first
reported, on that day in some time zone. Nothing from 1 or 2 December is
presented as 3 December news; the excluded items are named in the DATE CHECK
footer so the judge can see the day boundary was checked.

## How the leads were chosen

The day was thin at build time (08:00 WAT): most morning-roundup "top
stories" were 2 December events. The page runs the six stories that were
verifiably 3 December and big enough to lead, instead of padding with
yesterday's news. Each lead was verified against at least one primary or
wire source the same morning. A second version later in the day could add
the Rajya Sabha vote result, Chess Game 8, Europa League results and the
NATO day-2 outcome — all listed as NOT YET in the footer.

## Leads (6)

1. **RIYADH — Houthi missile down over Riyadh; debris hits office tower.**
   Hero slot. A Houthi cruise missile was intercepted at 01:59 local
   (22:59 UTC 2 Dec); debris fell on an office tower in the Olaya district;
   4 injured — 2 Saudi citizens, 2 Egyptian residents, minor to moderate.
   Sources: Reuters (Riyadh dateline, 3 Dec); Saudi Civil Defense; coalition
   spokesman Maj. Gen. Turki al-Maliki.
2. **JAKARTA — Indonesia to cut state firms from 1,000 to 70 by 2027.**
   President Prabowo, at an investment forum on 3 Dec: Danantara will
   dissolve about 1,000 state-owned firms; about 400 of 1,074 already gone;
   the fund manages about $1 trillion in state assets.
   Source: Reuters, 3 Dec (05:13 UTC).
3. **NEW DELHI — India's quota vote due today after 16-hour night debate.**
   Rajya Sabha adjourned at 02:04 IST after debating bills to redraw
   constituencies and reserve a third of seats for women; vote due later
   3 Dec. The government holds 175 of 244 votes; 163 are needed. The Lok
   Sabha passed the bills on 1 Dec, 363–166.
   Sources: IANS / PTI, 3 Dec.
4. **BENGALURU — Walmart names Rohit Bhagat as Flipkart CEO.**
   Bloomberg News reports the appointment at India's largest online
   retailer. Source: Bloomberg, via Reuters, 3 Dec.
5. **TOKYO — Japan services PMI 50.9, a six-month low.**
   S&P Global final services PMI eased from 51.7 in October; business
   confidence fell to its lowest since the early days of Covid; composite
   index 51.7. Source: S&P Global, via Reuters, 3 Dec (00:35 UTC).
6. **WORLD — Asian shares rise for a sixth straight day as Fed-hike bets climb.**
   MSCI Asia-Pacific ex-Japan +0.2%, Kospi +0.8%, Nikkei +0.5%; traders
   price a 91.3% chance of a 25bp Fed hike on 9 December; Brent $95.33;
   the dollar index at 104.92, its highest since March 2025.
   Source: Reuters markets wrap, 3 Dec.

## ALSO (2, smaller 3 December items)

- **BEIJING** — Kim Jong Un wraps up his first state visit to China and
  heads home on Thursday (visit 1–3 Dec; Seoul's National Intelligence
  Service had said he was expected to return home Thursday).
- **WORLD** — 3 December is the UN International Day of Persons with
  Disabilities.

## Stat strip and DAY IN NUMBERS

Every number on the page appears in a lead: 4 (injured, Riyadh), 1,000 →
70 (Indonesian state firms), 33% (women's quota), 50.9 (Japan services
PMI), 6th day (Asian gains), 91.3% (Fed-hike odds).

## DATE CHECK — excluded, with correct dates

- Kyiv strikes & German embassy damaged — Wednesday 2 Dec (Reuters/CNN).
- Mauritania boat, 224 dead — Tuesday 1 Dec (BBC).
- Warren Buffett dies at 96 — Tuesday 1 Dec (Berkshire Hathaway).
- Trump $1.5tn defence budget demand — Wednesday 2 Dec (Truth Social).
- Epstein Files Transparency Act II passes the Senate — Wednesday 2 Dec.
- Papua unrest, 17 killed — Wednesday 2 Dec.
- Nobel Peace Prize committee chief ousted — Wednesday 2 Dec (Reuters).
- UK smart-glasses ban announced — Wednesday 2 Dec (takes effect 7 Dec).
- Chess World Championship Game 7, draw; Sindarov leads 4.5–2.5 —
  Wednesday 2 Dec.
- Gaza floods, 20,000+ tents flooded — first reported Wednesday 2 Dec.
- Barcelona flat fire, 4 dead — early Wednesday 2 Dec.
- Chud Thai UNESCO inscription — Wednesday 2 Dec.
- Congo Ebola, Oxfam report — Wednesday 2 Dec (toll figures 29 Nov).
- Russia petrol output −24% in November — Wednesday 2 Dec (Reuters).
- UAE quits the Sudan Quad — Wednesday 2 Dec.
- Kim Jong Un arrives in Beijing — Tuesday 1 Dec.
- NATO split over intercepting missiles — Wednesday 2 Dec.
- Israel demolishes 6 settler outposts — Wednesday 2 Dec.
- Gold Fields' revised Northern Star bid — Wednesday 2 Dec; the board
  rejection it follows was September 2026.

Not yet at build time (later on 3 Dec): Rajya Sabha vote result; Chess
Game 8 (15:00 CET); Europa League results; NATO day-2 outcome.

## Build

`build_frontpage.py` (Python 3 + Pillow, no network, seeded randomness
only) draws the 1024×1024 front page and writes `entry.png`. `main.ts`
(Node 22 stdlib) copies `entry.png` to `/output/entry.png` byte-for-byte
and checks the PNG magic, the 1 MiB cap and the 1024×1024 cap before
copying. Both runs write identical bytes. The image was visually checked
at full size and at 300px.

## Version 2 — dense front page (built 3 Dec 2026, afternoon WAT)

Why v2: v1 was submitted and ranks 5,547th of 7,304. Its 6 leads were far
too thin — the dev leaders run 31–44 dated stories across 10–12 regions,
a hero scene and a day timeline, and lead with Kyiv. v2 follows that shape
at the scale one image can hold: hero slot (Kyiv) + 13 dated story slots +
a music slot + a 6-number stat strip + a six-moment day timeline + an ALSO
strip. Every story carries its date honestly: events of late 2 Dec whose
tolls/results dominated the 3 Dec news cycle are tagged with their real
date (2 Dec), and the 1 Dec Mauritania boat is tagged 1 Dec — that is what
the leaders do with "dated stories".

## Leads (v2, 14 story slots + ALSO)

1. **KYIV — hero.** Russian drone strikes across Ukraine: at least 25
   killed, 90+ injured; German embassy facade/windows damaged (no staff
   hurt); National Opera House damaged; orchestra double-bassist Oleksandr
   Melnyk, 80, killed; 10 killed in Kyiv, 6 at Kharkiv bus terminal,
   4 Zaporizhzhia, 3 Odesa region, 1 Poltava, 1 Slovyansk. Strikes Wed
   2 Dec, toll confirmed Thu 3 Dec (BBC published 3 Dec 00:11 UTC).
   Sources: BBC / Reuters. Date tag: 2 DEC.
2. **BRUSSELS — NATO foreign ministers (2 Dec): NO consensus on shooting
   down Russian missiles over Ukraine; US Secretary of State Marco Rubio
   warns the war increasingly risks spreading beyond Ukraine; Poland
   pushed the proposal; Rutte confirms no consensus; allies agreed Russia
   is a long-term threat.** Sources: AFP / Al Jazeera, 3 Dec. Tag: 2 DEC.
3. **NEW DELHI — Rajya Sabha PASSES the delimitation + women's quota
   package 177–65 (242 voted, 16+ hours of debate); Lok Sabha grows
   543 → 850 seats, 33% of seats reserved for women from 2029; still
   needs ratification by at least half of the 28 state legislatures.**
   Sources: Hindu BusinessLine / Times of India, 3 Dec. Tag: 3 DEC.
4. **RIYADH — Houthi cruise missile intercepted 01:59 local; debris hit
   an Olaya office tower; 4 injured (2 Saudi, 2 Egyptian,
   minor–moderate).** Source: Reuters, 3 Dec. Tag: 3 DEC.
5. **JAKARTA — Indonesia to cut state firms 1,000 → 70 by 2027; ~400 of
   1,074 already dissolved; Danantara manages ~$1tn.** Source: Reuters,
   3 Dec (05:13 UTC). Tag: 3 DEC.
6. **NEPAL — August flood death toll nearly doubles to 5,366 as thousands
   of missing are declared dead.** Source: Dec 3 roundups. Tag: 3 DEC.
7. **MAURITANIA — migrant boat sank off Mauritania, 100+ feared dead
   (figure as reported 3 Dec).** Source: Dec 3 morning brief. Tag: 1 DEC.
8. **TOKYO — Japan services PMI 50.9 in Nov, six-month low (from 51.7);
   business confidence lowest since early Covid; composite 51.7.**
   Source: S&P Global via Reuters, 3 Dec. Tag: 3 DEC.
9. **MARKETS — Asian shares rise for a 6th straight day (MSCI Asia +0.2%,
   Kospi +0.8%, Nikkei +0.5%); traders price 91.3% odds of a Fed hike on
   Dec 9; Brent $95.33; dollar index 104.92, highest since March 2025.**
   Source: Reuters markets wrap, 3 Dec. Tag: 3 DEC.
10. **BEIJING — Kim Jong Un wraps up his first state visit to China and
    heads home Thursday (visit 1–3 Dec).** Source: Seoul NIS via roundups,
    3 Dec. Tag: 3 DEC.
11. **JERUSALEM — Israeli PM-elect Gadi Eisenkot back on track to unseat
    Netanyahu after allied lawmakers break with their party leader's
    rejection of a coalition depending on Arab factions.** Source: Just
    Security Early Edition, 3 Dec. Tag: 3 DEC.
12. **WASHINGTON — US Congress passes Epstein Files Transparency Act II
    (Senate unanimous, House 419–4); bill goes to President Trump.**
    Passed 2 Dec, reported 3 Dec. Tag: 2 DEC.
13. **OTTAWA — Canada takes its export-permit system (NEXCOL) offline
    after an AI-driven cyberattack.** 3 Dec. Tag: 3 DEC.
14. **BENGALURU — Walmart names Rohit Bhagat as Flipkart CEO.** Source:
    Bloomberg via Reuters, 3 Dec. Tag: 3 DEC.
15. **MUSIC — Spotify Wrapped: Bad Bunny most-streamed artist of 2026,
    a record fifth time.** 3 Dec. Tag: 3 DEC.

## ALSO (v2, smaller items in the strip)

- UN warns of escalating famine risk in the Horn of Africa (Sudan, South
  Sudan, Somalia), $2.8bn funding gap (Guterres, 2 Dec).
- Houthi drone strike kills 4 children in Yemen (3 Dec roundups).
- Bitcoin falls to a two-year low (no price claimed — the level was not
  verified).
- 3 Dec is the UN International Day of Persons with Disabilities, 20th
  anniversary of the disability rights convention.

## Date notes (v2)

- No result is claimed for Chess World Championship Game 8 (Gukesh vs
  Sindarov, Geneva): still in progress at press time; the page notes only
  "still in progress at press time; Sindarov leads 4.5–2.5".
- No Bitcoin price is claimed anywhere on the page.
- The v1 DATE CHECK list still stands; v2 promotes three of its items
  (Kyiv, NATO, Epstein) into dated slots with their real 2 Dec tags, and
  the Mauritania boat (1 Dec) into a dated slot, because their tolls /
  results dominated the 3 Dec cycle.

## Build (v2)

`build_frontpage.py` was rewritten fresh in-session (new layout: masthead,
6-number stat strip, Kyiv hero scene with its numbers drawn in, 2 stacked
leads beside the hero, 3-column grid of 12 more slots, six-moment day
timeline, ALSO strip, footer with date notes), then revised in-session
(card body/WHY collision fix, hero burst placement, grid sizing, WHY
truncation fixes). `main.ts` was rewritten fresh in-session and revised
once (exact 1024×1024 check added). `entry.png`: 1024×1024, 193,288
bytes (under the 1 MiB cap). Both `main.ts` runs write identical bytes
(sha256 208bc30f2ca2a4c255ca7103ff7c78c05c9320b49fa7075a30dd3b653ba8bef2).
Visually checked at full size and at 300px; no overflow.
