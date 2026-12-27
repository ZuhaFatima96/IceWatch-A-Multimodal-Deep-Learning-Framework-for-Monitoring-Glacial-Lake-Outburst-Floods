# IceWatch frozen model at unseen ice-dammed lakes in Asia: pre-registration (27 December 2026)

Written on 27 December 2026 (Asia/Karachi), after the outbursts had been dated from images and before any model input at these lakes (lake areas of notebook 06, catchment drivers of notebook 07) had been received or looked at. The dating itself used images and water maps of the same satellites. How the lakes were chosen and the dates read is in `IceWatch_asia_test.md`. This test is reported beside the first one (17 lakes in the Alaska region and Patagonia, where the model did not meet its three marks), whatever it shows.

**First amendment, later on the same day, still before any model input had been received:** the scoring script now finds notebook 50 beside itself in the repository and stops if its code has changed, the separate code for the recomputation is named, and references to internal files were taken out. Lakes, dates, model, marks and analysis stayed as they were.

**Second amendment, the same evening, before any probability or score at these lakes had been computed.** The version before it is in the history of the public repository (upload of 27 December 2026, 16:08, commit 5b03fd2). By the time of this amendment the inputs of 12 of the 24 lakes had been received (notebook 15, part 2: six nearby lakes and six farther ones), and their outlines and clear dates had been looked at on figures that show no outburst dates.

- The verdict now rests on the lakes of the Karakoram and West Kunlun, 226 to 700 km from Shisper. Ice-dammed lakes differ from region to region, so the model is judged in the region where it was developed. The 13 farther lakes (East Kunlun and inner Tibet, 1,050 to 1,546 km), and all 24 pooled as first written, are reported beside it.
- W Kunlun 371 is untestable by the size rule: its outline is 124 pixels, 0.0496 km2. The first test's code rounds an outline to three decimals and would have let it pass at 0.050, so the scoring now compares four decimals. The result with this lake is reported too.
- Model, dates, marks and processing are unchanged.

## Question

Does the first test's frozen model, unchanged, warn of outbursts at unseen ice-dammed lakes of the region of Shisper (Karakoram and West Kunlun) that drain about once a year and lose at least half their area? A pass would support a warning claim for this kind of lake in this region only.

## Frozen model

`frozen_model.json`, SHA-256 `6005dbe9bd570332fbb76616c3e950da92e42ba3565522d1c6b15ebbf70c78f4`: the file of the first test, applied as saved. Logistic regression on 13 variables (lake + drivers), developed at Shisper, Khurdopin, Kyagar and Merzbacher; alert when the probability is at least 0.5; target: an outburst within the next 14 days.

## Test lakes and outbursts

- Lakes: the 29 lakes of the rule in `IceWatch_asia_test.md`, less five fixed before the final dates: E Kunlun 95 (no lake seen), E Kunlun 98 (outline 0.02 km2), Tibet 168, 187 and 188 (no confirmed outburst). **24 lakes: 11 in the Karakoram and West Kunlun, which decide the verdict, and 13 in the East Kunlun and inner Tibet.**
- Outbursts: a lake goes from at least 80 % of its extent before to at most half, with bare ground (or stranded ice) seen in its outline afterwards. The window runs from the last view with the lake to the first without it. **Dated** means a window of at most 10 days, as in the first test.
- **92 dated outbursts at 24 lakes in the scored seasons** (October 2017 to September 2025): **42 at the 11 nearby lakes, 41 without W Kunlun 371**, and 50 at the 13 farther ones. Median window 5 days. 87 of them are proved by clear images on both sides. Five (marked *) lie under fresh snow afterwards: there the published list has the outburst, and radar or the lake's shape shows it gone.
- Of the 101 outbursts that the published list (Zhang et al., 2026) gives for these lakes in 2018 to 2024, 67 are dated here within 10 days, 12 are seen with a looser date and 22 are not seen. 13 dated ones up to 2024 are not in the list, and 12 fall in 2025, after its end.
- Agreement with the published dates: 43 of the outbursts dated here also have a published window in days, and 42 of the 43 overlap (Tibet 420 in 2020 ends two days before the published one begins). The four that the list itself dates within 10 days all agree; one of them (W Kunlun 371 in 2023) was first read as freezing and read again after this comparison.
- Days left out, as in the first test: from 14 days before to the end of (a) every outburst with a looser window, (b) every published outburst that the images do not show, over its published window (year-only entries: from the last view of the full lake that year, else from 1 January, to 31 December), (c) one unclear fall (Tibet 74, 2023).
- Fingerprints: the sorted lines lake|start|end of the dated outbursts (94 lines, 2 of them in the first season, not scored) have SHA-256 `333b4346ea91e76a3dbc1049fb4fb3add1ee14013a9d7739d15b5a81d1c631ec`; those of the nearby lakes alone (44 lines) `a155ccf30bbc23d0ef5ee4fd72f5e6daa24d1459746ea24e86b4f2958772c2d3`, those of the farther lakes (50 lines) `7d547ce91fbd1cf15abef08e7d45d2a9000bd812a42c24f964ea4f6a1c904bfd`. The scoring stops if they differ. File `asia_outbursts.json` `9cbcc75abbc85cfc37b0e9dc5337788a8d24d8e32f12813175e4ac045dc7a86c`; table `IceWatch_asia_outbursts.csv` `0a6bb13d9c565195fe6bf80ac7553f19795e3473f98419d29d52faec6541d03f`.

