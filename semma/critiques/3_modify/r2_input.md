## 3. Modify

*SAS EM nodes: Impute, Replacement, Transform Variables, Interactive Grouping, Drop*

The preparation steps live in `semma_prep.py` next to this notebook, so the scoring script in step 6 uses exactly the same code. Every step that learns something from the data (medians for imputation, scaling) is fitted on the **training partition only**.

```python
import urllib.request
if not Path("semma_prep.py").exists():
    urllib.request.urlretrieve(f"{REPO_RAW}/semma/semma_prep.py", "semma_prep.py")
import semma_prep as sp

before = data["Evaporation"].notna().sum()
data = sp.mark_accumulations(data)
print(f"Evaporation readings set to missing because they follow a missing day (likely multi-day totals): {before - data['Evaporation'].notna().sum():,}")
data = sp.add_features(data)
train, valid, test = (data[data["partition"] == p] for p in ["train", "validation", "test"])
print(f"{len(sp.NUMERIC)} numeric inputs after Modify: {len(sp.MEASURED)} measured, {len(sp.WIND)} wind, "
      f"{len(sp.DERIVED)} derived, {len(sp.SEASON)} season; plus Location")
```

Output:
```text
Evaporation readings set to missing because they follow a missing day (likely multi-day totals): 2,902
35 numeric inputs after Modify: 17 measured, 12 wind, 4 derived, 2 season; plus Location
```

### 3.1 Variables some stations never record

**Expected output:** a treatment for variables a station never records.

```python
never_pairs = (miss_station[["Sunshine", "Evaporation", "Cloud9am", "Cloud3pm", "Pressure9am", "Pressure3pm", "WindGustDir"]] >= 0.99)
print("Stations that never record each variable (training):", never_pairs.sum().to_dict())
print("Stations missing at least one of them:", int(never_pairs.any(axis=1).sum()))
records_sun = ~never_pairs["Sunshine"]
print("Rain-tomorrow rate, stations recording Sunshine vs not:",
      (100 * train.groupby(train["Location"].map(records_sun))["y"].mean()).round(1).rename({True: "records", False: "never records"}).to_dict())
```

Output:
```text
Stations that never record each variable (training): {'Sunshine': 19, 'Evaporation': 16, 'Cloud9am': 12, 'Cloud3pm': 12, 'Pressure9am': 4, 'Pressure3pm': 4, 'WindGustDir': 2}
Stations missing at least one of them: 23
Rain-tomorrow rate, stations recording Sunshine vs not: {'never records': 22.7, 'records': 22.4}
```

**Variables a station never records.** 23 of the 49 stations never record at least one of Sunshine, Evaporation, Cloud, Pressure or gust direction. Three treatments are possible:

1. **Drop the variables.** This loses inputs that are among the strongest (sunshine and cloud: 0.77–0.80 where recorded, 2.5) at the 30 stations that record sunshine and the 37 that record cloud.
2. **Drop the stations.** This loses half the country.
3. **Impute and flag.** Fill the gap with a stand-in value, and add a 0/1 column saying that it was filled, so a model can learn that a filled value means less than a measured one.

We use option 3, and 4.6 tests option 1. Whether a station records Sunshine doesn't change the rain rate (22.4% against 22.7%). A flag that *does* carry information would also be legitimate: it describes how today's data was collected, which is known today. Leakage would mean using information from after the prediction is made.

### 3.2 Imputation

**Expected output:** imputed inputs and missing-value indicators.

```python
imputer = sp.StationMedianImputer(sp.NUMERIC).fit(train)
filled = imputer.transform(valid)
print(f"Source variables flagged (missing on at least 1% of training days): {imputer.flagged_}")
print(f"Validation values still missing after imputation: {int(filled[sp.NUMERIC].isna().sum().sum())}")
display(valid[imputer.flagged_].isna().mean().mul(100).round(1).rename("filled in validation %").to_frame().T)
print("PressureChange == Pressure3pm - Pressure9am after filling:", np.allclose(filled["PressureChange"], filled["Pressure3pm"] - filled["Pressure9am"]))
```

