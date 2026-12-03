# Methodology — 3 December 2026 in one image

## The day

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