| Lake | Lat, lon | Region | Search radius | Dated outbursts (scored) | Windows left out |
|---|---|---|---|---|---|
| Karakoram 250 | 35.453, 77.465 | Karakoram and West Kunlun | 1.5 km | 6 | 0 |
| Karakoram 252 | 35.476, 77.513 | Karakoram and West Kunlun | 1.5 km | 5 | 3 |
| Karakoram 256 | 35.507, 77.522 | Karakoram and West Kunlun | 0.9 km | 8 | 1 |
| E Kunlun 138 | 36.525, 87.377 | East Kunlun and inner Tibet | 0.9 km | 7 | 0 |
| E Kunlun 117 | 36.367, 87.608 | East Kunlun and inner Tibet | 0.9 km | 6 | 2 |
| Tibet 420 | 34.45, 85.918 | East Kunlun and inner Tibet | 1.5 km | 7 | 1 |
| Tibet 171 | 34.386, 85.931 | East Kunlun and inner Tibet | 1.5 km | 5 | 2 |
| Karakoram 294 | 35.92, 77.238 | Karakoram and West Kunlun | 0.9 km | 7 | 1 |
| E Kunlun 90 | 35.863, 90.778 | East Kunlun and inner Tibet | 0.9 km | 5 | 3 |
| Tibet 2 | 33.233, 91.087 | East Kunlun and inner Tibet | 0.9 km | 8 | 1 |
| Tibet 34 | 33.844, 89.12 | East Kunlun and inner Tibet | 1.5 km | 1 | 3 |
| W Kunlun 350 | 35.256, 80.729 | Karakoram and West Kunlun | 1.5 km | 3 | 0 |
| Karakoram 281 | 35.834, 77.27 | Karakoram and West Kunlun | 1.5 km | 5 | 0 |
| Tibet 75 | 35.609, 89.807 | East Kunlun and inner Tibet | 0.9 km | 2 | 0 |
| Tibet 74 | 35.612, 89.802 | East Kunlun and inner Tibet | 0.9 km | 1 | 2 |
| E Kunlun 99 | 35.894, 90.835 | East Kunlun and inner Tibet | 0.9 km | 3 | 4 |
| Karakoram 300 | 35.975, 77.162 | Karakoram and West Kunlun | 1.5 km | 1 | 2 |
| Karakoram 317 | 36.118, 77.069 | Karakoram and West Kunlun | 1.5 km | 1 | 2 |
| Karakoram 244 | 35.473, 77.715 | Karakoram and West Kunlun | 1.5 km | 4 | 0 |
| W Kunlun 371 | 35.566, 81.895 | Karakoram and West Kunlun | 1.5 km | 1 | 5 |
| Tibet 28 | 33.764, 89.021 | East Kunlun and inner Tibet | 1.5 km | 2 | 5 |
| W Kunlun 405 | 35.591, 82.282 | Karakoram and West Kunlun | 1.5 km | 1 | 6 |
| E Kunlun 129 | 36.5, 87.475 | East Kunlun and inner Tibet | 1.5 km | 2 | 0 |
| Tibet 7 | 33.358, 91.061 | East Kunlun and inner Tibet | 1.5 km | 1 | 4 |

Dated outbursts (last view with the lake, first without it):