Output:
```text
Source variables flagged (missing on at least 1% of training days): ['Rainfall_log', 'Evaporation_log', 'Sunshine', 'WindGustSpeed', 'WindSpeed9am', 'WindSpeed3pm', 'Humidity9am', 'Humidity3pm', 'Pressure9am', 'Pressure3pm', 'Cloud9am', 'Cloud3pm', 'RainToday01']
Validation values still missing after imputation: 0
```

Output:
```text
                        Rainfall_log  Evaporation_log  Sunshine  WindGustSpeed  WindSpeed9am  WindSpeed3pm  Humidity9am  Humidity3pm  Pressure9am  Pressure3pm  Cloud9am  Cloud3pm  RainToday01
filled in validation %           0.8             50.9      53.2            5.3           0.5           2.1          1.3          3.9         11.5         11.5      38.3      40.7          0.8
```

Output:
```text
PressureChange == Pressure3pm - Pressure9am after filling: True
```

**Imputation** (`StationMedianImputer` in `semma_prep.py`, fitted on training only).

- **How a gap is filled.** Each gap gets the training median for the same station and calendar month, so a Darwin January gap gets a Darwin January value. If the station never records the variable, the gap gets the median of all stations for that month.
- **Flags: one per source variable** missing on at least 1% of training days. That is 13 flags; rarer gaps don't get one. The wind directions don't need flags here, because 3.3 codes them.
- **Derived differences are recomputed.** Pressure change, humidity change and the temperature differences are calculated *after* filling, from the filled readings, so they always agree with them (checked above).
- **Result.** After imputation, nothing is missing in validation. About half of validation's Sunshine and Evaporation values and 40% of its Cloud values are filled.

The boosting model doesn't need imputation: it handles gaps directly, learning which way to send them. So it gets the raw values (3.6).

### 3.3 Encoding

**Expected output:** encoded wind directions and categorical inputs.

```python
example = pd.DataFrame({"direction": ["N", "NNE", "NE", "E", "NNW", "(calm)"], "angle": [0, 22.5, 45, 90, 337.5, np.nan]})
example["sin"] = np.sin(np.deg2rad(example["angle"])).fillna(0).round(2)
example["cos"] = np.cos(np.deg2rad(example["angle"])).fillna(0).round(2)
display(example)
print("Rain tomorrow by 3 pm wind direction (training), %:")
print((100 * train.groupby("WindDir3pm")["y"].mean()).round(0).reindex(sp.DIRECTIONS).to_dict())
print(f"Calm at 9 am: {train['WindDir9am_calm'].mean():.1%} of days, rain tomorrow {100 * train.loc[train['WindDir9am_calm'] == 1, 'y'].mean():.1f}%")
```

Output:
```text
  direction  angle   sin   cos
0         N    0.0  0.00  1.00
1       NNE   22.5  0.38  0.92
2        NE   45.0  0.71  0.71
3         E   90.0  1.00  0.00
4       NNW  337.5 -0.38  0.92
5    (calm)    NaN  0.00  0.00
```

Output:
```text
Rain tomorrow by 3 pm wind direction (training), %:
{'N': 27.0, 'NNE': 24.0, 'NE': 19.0, 'ENE': 18.0, 'E': 18.0, 'ESE': 17.0, 'SE': 19.0, 'SSE': 19.0, 'S': 22.0, 'SSW': 22.0, 'SW': 20.0, 'WSW': 23.0, 'W': 25.0, 'WNW': 27.0, 'NW': 29.0, 'NNW': 29.0}
Calm at 9 am: 6.2% of days, rain tomorrow 18.0%
```

**Encoding.**

- **Wind direction becomes an angle**, stored as its sine and cosine. Neighbours stay close: N and NNW are 22.5° apart, not 15 codes apart, as plain codes 0–15 would make them.
- **Calm and unknown directions.** A *calm* day (no direction because there is no wind) gets sine = cosine = 0, the centre of the compass, plus a "calm" flag. A direction that simply wasn't recorded also gets 0, 0, plus a separate "missing" flag. This avoids a fake median direction.
- **The data supports this.** The rain rate changes smoothly around the compass: highest from the north-west (27–29%), lowest from the east (17–18%). Calm mornings (6% of days) are followed by rain 18% of the time.
- **The station** becomes 49 0/1 columns for logistic regression, the tree and the network, and a single category for boosting.
- **RainToday** becomes 1/0.
- **Cloud** stays a number, because its order matters. The code 9 is set to missing.

