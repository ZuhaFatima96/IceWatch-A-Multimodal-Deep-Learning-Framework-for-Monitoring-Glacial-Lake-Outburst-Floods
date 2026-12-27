# IceWatch frozen precursor test: pre-registration (25 December 2026)

Public copy; only references to internal files were changed.

Written on 25 December 2026 (Asia/Karachi), before any Sentinel-2, Sentinel-1, ERA5-Land or MODIS data at the test lakes were processed or looked at. The plan of that day counted 16 lakes; the rule below gives 17 once dates are narrowed, as the plan foresaw. Two amendments are marked below: the search radius (25 December, before any processing) and the outline check (26 December, after notebook 06 had measured the test lakes and before any test result existed).

## Question

Does the IceWatch precursor model, frozen after development at Shisper, Khurdopin, Kyagar and Merzbacher, warn of outbursts at ice-dammed lakes it has never seen?

## Frozen model

- File `frozen_model.json`, SHA-256 `6005dbe9bd570332fbb76616c3e950da92e42ba3565522d1c6b15ebbf70c78f4`. It is applied as saved and never refitted.
- Trained on every scored day of the four development lakes, October 2016 to September 2025: 12,814 scored days, 186 target days, 17 outbursts. Source table: `precursor_with_merzbacher/precursor_daily.csv` (notebook 50, run of 25 Dec 2026), SHA-256 `b8a058d46224f60f4c793b010e5111ab4bc801a9ed526b2f352edfaaf538d3ef`. Notebook 50's own code refits these weights from that table to within 5e-11.
- Logistic regression, C = 1, balanced class weights, mean imputation; alert when the probability is at least 0.5. Target: an outburst within the next 14 days.
- Primary group, lake + drivers (13 variables): lake_area, lake_depth, lake_vol_growth, lake_max_season, pdd_cum, pdd_7, sw_abs_7, rain_7, rain_cum, snowfall_cum, melt_cum, runoff_cum, snow_frac.
- Secondary groups, reported but not used for the verdict: lake (S2), all variables (adds s1_dark and Shisper's velocity and temperature anomalies, which are missing elsewhere and take the frozen imputer means), and the lake-area rule of notebook 50, run forward at each lake.

## Test lakes and outbursts

- Source: the repository tables drawn from version 4.2 of the global GLOF database (Lützow et al., 2023). Each outburst's window is narrowed to its own database row's Date_Min and Date_Max when both are full days and tighter, the rule already used for Khurdopin and Merzbacher in notebook 06. An outburst counts as dated when its window spans at most 10 days.
- Rule: ice-dammed; at least three dated outbursts between 1 October 2016 and 30 September 2025; at least 120 days a year with the sun 40 degrees or more above the horizon at the Sentinel-2 overpass (about 10:30 solar time), so that notebook 06's sun limit leaves a usable season; not a development lake; no engineered drainage in the period. Lac de Faverges is excluded because its 2019 drainage ran through a dug channel (Ogier et al., 2021).
- Result: 17 lakes and 136 dated outbursts (Alaska: 8 lakes, 73 outbursts; Patagonia: 9 lakes, 63 outbursts). The 15 outbursts of the first season are not scored (see scaling), leaving 121 scored outbursts. The complete list is `frozen_test_outbursts.csv`, SHA-256 `577a7c90d680f753fa349c1ac39b2bc943335cbb436b0349696b17e30b53b585`. As read by the notebooks from `lakes.json`, the sorted lines lake|start|end of these outbursts have SHA-256 `4e6f4ad94ffa5892e6322ee578301afe0ebc469db6c3455775b5f398228eb9dd`; notebook 50 stops if they differ.

| Lake | Database id | Lat, lon | Largest (median) area before an outburst in the database, km² | Search radius | Outbursts (scored) |
|---|---|---|---|---|---|
| Field PM29 | RGI60_01_58.997_-134.562 | 58.997, -134.562 | 1.38 (0.87) | 3 km | 5 (5) |
| Lake No Lake (Tulsequah) | RGI60_01_58.879_-133.863 | 58.879, -133.863 | 3.38 (2.11) | 3 km | 11 (9) |
| Fairweather n746 | RGI60_01_58.877_-137.769 | 58.877, -137.769 | 0.76 (0.54) | 1.5 km | 6 (6) |
| Gilkey PM31 | RGI60_01_58.763_-134.467 | 58.763, -134.467 | 2.20 (0.86) | 3 km | 4 (4) |
| Desolation Lake (Lituya) | RGI60_01_58.751_-137.604 | 58.751, -137.604 | 12.72 (5.09) | 8 km (5 km before the outline check) | 7 (6) |
| Suicide Lake (Mendenhall) | RGI60_01_58.459_-134.496 | 58.459, -134.496 | 0.75 (0.65) | 1.5 km | 27 (22) |
| Brady PM46 | RGI60_01_58.424_-136.644 | 58.424, -136.644 | 0.27 (0.17) | 1.5 km | 3 (1) |
| Summit Lake (Salmon) | RGI60_01_56.201_-130.08 | 56.201, -130.080 | 3.11 (1.60) | 3 km | 10 (9) |
| San Rafael U004 | RGI60_17_-46.666_-73.704 | -46.666, -73.704 | 0.62 (0.41) | 1.5 km | 3 (3) |
| Above Cachet 2 (Colonia) | RGI60_17_-47.142_-73.369 | -47.142, -73.369 | 0.87 (0.59) | 3 km (1.5 km before the outline check) | 7 (6) |
| Lago Cachet 2 (Colonia) | RGI60_17_-47.18_-73.261 | -47.180, -73.261 | 4.95 (3.82) | 5 km (3 km before the outline check) | 5 (2) |
| HPN1 | RGI60_17_-47.184_-73.819 | -47.184, -73.819 | 1.18 (0.66) | 3 km | 4 (4) |
| Acodado | RGI60_17_-47.25_-73.836 | -47.250, -73.836 | 1.97 (0.54) | 3 km | 25 (25) |
| HPN4 | RGI60_17_-47.436_-73.562 | -47.436, -73.562 | 1.16 (1.04) | 3 km | 4 (4) |
| Lago Témpanos Dos | RGI60_17_-48.728_-73.875 | -48.728, -73.875 | 1.19 (0.69) | 3 km | 8 (8) |
| Occidental | RGI60_17_-48.813_-74.039 | -48.813, -74.039 | 4.64 (3.06) | 3 km | 3 (3) |
| Laguna Viedma | RGI60_17_-49.546_-73.053 | -49.546, -73.053 | 8.05 (3.71) | 5 km | 4 (4) |

Outburst windows by lake (start to end; one date where both are the same day):

- Field PM29: 2018-07-06 to 07-13; 2019-07-21 to 07-31; 2021-07-19 to 07-29; 2023-07-15 to 07-24; 2025-07-20 to 07-27
- Lake No Lake: 2017-05-29; 2017-07-11; 2018-07-01; 2019-06-23; 2019-07-08; 2020-07-04; 2021-06-29; 2022-06-29; 2023-06-26; 2024-06-30; 2025-06-30
- Fairweather n746: 2018-07-13 to 07-20; 2018-09-15 to 09-20; 2018-10-31 to 11-06; 2020-06-21 to 07-01; 2021-07-19 to 07-29; 2022-06-16 to 06-25
- Gilkey PM31: 2018-07-03 to 07-13; 2020-05-29 to 06-05; 2022-06-17 to 06-24; 2024-06-17 to 06-27
- Desolation Lake: 2017-09-18 to 09-23; 2018-10-12; 2019-08-07; 2020-08-15; 2020-10-17 to 10-22; 2023-06-11; 2024-08-03 to 08-05
- Suicide Lake: 2017-05-30; 2017-06-13; 2017-06-26; 2017-07-04; 2017-07-15; 2018-07-17; 2018-08-07; 2018-08-13; 2018-08-24; 2018-08-29; 2019-07-13; 2020-07-30; 2020-08-20; 2020-09-04; 2020-10-11; 2021-06-23; 2022-07-06; 2022-10-24; 2023-08-03; 2023-08-18; 2023-09-02; 2023-09-14; 2023-09-24; 2023-10-07; 2024-08-03; 2024-10-18; 2025-08-12
- Brady PM46: 2017-05-23 to 05-27; 2017-09-30 to 10-10; 2018-05-07 to 05-15
- Summit Lake: 2017-07-03; 2018-07-15; 2019-07-10; 2020-07-30; 2021-06-07; 2022-07-26; 2023-06-26; 2023-10-27; 2024-07-21; 2025-07-10
- San Rafael U004: 2020-02-22 to 03-03; 2020-04-26 to 05-04; 2022-02-10 to 02-17
- Above Cachet 2: 2017-02-26 to 03-06; 2018-12-25 to 12-27; 2020-01-12 to 01-13; 2020-12-21 to 12-24; 2022-12-18 to 12-23; 2024-01-19 to 01-23; 2024-12-29 to 2025-01-04
- Lago Cachet 2: 2016-11-29; 2016-12-25; 2017-01-07 to 01-17; 2017-11-06; 2020-12-06 to 12-14
- HPN1: 2020-01-12 to 01-13; 2020-05-08 to 05-10; 2020-12-25 to 2021-01-04; 2025-07-19 to 07-25
- Acodado: 2019-02-20 to 02-24; 2019-04-10 to 04-19; 2019-05-27 to 05-30; 2019-11-24 to 12-03; 2020-08-20 to 08-24; 2020-12-03 to 12-07; 2021-01-23 to 01-30; 2021-06-18 to 06-27; 2021-10-30 to 10-31; 2022-01-27 to 01-28; 2022-03-16 to 03-18; 2022-04-21 to 04-27; 2022-11-08 to 11-16; 2022-11-17 to 11-26; 2023-01-22 to 01-31; 2023-04-25 to 05-04; 2023-06-09 to 06-10; 2023-06-10 to 06-15; 2023-10-26 to 10-31; 2023-12-17 to 12-18; 2024-01-19 to 01-20; 2024-05-07 to 05-09; 2024-05-09 to 05-10; 2024-08-07 to 08-13; 2024-10-23 to 11-02
- HPN4: 2021-02-15 to 02-23; 2022-01-11 to 01-18; 2023-04-11 to 04-15; 2024-02-24 to 03-04
- Lago Témpanos Dos: 2021-04-16 to 04-20; 2021-12-08 to 12-16; 2022-01-17 to 01-26; 2022-01-27 to 02-04; 2023-06-01 to 06-11; 2023-07-02 to 07-07; 2023-10-16 to 10-21; 2024-09-30 to 10-05
- Occidental: 2018-03-20 to 03-27; 2023-03-21 to 03-30; 2025-04-05 to 04-10
- Laguna Viedma: 2018-02-02 to 02-10; 2019-01-08 to 01-16; 2021-11-23 to 11-26; 2023-02-27 to 03-08

Loosely dated outbursts at these lakes are not targets; the days that depend on where they fell are left out, as in notebook 50.

## Processing, frozen

- Notebook 06 as accepted on 25 December 2026, unchanged: RiskFlow's water test, Cloud Score+ (cloud where cs_cdf is below 0.6; clear for the lake at most 10 % cloud and at least 95 % valid data over the footprint plus 100 m), sun at least 40 degrees, the snow and ice test, the frozen rule, the two-step footprint, depth and volume only for lakes of at least 50 pixels and depths up to 250 m. Lake point from the database.
- Search radius (amended on 25 December 2026, before any processing, from 1.5 km for every lake): 1.5 km where the database's largest area before an outburst is under 1 km², 3 km where it is under 5 km², 5 km above, so that large lakes are not cut off by the search circle. The development lakes used 1.5 and 3 km.
- The check figures of notebooks 06 and 07 show no outburst dates for test lakes, so outlines are judged blind.
- Notebook 07 as accepted: HydroBASINS catchment found within 80 km, at most 5,000 km², otherwise a box of 0.15 degrees around the lake.
- Notebook 50: the same daily table code (lake_days, carried, targets). Seasons run from 1 October to 30 September in the northern hemisphere and from 1 April to 31 March in the southern, labelled by the year in which they end.
- Allowed before scoring, from outline figures alone: correcting a lake's point or search radius. A lake whose usual footprint is under 0.05 km² is reported as untestable and left out. Any other change after test-lake data are seen is reported as a deviation, with results both with and without it.

## Outline check (amendment of 26 December 2026)

Made after notebook 06 had measured the 17 test lakes, from its check figures (no outburst dates shown) and its footprint lines, before notebooks 07 and 50 had run at any test lake.

- Accepted as measured (13): Field PM29, Lake No Lake, Fairweather n746, Gilkey PM31, Suicide Lake, Brady PM46, Summit Lake, San Rafael U004, HPN1, Acodado, HPN4, Lago Témpanos Dos and Occidental.
- Search radius corrected, as allowed above, because the lake ran to the edge of its circle: Desolation Lake from 5 to 8 km (the lake runs northwest beyond the circle; the footprint met the circle on 73 pixels), Above Cachet 2 from 1.5 to 3 km (cut off at the south; 28 pixels) and Lago Cachet 2 from 3 to 5 km (cut off at the north; 10 pixels). Notebook 06 measures these three again from the start and keeps their earlier records aside; the other lakes are untouched. Their new outlines are checked the same way before scoring.
- Laguna Viedma: its outline takes in glacier ice beside the lake, which passes the water test. Measured areas reach 13.65 km², against at most 3.30 km² in the database's records for 2017 to 2025 (8.05 km² in any year), and the footprint meets the circle on 175 pixels. No change of point or radius removes the glacier. The lake stays in the verdict, as pre-registered. The same three criteria without it are reported beside the verdict; this is a deviation from the pre-registration and never replaces the verdict.
- Noted, with no change: Lago Témpanos Dos and Occidental have few clear dates (29 and 21). Occidental's largest measured lake is smaller than the database's (1.43 against 4.36 km²), likely because parts under ice are not counted as water. Brady PM46 and Lago Témpanos Dos each have one date with an area several times their usual. Lago Cachet 2's volume stays near zero, as the DEM shows the lake surface.
- Second look, after notebook 06 had measured the three lakes again with their new circles (26 December), from their check figures and footprint lines, still before any test result existed. Lago Cachet 2 lies wholly inside its circle (usual footprint 3.64 km², largest 4.04 km²). Above Cachet 2 is no longer cut off (usual footprint 0.90 km², nothing on the circle); one clear date in early 2022 reaches 5.46 km², the date that already stood out in the first pass at 1.10 km², and it is kept as a single odd date, like those at Brady PM46 and Lago Témpanos Dos. Desolation Lake now ends inside its circle; its footprint still meets the circle on 40 pixels (73 at 5 km), at the tip of a narrow arm that floods up-valley at high water beyond the lake surface in the DEM, and what looks like glacier ice at the head of the valley lies just beyond. Its area rises and falls smoothly, without single-date spikes, and its largest, 13.09 km², is close to the database's 12.72 km²; 12 dates are now too deep for a depth (2 before). It is accepted at 8 km. With this the outlines of all 17 lakes are fixed, and nothing more is changed before scoring.

## Scoring

- Scaling at test lakes: each season is scaled by that lake's days in earlier seasons only (the same standardisation and 1 % rule as in development). The first season (ending in 2017) is therefore not scored.
- Verdict (lake + drivers, all scored outbursts at testable lakes pooled): (1) at least two thirds caught, meaning an alert on a scored target day within 14 days before the outburst; (2) alerts on at most 5 % of other scored days; (3) AUC on lake-present days (season maximum lake area at least 0.05 km², before the season's first outburst) above that of each lake's own calendar: a logistic regression on that lake's day of year (sine and cosine), fitted on its other seasons and scored on the same days. The model passes only if all three hold. No verdict is given until all 17 lakes have been measured or reported untestable.
- Reported beside the verdict: the same three criteria without Laguna Viedma (see the outline check); each lake weighted equally; Alaska and Patagonia apart; each outburst with its lead time (first alert within 60 days before it); outbursts in the first two months of a season apart (19 of the 121 scored), since lake values restart at each season's start; whole-record scaling, which scores the first season too; the secondary groups; the frozen 14-day model scored against 7- and 30-day targets. Intervals: Wilson for the share caught, 500 bootstrap resamples of lake-seasons (seed 0) for AUC.
- Expected difficulties, stated in advance: cloud and low sun at 56 to 59 degrees N and in Patagonia; Suicide Lake (27) and Acodado (25) hold 52 of the 136 outbursts.
- The result is recorded whatever it shows (`results/frozen_test`).

## References

- Lützow, N., Veh, G., & Korup, O. (2023). A global database of historic glacier lake outburst floods. Earth System Science Data, 15, 2983 to 3000. https://doi.org/10.5194/essd-15-2983-2023
- Ogier, C., Werder, M. A., Huss, M., Kull, I., Hodel, D., & Farinotti, D. (2021). Drainage of an ice-dammed lake through a supraglacial stream: hydraulics and thermodynamics. The Cryosphere, 15, 5133 to 5150. https://doi.org/10.5194/tc-15-5133-2021