- Karakoram 250: 2020-08-19 to 08-25; 2021-08-26 to 08-30; 2022-07-16 to 07-21; 2023-07-26 to 08-02; 2024-07-30 to 08-04; 2025-07-09 to 07-13
- Karakoram 252: 2021-08-30 to 09-02; 2022-09-26 to 10-03*; 2023-09-22 to 10-01*; 2024-08-24 to 08-26; 2025-07-27 to 07-29
- Karakoram 256: 2018-07-02 to 07-09; 2019-07-15 to 07-22; 2020-07-10 to 07-11; 2021-07-16 to 07-18; 2022-07-01 to 07-03; 2023-07-21 to 07-26; 2024-07-10 to 07-15; 2025-07-01 to 07-05
- E Kunlun 138: 2018-07-05 to 07-11; 2019-08-14 to 08-24; 2020-08-01 to 08-08; 2021-08-02 to 08-04; 2022-07-28 to 07-30; 2023-08-09 to 08-15; 2024-08-04 to 08-10
- E Kunlun 117: 2018-08-06 to 08-11; 2021-08-20 to 08-25; 2022-08-03 to 08-08; 2023-08-21 to 08-27; 2024-08-10 to 08-15; 2025-07-30 to 08-04
- Tibet 420: 2018-06-30 to 07-05; 2020-07-09 to 07-13; 2021-07-10 to 07-19; 2022-07-05 to 07-09; 2023-07-19 to 07-24; 2024-07-10 to 07-18; 2025-07-16 to 07-21
- Tibet 171: 2020-07-09 to 07-19; 2021-07-14 to 07-19; 2022-07-05 to 07-13; 2023-07-19 to 07-27; 2025-07-13 to 07-16
- Karakoram 294: 2017-09-29 to 10-04 (first season, not scored); 2018-07-26 to 07-31; 2020-07-21 to 07-26; 2021-09-07 to 09-14; 2022-07-16 to 07-21; 2023-08-05 to 08-10; 2024-09-18 to 09-21; 2025-07-06 to 07-10
- E Kunlun 90: 2018-07-24 to 07-26; 2019-08-26 to 08-31; 2022-07-17 to 07-22; 2024-07-17 to 07-23; 2025-07-19 to 07-24
- Tibet 2: 2018-07-02 to 07-08; 2019-08-07 to 08-08; 2020-06-27 to 07-03; 2021-08-03 to 08-08; 2022-06-23 to 06-28; 2023-07-20 to 07-24; 2024-07-24 to 07-30; 2025-07-19 to 07-25
- Tibet 34: 2022-08-16 to 08-20*
- W Kunlun 350: 2018-09-02 to 09-07*; 2022-08-27 to 08-29; 2024-08-18 to 08-24
- Karakoram 281: 2017-08-19 to 08-26 (first season, not scored); 2020-09-07 to 09-09; 2022-08-17 to 08-20; 2023-09-09 to 09-13; 2024-08-14 to 08-19; 2025-07-30 to 07-31
- Tibet 75: 2022-08-17 to 08-25; 2024-09-15 to 09-21
- Tibet 74: 2024-09-15 to 09-21
- E Kunlun 99: 2021-08-22 to 08-27; 2022-07-24 to 07-28; 2023-08-23 to 08-29
- Karakoram 300: 2024-09-09 to 09-13
- Karakoram 317: 2025-09-13 to 09-18
- Karakoram 244: 2022-08-20 to 08-21; 2023-08-02 to 08-04; 2024-07-07 to 07-15; 2025-07-17 to 07-24
- W Kunlun 371: 2023-08-22 to 08-31*
- Tibet 28: 2022-08-16 to 08-24; 2023-08-16 to 08-23
- W Kunlun 405: 2024-07-16 to 07-19
- E Kunlun 129: 2022-09-08 to 09-13; 2023-08-09 to 08-15
- Tibet 7: 2023-09-11 to 09-15

Windows left out:

- Karakoram 252: 2017-07-27 to 08-08; 2018-09-22 to 12-31 (published); 2019-10-03 to 12-31 (published)
- Karakoram 256: 2017-07-02 to 07-14
- E Kunlun 117: 2017-08-16 to 08-31; 2020-08-08 to 10-07 (published)
- Tibet 420: 2019-07-25 to 08-05
- Tibet 171: 2019-08-14 to 09-07 (published); 2024-07-10 to 07-21
- Karakoram 294: 2019-09-30 to 12-31 (published)
- E Kunlun 90: 2017-07-10 to 08-03; 2021-07-28 to 08-09 (published); 2023-07-30 to 08-10
- Tibet 2: 2017-06-25 to 07-11 (published)
- Tibet 34: 2017-08-18 to 08-31; 2018-08-12 to 08-31; 2019-09-10 to 10-27 (published)
- Tibet 74: 2022-08-09 to 09-09 (published); 2023-07-30 to 08-11
- E Kunlun 99: 2017-08-11 to 09-28 (published); 2018-08-18 to 11-26 (published); 2019-09-12 to 11-13 (published); 2024-07-12 to 07-23
- Karakoram 300: 2020-10-24 to 12-31 (published); 2022-09-01 to 09-14
- Karakoram 317: 2021-01-01 to 12-31 (published); 2024-08-14 to 09-06
- W Kunlun 371: 2018-07-23 to 08-30 (published); 2021-08-19 to 09-03; 2022-08-04 to 08-27; 2024-08-13 to 09-01; 2025-07-15 to 07-26
- Tibet 28: 2018-07-22 to 08-22 (published); 2019-10-15 to 10-27 (published); 2021-08-09 to 08-30; 2024-07-29 to 08-09; 2025-07-31 to 08-12
- W Kunlun 405: 2017-08-22 to 09-04; 2018-07-23 to 09-02 (published); 2020-06-30 to 08-14 (published); 2021-08-06 to 08-17 (published); 2022-07-11 to 08-19; 2023-07-20 to 08-07
- Tibet 7: 2018-05-25 to 07-22 (published); 2021-04-09 to 09-06 (published); 2022-06-23 to 08-10 (published); 2023-07-20 to 08-22 (published)