### 3.4 Transformations

**Expected output:** transformed skewed inputs.

```python
skew = train[NUM_RAW].skew().round(2).rename("skew").to_frame()
skew["transform?"] = np.where(skew["skew"].abs() > 2, "log(1 + x)", "no")
display(skew.sort_values("skew", ascending=False).T)
pd.DataFrame({"skew before": train[["Rainfall", "Evaporation"]].skew().values,
              "skew after log(1 + x)": train[["Rainfall_log", "Evaporation_log"]].skew().values,
              "share of zeros %": (100 * (train[["Rainfall", "Evaporation"]] == 0).mean()).values},
             index=["Rainfall", "Evaporation"]).round(2)
```

Output:
```text
              Rainfall Evaporation WindGustSpeed WindSpeed9am WindSpeed3pm Temp3pm MaxTemp Temp9am MinTemp Humidity3pm Pressure3pm Pressure9am Cloud9am Cloud3pm Humidity9am Sunshine
skew             10.02        1.07          0.88         0.76         0.61    0.27    0.25     0.1    0.03        0.02       -0.07       -0.12    -0.17    -0.21       -0.48     -0.5
transform?  log(1 + x)          no            no           no           no      no      no      no      no          no          no          no       no       no          no       no
```

Output:
```text
             skew before  skew after log(1 + x)  share of zeros %
Rainfall           10.02                   2.04             63.31
Evaporation         1.07                  -0.32              0.19
```

**Transformations.** *Skew* measures how lopsided a distribution is; 0 is symmetric, and above about 2 a few extreme values dominate. The rule is to transform any input with |skew| > 2. Only **Rainfall** qualifies (10.0), and `log(1 + x)` brings it to 2.0. Adding 1 keeps zero-rain days at 0. The remaining skew comes from the 63% of days with no rain at all, a split that `RainToday` already captures, so no further transformation is needed. Evaporation, now 1.1 after the multi-day totals are removed, is log-transformed too, for consistency with rainfall. Wind speeds (0.6–0.9) are left alone. *Standardising* (used for logistic regression and the network) rescales each input to mean 0 and standard deviation 1. Trees are unaffected by either step.

### 3.5 Derived features

**Expected output:** physically meaningful derived features.

```python
derived = pd.Series({c: single_auc(train[c], train["y"]) for c in list(sp.DERIVED) + ["Pressure9am", "Pressure3pm", "Humidity9am", "Humidity3pm",
                                                                                         "MinTemp", "MaxTemp", "Temp9am", "Temp3pm"]})
display(derived.round(3).rename("AUC on its own (training)").to_frame().T)
pc = train.groupby(pd.cut(train["PressureChange"], [-30, -4, -2, 0, 2, 30]), observed=True)["y"].agg(days="size", rate="mean")
pc["rain %"] = (100 * pc["rate"]).round(1)
pc["95% range ±"] = (196 * np.sqrt(pc["rate"] * (1 - pc["rate"]) / pc["days"])).round(1)
print("Rain tomorrow by pressure change, 3 pm minus 9 am (training):")
pc[["days", "rain %", "95% range ±"]]
```

Output:
```text
                           PressureChange  HumidityChange  TempRange  TempChange  Pressure9am  Pressure3pm  Humidity9am  Humidity3pm  MinTemp  MaxTemp  Temp9am  Temp3pm
AUC on its own (training)           0.576           0.673      0.741       0.726        0.649        0.634        0.685        0.794    0.553    0.607    0.523     0.63
```

Output:
```text
Rain tomorrow by pressure change, 3 pm minus 9 am (training):
```

Output:
```text
                 days  rain %  95% range ±
PressureChange                            
(-30, -4]       17175    21.4          0.6
(-4, -2]        39910    18.9          0.4
(-2, 0]         22841    25.1          0.6
(0, 2]           7274    31.2          1.1
(2, 30]          2276    42.6          2.0
```

