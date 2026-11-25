# Data: Rain in Australia

| | |
|---|---|
| File | `weatherAUS.csv` (14.1 MB, MD5 `a65cf8b8719b1a65db4f361eeec18457`) |
| Kaggle | [jsphyg/weather-dataset-rattle-package](https://www.kaggle.com/datasets/jsphyg/weather-dataset-rattle-package) |
| Original source | Daily observations from the Australian Bureau of Meteorology, prepared by Graham Williams as the `weatherAUS` dataset of the [rattle](https://cran.r-project.org/package=rattle) R package |
| Shape | 145,460 daily observations × 23 columns |
| Coverage | 49 weather stations, 2007-11-01 to 2017-06-25. Stations join at different times, the last one in March 2013. |
| Target | `RainTomorrow`: 21.9% Yes, 75.8% No, 2.2% missing. It equals the next day's `RainToday`, which is Yes when `Rainfall` is over 1 mm (checked on all 142,017 consecutive-day pairs). |

**Acknowledgement:** observations are © Commonwealth of Australia, Bureau of Meteorology. The rattle documentation states that the Bureau gave permission to use the data provided it is acknowledged as the source.

The Kaggle file does not include the rattle package's `RISK_MM` column (next-day rainfall), which would leak the target.

The file is stored here unchanged. All cleaning happens in the notebook.