## Processing, frozen

- Notebooks 06 and 07 of the first test, code and settings unchanged (compared line by line), run as notebook 15 in two parts, the nearby lakes of part 1 first. Left out: the Sentinel-1 part, so the secondary group "all variables" is not reported.
- Notebook 15's check figures show no outburst dates, so outlines are judged blind. Allowed before scoring, from these figures alone: correcting a lake's point or search radius. A lake whose usual footprint is under 0.05 km2 is untestable and left out. Any other change is reported as a deviation, with results with and without it.
- Outlines of the first 12 lakes, looked at on 27 December: each lies on its lake, and no point or radius was changed. Karakoram 281's outline has a second, smaller part 0.5 km from the first (46 of 171 pixels), kept as measured. Two single dates under a low autumn sun stand out and are kept, like the odd dates of the first test: Karakoram 244 on 24 October 2020 (35 m deep, against at most 3.9 m on its other dates) and W Kunlun 371 on 23 October 2020 (1.26 km2, against at most 0.05 km2).
- Scoring: the four cells of the first test's notebook 50 run as they stand (`asia_scoring.py`, SHA-256 `c5d2b52d4068f14233c9b98cdf680973be0ee100f78d7d3d202f0a80cf40e2b9`), with only the lake list, the fingerprint, the region names, the secondary groups, the output folder and the rounding of an outline's size changed. Run on the first test's own tables, this code gives the first test's result: 45 of 114 caught, alerts on 7.4 % of other days, AUC 0.775 against 0.798, with every daily probability within 0.0005.

## Scoring

- Each season (1 October to 30 September) is scaled by that lake's earlier seasons only; the season ending in 2017 is not scored.
- **Verdict (lake + drivers, all scored outbursts at the testable lakes of the Karakoram and West Kunlun pooled), the first test's three marks:** (1) at least two thirds caught, meaning an alert on a scored day within 14 days before the outburst; (2) alerts on at most 5 % of other scored days; (3) AUC on days with a lake above that of each lake's own calendar. The model passes only if all three hold. It is scored once, when these lakes are all measured.
- Beside the verdict: the 13 farther lakes alone, and all 24 lakes pooled, once they are measured; the result with W Kunlun 371; the Karakoram and the West Kunlun apart; every lake weighted equally; without the five outbursts under snow; without windows that reach October; outbursts in the published list and the others; with and without a clear Sentinel-2 view 1 to 14 days before; the lake (S2) group alone; whole-record scaling; targets of 7 and 30 days; the lake-area rule; alerts on other days with a lake; the calendar at the model's own alert rate. Intervals as in the first test (Wilson; 500 resamples of lake-seasons, seed 0).
- The three marks are recomputed with separate code (`recompute_marks.py`) before anything is reported. On the first test it gives 45 of 114 caught, alerts on 7.4 % of other days and AUC 0.776 against 0.798.

## Known limits, stated in advance

- 41 outbursts at ten lakes are few, so the intervals will be wide. Three of the ten have a single dated outburst and so no calendar of their own; their days do not enter the third mark, as in the first test.
- The eight Karakoram lakes lie 19 to 52 km from Kyagar, one of the four lakes the model was developed at, so they share its weather. None of their outbursts was used in the development.
- Only outbursts that images or radar could date are scored, so the lake was often in view shortly before. This favours the model. The share of published outbursts that could not be dated is reported with the result.
- The dates were read from images by one reader, the AI model Claude, not measured in the field.
- The dating rule was amended after the images were seen, on the images and the four known lakes alone: bare ground as proof, the clause for snow, and radar to narrow a window.
- The rule asks for repeated outbursts, so a calendar can be hard to beat. Most of these lakes lie beside ordinary glaciers, not surging ones.
- Many are small (0.05 to 0.4 km2), near the size limit of the lake outline.
- Lakes in one valley share weather and images, so the outbursts are not fully independent.

## References

- Lützow, N., Veh, G., & Korup, O. (2023). A global database of historic glacier lake outburst floods. Earth System Science Data, 15, 2983 to 3000. https://doi.org/10.5194/essd-15-2983-2023
- Zhang, T., Wang, W., Wang, X., Liao, Y., & An, B. (2026). Evolution and drainage of ice-dammed lakes in the interior Tibetan Plateau. Science China Earth Sciences, 69, 552 to 563. https://doi.org/10.1007/s11430-025-1769-2
