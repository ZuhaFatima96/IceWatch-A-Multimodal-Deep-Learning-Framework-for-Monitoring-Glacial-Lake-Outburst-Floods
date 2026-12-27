<div align="center">

# IceWatch

**A multimodal deep-learning framework for monitoring glacial lake outburst floods, evaluated at Shisper Glacier, Karakoram**

[![Paper](https://img.shields.io/badge/paper-NHESS%20(under%20review)-b31b1b)](#citation)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

</div>

IceWatch combines a convolutional classifier of Sentinel-2 scenes with forecasts of glacier velocity and land-surface temperature and a probabilistic fusion stage. It is tested at the ice-dammed lake of Shisper Glacier (Hunza valley, Karakoram, Pakistan), which drained four times between 2019 and 2022. All data are taken over the lake and its ice dam, and scenes are labelled from a published outburst chronology (Lovell and Muhammad, 2025).

| Module | Model | Input | Output |
|---|---|---|---|
| **RiskFlow** | CNN (two convolution blocks, dense 64) | Sentinel-2 L2A, 6 bands, 5 x 5 km window at the lake, 128 x 128 px | probability that a scene shows the lake after an outburst |
| **TerraFlow** | Transformer encoder (4 layers, 8 heads, width 256) | previous 32 observed days of ITS_LIVE velocity of a pixel | maximum speed on the next observed day |
| **TempFlow** | stacked BiLSTM (128, 64, 32) | 30-day context of MODIS daytime land-surface temperature | temperature 1 to 4 days ahead |
| **FusionFlow** | log-odds pooling | RiskFlow and a daily logistic regression of velocity and temperature anomalies | fused probability, alert at 0.5 |

![IceWatch framework](docs/framework.png)

## Main results

- Trained on the years up to 2021 and tested on 2022 to 2025, RiskFlow detected both post-outburst scenes of 2022 with 2 false alarms in 102 other scenes. With each year held out in turn, it detected 4 of 7 post-outburst scenes with no false alarm in 151 others, whereas a water-index rule detected all 7 but raised 26 false alarms.
- A RiskFlow model trained on 103 other ice-dammed lakes did not transfer to Shisper.
- TerraFlow forecast the next observed velocity with a mean absolute error of 28.6 m/yr, against 40.7 m/yr for persistence.
- TempFlow was the most accurate forecast two days ahead at the lake (4.83 K, against 4.95 K for persistence and 5.10 K for climatology).
- Neither the agreement rule nor the fusion improved on RiskFlow. IceWatch can confirm drainage from the next clear scene; anticipating outbursts will require observations of lake filling.

## Forward-looking test

Added in December 2026: does an outburst follow within the next 14 days? A logistic regression combines the filling of the lake (area, depth and volume growth from Sentinel-2) with the weather of its catchment (ERA5-Land and MODIS). It was developed at four ice-dammed lakes. The model, three criteria and the test lakes were then [fixed in writing](docs/IceWatch_frozen_test_preregistration.md) before any data from 17 new lakes in the Alaska region and Patagonia were processed.

| | Criterion | Shisper, Khurdopin, Kyagar | With Merzbacher | 17 new lakes |
|---|---|---|---|---|
| Stage | | development | development | test, model fixed |
| Outbursts caught | at least two thirds | 7 of 9 | 16 of 17 | 45 of 114 |
| Alerts on other days | at most 5 % | 3.1 % | 4.2 % | 7.4 % |
| AUC on days with a lake | above the calendar | 0.81 | 0.92 | 0.78 |
| AUC of the calendar | | 0.90 | 0.90 | 0.80 |

At the new lakes the model ranked the days before an outburst better than chance but did not meet the criteria. Lake filling precedes outbursts; the model is not a working warning system. The tables and figures are in [`results`](results), and `python scripts/recompute_marks.py` computes this table again from the daily records. [`after_test_comparisons.csv`](results/frozen_test/after_test_comparisons.csv) says for each outburst whether it was caught, whether a clear image had been acquired in the 14 days before, and how many outbursts its season had.

**Second test, not scored yet.** The same model, unchanged, will be scored at unseen ice-dammed lakes near Shisper, in the Karakoram and West Kunlun: ten lakes with 41 outbursts dated from satellite images. Thirteen farther lakes, in the East Kunlun and inner Tibet, are reported beside them. Lakes, dates and criteria were [fixed](docs/IceWatch_asia_preregistration.md) on 27 December 2026. The result will be added here whatever it shows.

**Lake levels from SWOT.** At four of these 21 lakes (4 for development, 17 for the test) the SWOT radar satellite follows the level of the lake as it fills and drains ([figure](results/swot/IceWatch_swot_lake_levels.png), [table](results/swot/IceWatch_swot_lake_levels.csv)).

## Repository

| Notebook | Purpose | Runtime |
|---|---|---|
| [`01_sentinel2_export`](notebooks/01_sentinel2_export.ipynb) | Sentinel-2 L2A scenes of the lake on the GLOFNet archive dates; maps the lake centre | CPU |
| [`02_sentinel2_screening`](notebooks/02_sentinel2_screening.ipynb) | cloud screening of every Sentinel-2 acquisition, December 2018 to March 2025 | CPU |
| [`03_sentinel2_screening_2025_2026`](notebooks/03_sentinel2_screening_2025_2026.ipynb) | the same screening after the archive, with open water at the lake | CPU |
| [`04_modis_lst`](notebooks/04_modis_lst.ipynb) | MODIS MOD11A1 daytime LST on an 8 x 8 grid at the lake | CPU |
| [`05_itslive_velocity`](notebooks/05_itslive_velocity.ipynb) | ITS_LIVE v2 velocities over the tongue and the ice dam | CPU |
| [`06_lake_area_multilake`](notebooks/06_lake_area_multilake.ipynb) | lake area, depth and volume at the 4 development and 17 test lakes (Sentinel-2, Cloud Score+, Copernicus DEM) | CPU |
| [`07_catchment_drivers_multilake`](notebooks/07_catchment_drivers_multilake.ipynb) | daily weather, snow cover, glacier albedo and radar signal for each lake (Earth Engine) | CPU |
| [`08_swot_lake_levels`](notebooks/08_swot_lake_levels.ipynb) | lake levels from the SWOT satellite | CPU |
| [`10_riskflow`](notebooks/10_riskflow.ipynb) | RiskFlow: main split and leave-one-year-out, five seeds, water-index rule | GPU |
| [`11_multisite_export`](notebooks/11_multisite_export.ipynb) | Sentinel-2 scenes of 120 other ice-dammed lakes from the global GLOF database | CPU |
| [`12_multisite_riskflow`](notebooks/12_multisite_riskflow.ipynb) | RiskFlow trained on the other lakes and tested at Shisper | GPU |
| [`13_date_outbursts_asia`](notebooks/13_date_outbursts_asia.ipynb), [`14_drainage_images_asia`](notebooks/14_drainage_images_asia.ipynb) | satellite images from which the outbursts of the second test were dated | CPU |
| [`15_asia_lakes_part1`](notebooks/15_asia_lakes_part1.ipynb), [`part2`](notebooks/15_asia_lakes_part2.ipynb) | notebooks 06 and 07, settings unchanged, at the 24 lakes of the second test | CPU |
| [`20_terraflow`](notebooks/20_terraflow.ipynb) | TerraFlow: next-observation velocity forecasts | GPU |
| [`30_tempflow`](notebooks/30_tempflow.ipynb) | TempFlow: LST forecasts 1 to 4 days ahead, at the lake grid or the original points | GPU |
| [`40_fusionflow`](notebooks/40_fusionflow.ipynb) | velocity and temperature anomalies, tabular stream, FusionFlow and the decision rules | CPU |
| [`50_precursor_multilake`](notebooks/50_precursor_multilake.ipynb) | forward-looking test: development runs (`MODE = 'develop'`) and the test at 17 new lakes (`MODE = 'frozen test'`) | CPU |

`data/` holds the small inputs: the archive dates (`s2_dates.txt`), the lakes and outbursts selected from version 4.2 of the global GLOF database (`glofdb_*.csv`, Lützow et al., 2023) and the GLOFNet LST at the original points (`lst_original_points.csv.gz`). `scripts/make_figures.py` draws Figs. 2 to 5 and 9 to 11 of the paper from the notebook outputs; Figs. 6 to 8 are written by notebooks 20 and 30.

For the forward-looking test, `data/` holds the frozen model (`frozen_model.json`), the 136 dated outbursts of the 17 test lakes (`frozen_test_outbursts.csv`), the outbursts in Asia (`IceWatch_asia_outbursts.csv`, and `asia_outbursts.json` as the scoring reads them) and the SWOT records (`swot/`). `results/` holds what notebook 50 wrote and the SWOT table and figure, `docs/` the two pre-registrations. `scripts/recompute_marks.py` computes the three criteria apart from notebook 50, `scripts/make_swot_figure.py` draws the SWOT figure, and `scripts/asia_scoring.py` scores the second test with the code of notebook 50.

## Data

The data used in the paper are available at **[Google Drive](https://drive.google.com/drive/folders/1XktjHZsgBJCstKsLPvwWqq6DwIp2NaJO?usp=sharing)**:

| Folder | Content | Made by |
|---|---|---|
| `Shisper_lake_S2` | 158 Sentinel-2 L2A scenes (GeoTIFF, 6 bands, 10 m) and `lake_location.json` | notebook 01 |
| `Shisper_LST_MODIS` | `lst_lake.csv`, daytime LST of 64 points, 24 February 2000 to 1 January 2023 | notebook 04 |
| `Shisper_velocity_ITSLIVE` | `shisper_velocity.csv.gz`, 49.4 million image-pair velocities | notebook 05 |
| `RiskFlow_multisite_scenes` | one `.npz` of scenes per lake for the transfer test | notebook 11 |

All of them can be rebuilt from public archives with the notebooks: Sentinel-2 and MODIS from the [Microsoft Planetary Computer](https://planetarycomputer.microsoft.com), velocities from the [ITS_LIVE](https://doi.org/10.5067/JQ6337239C96) version 2 datacubes. The GLOFNet dataset (Fatima et al., 2025) is available [here](https://drive.google.com/drive/folders/191x2uwFRzgd2CMfqpqdVw0UrT5YZYjHN).

## Running

The notebooks are written for Google Colab and read and write folders under `DRIVE` (default `/content/drive/MyDrive`), set in the first code cell.

1. Put the data folders in `DRIVE`, or create them with notebooks 01 to 05 and 11.
2. Run `10_riskflow`, `12_multisite_riskflow`, `20_terraflow` and `30_tempflow` (with `SITE = 'lake'`, and with `SITE = 'original_points'` for the comparison) on a GPU runtime.
3. Run `40_fusionflow`.
4. `python scripts/make_figures.py <DRIVE> figures`

The forward-looking test runs apart from these steps, on CPU:

1. Run `06_lake_area_multilake`, then `07_catchment_drivers_multilake`, with `EE_PROJECT` set to your own Google Cloud project registered for Earth Engine.
2. Copy `data/frozen_model.json` into the folder `IceWatch_multilake`, which notebook 06 makes in `DRIVE`, and run `50_precursor_multilake` with `MODE = 'frozen test'`. The development runs also need the output of `40_fusionflow`.
3. For the SWOT levels, run `08_swot_lake_levels` with a free NASA Earthdata account, or only `python scripts/make_swot_figure.py data/swot figures`.

Requirements are listed in `requirements.txt`; Colab provides most of them.

## Citation

```bibtex
@article{fatima2026icewatch,
  author  = {Fatima, Zuha and Sohaib, Muhammad Anser and Talha, Muhammad and
             Kanwal, Ayesha and Sultana, Sidra and Perwaiz, Nazia},
  title   = {{IceWatch}: a multimodal deep-learning framework for monitoring glacial
             lake outburst floods, evaluated at {Shisper} {Glacier}, {Karakoram}},
  journal = {Natural Hazards and Earth System Sciences},
  note    = {Under review},
  year    = {2026}
}

@inproceedings{fatima2025glofnet,
  author    = {Fatima, Zuha and Sohaib, Muhammad Anser and Talha, Muhammad and
               Sultana, Sidra and Kanwal, Ayesha and Perwaiz, Nazia},
  title     = {{GLOFNet}: a multimodal dataset for {GLOF} monitoring and prediction},
  booktitle = {Proc. Int. Conf. on Digital Futures and Transformative Technologies (ICoDT2)},
  pages     = {1--8},
  doi       = {10.1109/ICoDT269104.2025.11360730},
  year      = {2025}
}
```

## References

- Lovell, H. and Muhammad, S.: Multiple phases of ice-dammed lake formation and drainage associated with a surge of Shisper Glacier, western Karakoram, J. Glaciol., 71, e10, https://doi.org/10.1017/jog.2024.80, 2025.
- Lützow, N., Veh, G. and Korup, O.: A global database of historic glacier lake outburst floods, Earth Syst. Sci. Data, 15, 2983-3000, https://doi.org/10.5194/essd-15-2983-2023, 2023.
- Gardner, A. S. et al.: MEaSUREs ITS_LIVE Regional Glacier and Ice Sheet Surface Velocities, Version 2, NASA NSIDC DAAC, https://doi.org/10.5067/JQ6337239C96, 2025.
- Wan, Z., Hook, S. and Hulley, G.: MODIS/Terra Land Surface Temperature/Emissivity Daily L3 Global 1km SIN Grid V061, NASA LP DAAC, https://doi.org/10.5067/MODIS/MOD11A1.061, 2021.
- Muñoz-Sabater, J. et al.: ERA5-Land: a state-of-the-art global reanalysis dataset for land applications, Earth Syst. Sci. Data, 13, 4349-4383, https://doi.org/10.5194/essd-13-4349-2021, 2021.
- Hall, D. K. and Riggs, G. A.: MODIS/Terra Snow Cover Daily L3 Global 500m SIN Grid, Version 61, NASA NSIDC DAAC, https://doi.org/10.5067/MODIS/MOD10A1.061, 2021.
- SWOT: SWOT Level 2 Lake Single-Pass Vector Obs Data Product, Version D, PO.DAAC, https://doi.org/10.5067/SWOT-LAKESP-D, 2025.
- Zhang, T., Wang, W., Wang, X., Liao, Y. and An, B.: Evolution and drainage of ice-dammed lakes in the interior Tibetan Plateau, Sci. China Earth Sci., 69, 552-563, https://doi.org/10.1007/s11430-025-1769-2, 2026.

## Authors

Zuha Fatima, Muhammad Anser Sohaib, Muhammad Talha, Ayesha Kanwal, Sidra Sultana and **Nazia Perwaiz** (corresponding, nazia.perwaiz@seecs.edu.pk)

School of Electrical Engineering and Computer Science (SEECS), National University of Sciences and Technology (NUST), Islamabad, Pakistan

## License

Code: MIT License, see [LICENSE](LICENSE). Sentinel-2 data: European Union, Copernicus programme. ITS_LIVE, MODIS and SWOT products: NASA. ERA5-Land: Copernicus Climate Change Service. Copernicus DEM GLO-30: © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018, provided under COPERNICUS by the European Union and ESA. Cloud Score+: Google, CC BY 4.0. Outburst records: global GLOF database v4.2 (Lützow et al., 2023).