**Derived features**, each with a physical reason, and its AUC on its own:

| Feature | Definition | Why it should help | AUC alone |
|---|---|---|---|
| Temperature range | Max − Min | Cloudy, humid days have a small range | 0.74 |
| Temperature change | 3 pm − 9 am | A day that barely warms is overcast | 0.73 |
| Humidity change | 3 pm − 9 am | Humidity that holds up through the day | 0.67 |
| Pressure change | 3 pm − 9 am | Tracks passing weather systems | 0.58 |
| Season | Sine and cosine of the month | A smooth yearly cycle (December next to January) | — |

The two temperature differences beat every single temperature (0.52–0.63). Afternoon humidity (0.79) remains the strongest input, and humidity change is weaker than either humidity reading alone. It is kept only because it adds information *combined* with them, which the logistic model confirms (4.2).

**Pressure change.** The table now has counts and 95% ranges. Rain is most likely after pressure **rose** during the day: 42.6% ± 2.0 on the 2,276 days with a rise of more than 2 hPa. Pressure normally falls from 9 am to 3 pm, part of a daily cycle known as the atmospheric tide. So an afternoon rise *may* mean a front or trough has just passed. That is a hypothesis we have not checked against weather charts. Sharp falls (21.4%) are not rainier than small ones, which this simple story doesn't explain.

**What should add to persistence.** Persistence uses only `RainToday`. The inputs expected to add the most are those describing the *afternoon*: humidity, cloud, gusts, and the temperature and pressure changes. 4.6 measures this with the morning model.

### 3.6 Final modelling table

**Expected output:** the preprocessing pipeline, fitted on training data only, and a change log.

```python
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler

INPUTS = sp.NUMERIC + ["Location", "month"]

def imputed_inputs(scale=True, numeric=sp.NUMERIC):
    """Station-month imputation + flags (+ scaling), and one 0/1 column per station."""
    steps = [("impute", sp.StationMedianImputer(list(numeric)))] + ([("scale", StandardScaler())] if scale else [])
    return ColumnTransformer([("num", Pipeline(steps), list(numeric) + ["Location", "month"]),
                              ("station", OneHotEncoder(handle_unknown="ignore"), ["Location"])])

X_shape = imputed_inputs().fit(train[INPUTS]).transform(valid[INPUTS]).shape
print(f"Imputed table: {X_shape[1]} columns = {len(sp.NUMERIC)} inputs + {len(imputer.flagged_)} 'filled' flags + "
      f"{data['Location'].nunique()} station columns. Training rows: {len(train):,}, validation: {len(valid):,}")
```

Output:
```text
Imputed table: 97 columns = 35 inputs + 13 'filled' flags + 49 station columns. Training rows: 98,988, validation: 17,231
```

**Final modelling table.** There are two versions of the inputs, both inside scikit-learn pipelines, so every learned step is refitted on whatever data a model is trained on:

- **Imputed version** (logistic regression, tree, network): 97 columns = 35 inputs + 13 "filled" flags + 49 station columns, standardised for logistic regression and the network.
- **Native version** (boosting): the 35 inputs with their gaps left in, plus the station as one category.

**Change log and roles** (the SAS Metadata view):

| Column(s) | Role after Modify | Change |
|---|---|---|
| RainTomorrow | target (`y`) | Rows without it dropped (3,267) |
| Date | time ID | Used for the split and the season cycle (`month_sin`, `month_cos`); not an input |
| Location | input | 0/1 columns, or one category for boosting |
| Rainfall, Evaporation | replaced | By `Rainfall_log`, `Evaporation_log`; Evaporation after a missing day set to missing first |
| RainToday | replaced | By `RainToday01` (1/0) |
| WindGustDir, WindDir9am, WindDir3pm | replaced | By sine, cosine, calm flag and missing flag for each |
| Cloud9am, Cloud3pm | input | Code 9 set to missing |
| Other measured inputs | input | Gaps filled (station-month median), with flags |
| PressureChange, HumidityChange, TempRange, TempChange | derived input | Computed from the filled readings |
| — | rejected | Nothing rejected outright |
