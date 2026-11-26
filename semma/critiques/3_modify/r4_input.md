## 3. Modify

*SAS EM nodes: Impute, Replacement, Transform Variables, Interactive Grouping, Drop*

The preparation steps live in `semma_prep.py` next to this notebook, so the scoring script in step 6 uses exactly the same code. Every step that learns something from the data (medians for imputation, scaling) is fitted on the **training partition only**.

```python
import urllib.request
if not Path("semma_prep.py").exists():
    urllib.request.urlretrieve(f"{REPO_RAW}/semma/semma_prep.py", "semma_prep.py")
import semma_prep as sp

before = data[["Evaporation", "Rainfall"]].notna().sum()
data["RainToday_raw"] = data["RainToday"]          # the persistence benchmark uses the reading as published, unmasked
data = sp.mark_accumulations(data)
print("Readings set to missing because the day before has no reading (multi-day totals: 1.79x and 2.87x the usual, 2.4):",
      (before - data[["Evaporation", "Rainfall"]].notna().sum()).to_dict())
print(f"Cloud code 9 set to missing: {(data[['Cloud9am', 'Cloud3pm']] == 9).sum().sum()}")
data = sp.add_features(data)
train, valid, test = (data[data["partition"] == p] for p in ["train", "validation", "test"])
print(f"{len(sp.NUMERIC)} numeric inputs after Modify: {len(sp.MEASURED)} measured, {len(sp.WIND)} wind, "
      f"{len(sp.DERIVED)} derived, {len(sp.SEASON)} season; plus Location")
```

Output:
```text
Readings set to missing because the day before has no reading (multi-day totals: 1.79x and 2.87x the usual, 2.4): {'Evaporation': 2902, 'Rainfall': 1505}
Cloud code 9 set to missing: 3
34 numeric inputs after Modify: 17 measured, 11 wind, 4 derived, 2 season; plus Location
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

1. **Drop the variables.** This loses inputs that are among the strongest (sunshine and cloud: a single-input AUC of 0.77–0.80 at recording stations, 2.5) at the 30 stations that record sunshine and the 37 that record cloud.
2. **Drop the stations.** This loses half the country.
3. **Impute and flag.** Fill the gap with a stand-in value, and add a 0/1 column saying that it was filled, so a model can learn that a filled value means less than a measured one.

We use option 3, and 4.6 tests option 1. Whether a station records Sunshine doesn't change the rain rate (22.4% against 22.7%). A flag that *does* carry information would also be legitimate: it describes how today's data was collected, which is known today. Leakage would mean using information from after the prediction is made.

### 3.2 Imputation

**Expected output:** imputed inputs and missing-value indicators.

```python
imputer = sp.StationMedianImputer(sp.NUMERIC).fit(train)
filled = imputer.transform(valid)
print(f"Instruments flagged (a reading missing on at least 1% of training days): {imputer.flagged_}")
print(f"Validation values still missing after imputation: {int(filled[sp.NUMERIC].isna().sum().sum())}")
display(pd.Series({k: 100 * valid[v].isna().any(axis=1).mean() for k, v in imputer.flag_groups_.items()}, name="filled in validation %").round(1).to_frame().T)
print("PressureChange == Pressure3pm - Pressure9am after filling:", np.allclose(filled["PressureChange"], filled["Pressure3pm"] - filled["Pressure9am"]))
```

Output:
```text
Instruments flagged (a reading missing on at least 1% of training days): ['rain', 'evaporation', 'sunshine', 'gust', 'wind9am', 'wind3pm', 'humidity9am', 'humidity3pm', 'pressure', 'cloud', 'temp']
Validation values still missing after imputation: 0
```

Output:
```text
                        rain  evaporation  sunshine  gust  wind9am  wind3pm  humidity9am  humidity3pm  pressure  cloud  temp
filled in validation %   1.6         50.9      53.2   5.3      0.5      2.1          1.3          3.9      11.6   45.3   3.0
```

Output:
```text
PressureChange == Pressure3pm - Pressure9am after filling: True
```

**Imputation** (`StationMedianImputer` in `semma_prep.py`, fitted on training only).

- **How a gap is filled.** Each gap gets the training median for the same station and calendar month, so a Darwin January gap gets a Darwin January value. If the station never records the variable, the gap gets the median of all stations for that month.
- **One "filled" flag per instrument** (11), not per column, because readings from one instrument are missing together. Rainfall and RainToday share one, the two pressures one, the two cloud readings one, and the four temperatures (minimum, maximum, 9 am, 3 pm) one, called "temp". Instruments missing on less than 1% of days would get no flag. At a station that never records a variable, its flag is always 1, so it acts like a station marker. At recording stations it marks real gaps; within stations, only the cloud gap clearly carries a signal (2.4).
- **Derived differences are recomputed after filling**, from the filled readings, so they always agree with them (checked above).
- **Result.** After imputation, nothing is missing in validation.

The boosting models don't need imputation: they handle gaps directly. So they get the raw values (3.6).

### 3.3 Encoding

**Expected output:** encoded wind directions and categorical inputs.

```python
example = pd.DataFrame({"direction": ["N", "NNE", "NE", "E", "NNW", "(calm)"], "angle": [0, 22.5, 45, 90, 337.5, np.nan]})
example["sin"] = np.sin(np.deg2rad(example["angle"])).fillna(0).round(2)
example["cos"] = np.cos(np.deg2rad(example["angle"])).fillna(0).round(2)
display(example)
print("Rain tomorrow by 3 pm wind direction (training), %:")
print((100 * train.groupby("WindDir3pm")["y"].mean()).round(0).reindex(sp.DIRECTIONS).to_dict())
calm_table = {}
for c, spd in sp.WIND_PAIRS.items():
    kind = np.select([train[c].notna(), train[spd] == 0, train[spd].notna()], ["direction recorded", "calm (speed 0)", "missing, speed > 0"], "missing, speed missing")
    calm_table[c] = train.groupby(kind)["y"].agg(days="size", rain_pct=lambda s_: round(100 * s_.mean(), 1)).stack()
pd.DataFrame(calm_table).unstack(level=1).fillna("-")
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
```

Output:
```text
                       WindGustDir          WindDir9am          WindDir3pm         
                              days rain_pct       days rain_pct       days rain_pct
calm (speed 0)                   -        -     6138.0     18.0      838.0     32.6
direction recorded         92045.0     22.2    91665.0     22.8    96958.0     22.4
missing, speed > 0            41.0     53.7       52.0     36.5       52.0     30.8
missing, speed missing      6902.0     25.9     1133.0     24.1     1140.0     24.6
```

**Encoding.**

- **Wind direction becomes an angle**, stored as its sine and cosine. Neighbours stay close: N and NNW are 22.5° apart, not 15 codes apart.
- **No direction → (0, 0)**, the centre of the compass, so no direction is invented. Three cases are told apart, as the table shows:
  - *Calm* (speed 0): a "calm" flag, for the 9 am and 3 pm winds. Gusts are never 0 km/h, so they get no calm flag.
  - *Direction lost although a speed above 0 was measured* (41–52 days per column): a "missing" flag.
  - *Direction and speed both missing* (the instrument wasn't read): no direction flag; the instrument's "filled" flag (3.2) already marks it, and for boosting the missing speed does.
- **Calm means different things by time of day.** Calm mornings (6,138 days) are followed by rain 18.0% of the time, below the 22.8% when a direction is recorded. Calm afternoons (838 days) are followed by rain 32.6% of the time, well above it. So the two calm flags stay separate.
- **The station** becomes one 0/1 column per station for the tree. For logistic regression and the network, Adelaide is the reference and gets no column (48 columns), so the station columns don't duplicate the intercept; an unseen station is then treated like Adelaide by those models. Boosting gets the station as a single category, with its own code for an unseen station.
- **RainToday** becomes 1/0.
- **Cloud** stays a number, in oktas 0–8, with code 9 set to missing.

### 3.4 Transformations

**Expected output:** transformed skewed inputs.

```python
skew = train[NUM_RAW].skew().round(2).rename("skew").to_frame()
# Rule: log(1 + x) for amounts that can't be negative (rain, evaporation, wind speeds, sunshine) when |skew| > 1, after masking.
AMOUNTS = ["Rainfall", "Evaporation", "WindGustSpeed", "WindSpeed9am", "WindSpeed3pm", "Sunshine"]
skew["transform?"] = np.where(skew.index.isin(AMOUNTS) & (skew["skew"].abs() > 1), "log(1 + x)", "no")
display(skew.sort_values("skew", ascending=False).T)
pd.DataFrame({"skew before": train[["Rainfall", "Evaporation"]].skew().values,
              "skew after log(1 + x)": train[["Rainfall_log", "Evaporation_log"]].skew().values,
              "share of zeros %": (100 * (train[["Rainfall", "Evaporation"]] == 0).mean()).values},
             index=["Rainfall", "Evaporation"]).round(2)
```

Output:
```text
              Rainfall Evaporation WindGustSpeed WindSpeed9am WindSpeed3pm Temp3pm MaxTemp Temp9am MinTemp Humidity3pm Pressure3pm Pressure9am Cloud9am Cloud3pm Humidity9am Sunshine
skew             10.13        1.07          0.88         0.76         0.61    0.27    0.25     0.1    0.03        0.02       -0.07       -0.12    -0.17    -0.21       -0.48     -0.5
transform?  log(1 + x)  log(1 + x)            no           no           no      no      no      no      no          no          no          no       no       no          no       no
```

Output:
```text
             skew before  skew after log(1 + x)  share of zeros %
Rainfall           10.13                   2.06             62.88
Evaporation         1.07                  -0.32              0.19
```

**Transformations.** *Skew* measures how lopsided a distribution is; 0 is symmetric. The rule: transform an **amount that can't be negative** (rain, evaporation, wind speed, sunshine) with `log(1 + x)` when its |skew| exceeds 1, after the multi-day totals are removed.

- **Rainfall (10.1) and Evaporation (1.07) qualify.** Rainfall's skew falls to 2.1. The remaining skew comes from the 63% of dry days. The log input plus `RainToday` cover most of it, and trees split on the zeros directly.
- **The wind speeds (0.6–0.9) stay as they are.**

*Standardising* (for logistic regression and the network) rescales each input to mean 0 and standard deviation 1. Trees are unaffected by either step.

### 3.5 Derived features

**Expected output:** physically meaningful derived features.

```python
derived = pd.Series({c: single_auc(train[c], train["y"]) for c in list(sp.DERIVED) + ["Pressure9am", "Pressure3pm", "Humidity9am", "Humidity3pm",
                                                                                         "MinTemp", "MaxTemp", "Temp9am", "Temp3pm"]})
display(derived.round(3).rename("AUC on its own (training)").to_frame().T)
pc = train.groupby(pd.cut(train["PressureChange"], [-30, -4, -2, 0, 2, 30]), observed=True)["y"].agg(days="size", rate="mean")
pc["rain %"] = (100 * pc["rate"]).round(1)
pc["95% range ±"] = (196 * np.sqrt(pc["rate"] * (1 - pc["rate"]) / pc["days"])).round(1)   # optimistic: days aren't independent
print("Rain tomorrow by pressure change, 3 pm minus 9 am (training):")
display(pc[["days", "rain %", "95% range ±"]])
# The unusual pressure change: distance from the station-month's median change, learned inside the pipeline on training only.
unusual = sp.StationMedianImputer(sp.NUMERIC).fit(train).transform(train)["PressureChange_unusual"]
print(f"Unusual pressure change: AUC on its own {single_auc(unusual, train['y']):.3f} (raw pressure change {single_auc(train['PressureChange'], train['y']):.3f})")
(100 * train["y"].groupby(pd.qcut(unusual, 5), observed=True).mean()).round(1).rename("rain tomorrow % by fifth of the unusual change").to_frame().T
```

Output:
```text
                           PressureChange  HumidityChange  TempRange  TempChange  Pressure9am  Pressure3pm  Humidity9am  Humidity3pm  MinTemp  MaxTemp  Temp9am  Temp3pm
AUC on its own (training)           0.581           0.675      0.742       0.728        0.653        0.638        0.686        0.795    0.559    0.613     0.53    0.635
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

Output:
```text
Unusual pressure change: AUC on its own 0.566 (raw pressure change 0.581)
```

Output:
```text
PressureChange_unusual                          (-0.001, 0.3]  (0.3, 0.6]  (0.6, 1.2]  (1.2, 2.05]  (2.05, 27.7]
rain tomorrow % by fifth of the unusual change           19.4        19.1        20.1         22.5          31.5
```

**Derived features**, each with a physical reason, and its AUC on its own (as in 2.5: the chance that a random rainy-tomorrow day scores higher than a random dry one; 0.5 is a coin flip, 1 is perfect; a falling input counts as well as a rising one):

| Feature | Definition | Why it should help | AUC alone |
|---|---|---|---|
| Temperature range | Max − Min | Cloudy, humid days have a small range | 0.74 |
| Temperature change | 3 pm − 9 am | A day that barely warms is overcast | 0.73 |
| Humidity change | 3 pm − 9 am | Humidity that holds up through the day | 0.68 |
| Pressure change | 3 pm − 9 am | Tracks passing weather systems | 0.58 |
| Unusual pressure change | Distance from the station-month's usual change | Captures the U-shape below | 0.57 |
| Season | Sine and cosine of the month | A smooth yearly cycle | — |

The two temperature differences beat every single temperature (0.53–0.64). Afternoon humidity (0.795) remains the strongest input.

**Avoiding exact duplicates in linear models.** Each difference is exactly one reading minus another. For logistic regression and the network, the 9 am parent of each difference is therefore dropped (Humidity9am, Pressure9am, Temp9am, MinTemp). The information is kept, and no column is an exact sum of two others. Trees keep everything.

**Pressure change is U-shaped.** The usual 2–4 hPa fall from 9 am to 3 pm, part of the daily pressure cycle, is the driest case (18.9%). A larger fall (21.4%) is rainier, and a *rise* much rainier (42.6% for more than 2 hPa). That a rise often means a front has just passed is a hypothesis we haven't checked against weather charts. The ± ranges assume independent days, which they aren't, so they are optimistic.

**The unusual pressure change.** A straight-line term would flatten that U-shape. So the linear models also get the *distance* from the station-month's usual change (its median, learned inside the pipeline on training only). The raw change plus this distance give a V-shape with a different slope on each side. The last table shows it works as intended: the rain rate rises from 19% in the most usual fifth of days to 32% in the most unusual fifth. On its own it scores 0.57, close to the raw change (0.58), because the banded single-input score already captures a U-shape. The tree also receives it. Boosting uses the raw change only, since it can form the U-shape itself.

**What should add to persistence.** The afternoon and end-of-day readings, such as humidity, cloud, gusts and the day's changes, should add the most. They are only in the full model (reference). The deployed (morning) model (1.1) tests how much can be done without them.

### 3.6 Final modelling table

**Expected output:** the preprocessing pipeline, fitted on training data only, and a change log.

```python
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler

INPUTS = sp.NUMERIC + ["Location", "month"]

def imputed_inputs(scale=True, numeric=sp.NUMERIC, linear=False):
    """Station-month imputation + flags (+ scaling), and one 0/1 column per station. For linear models the 9 am parent of
    each difference is dropped, so no column is an exact sum of two others."""
    drop = [c for c in sp.LINEAR_DROP if c in numeric] if linear else []
    steps = [("impute", sp.StationMedianImputer(list(numeric), drop=drop))] + ([("scale", StandardScaler())] if scale else [])
    # Linear models: one station (Adelaide, first alphabetically) is the reference and gets no column, so the station
    # columns don't duplicate the intercept. An unseen station is then scored like the reference.
    return ColumnTransformer([("num", Pipeline(steps), list(numeric) + ["Location", "month"]),
                              ("station", OneHotEncoder(handle_unknown="ignore", drop="first" if linear else None), ["Location"])])

def native_inputs(numeric=sp.NUMERIC):
    """For gradient boosting: raw numbers (it handles gaps itself) and the station as one category code."""
    return ColumnTransformer([("num", "passthrough", list(numeric)),
                              ("station", OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1), ["Location"])])

for label, pipe in [("imputed, for the tree", imputed_inputs(scale=False)), ("imputed + scaled, linear-safe (logistic, network)", imputed_inputs(linear=True)),
                    ("native, for boosting", native_inputs())]:
    names = pipe.fit(train[INPUTS]).get_feature_names_out()
    print(f"{label}: {len(names)} columns")
columns = pd.Series([n.split("__", 1)[1] for n in imputed_inputs(linear=True).fit(train[INPUTS]).get_feature_names_out()])
role = np.select([columns.str.endswith("_filled"), columns.str.startswith("Location_"), columns.str.contains("WindGust|WindDir"),
                  columns.isin(list(sp.DERIVED) + ["PressureChange_unusual"]), columns.isin(sp.SEASON)],
                 ["'filled' flag", "station 0/1", "wind (angle / flags)", "derived", "season"], "measured")
with pd.option_context("display.max_colwidth", None):
    display(pd.DataFrame({"column": columns, "role": role}).groupby("role")["column"].agg(
        count="size", columns=lambda c: ", ".join(c) if len(c) < 20 else "one per station except the reference (Adelaide)"))
pd.DataFrame([
    ("Mask multi-day totals (2.4)", "Evaporation; Rainfall and RainToday", "values after a day with no reading", "readings are totals for several days"),
    ("Cloud code 9 -> missing (1.1)", "Cloud9am, Cloud3pm", "3 values", "9 means 'sky obscured', not an amount"),
    ("Replace (3.3, 3.4)", "Rainfall, Evaporation, RainToday, 3 wind directions", "6 -> log / 0-1 / sin-cos + flags", "usable numbers"),
    ("Derive (3.5)", "4 differences + unusual pressure change + season", "7 new", "physical signals"),
    ("Impute + flag (3.2)", "measured inputs; 11 instrument flags", "all gaps", "tree, logistic, network need complete rows"),
    ("Drop for linear models (3.5)", "Humidity9am, Pressure9am, Temp9am, MinTemp", "4", "each is an exact sum of two other columns"),
    ("Station (3.3)", "Location", "49 -> 49 columns (48 for linear) or 1 category", "climates differ"),
], columns=["step", "columns affected", "how many", "reason"]).set_index("step")
```

Output:
```text
imputed, for the tree: 95 columns
```

Output:
```text
imputed + scaled, linear-safe (logistic, network): 90 columns
```

Output:
```text
native, for boosting: 35 columns
```

Output:
```text
                      count                                                                                                                                                                                                         columns
role                                                                                                                                                                                                                                       
'filled' flag            11                               rain_filled, evaporation_filled, sunshine_filled, gust_filled, wind9am_filled, wind3pm_filled, humidity9am_filled, humidity3pm_filled, pressure_filled, cloud_filled, temp_filled
derived                   5                                                                                                                                   PressureChange, HumidityChange, TempRange, TempChange, PressureChange_unusual
measured                 12                                                                MaxTemp, Rainfall_log, Evaporation_log, Sunshine, WindSpeed9am, WindSpeed3pm, Humidity3pm, Pressure3pm, Cloud9am, Cloud3pm, Temp3pm, RainToday01
season                    2                                                                                                                                                                                            month_sin, month_cos
station 0/1              48                                                                                                                                                                 one per station except the reference (Adelaide)
wind (angle / flags)     12  WindGustSpeed, WindGustDir_sin, WindGustDir_cos, WindGustDir_missing, WindDir9am_sin, WindDir9am_cos, WindDir9am_calm, WindDir9am_missing, WindDir3pm_sin, WindDir3pm_cos, WindDir3pm_calm, WindDir3pm_missing
```

Output:
```text
                                                                  columns affected                                        how many                                      reason
step                                                                                                                                                                          
Mask multi-day totals (2.4)                    Evaporation; Rainfall and RainToday              values after a day with no reading        readings are totals for several days
Cloud code 9 -> missing (1.1)                                   Cloud9am, Cloud3pm                                        3 values       9 means 'sky obscured', not an amount
Replace (3.3, 3.4)             Rainfall, Evaporation, RainToday, 3 wind directions                6 -> log / 0-1 / sin-cos + flags                              usable numbers
Derive (3.5)                      4 differences + unusual pressure change + season                                           7 new                            physical signals
Impute + flag (3.2)                           measured inputs; 11 instrument flags                                        all gaps  tree, logistic, network need complete rows
Drop for linear models (3.5)            Humidity9am, Pressure9am, Temp9am, MinTemp                                               4   each is an exact sum of two other columns
Station (3.3)                                                             Location  49 -> 49 columns (48 for linear) or 1 category                             climates differ
```

**Final modelling tables.** There are three versions of the inputs, all inside scikit-learn pipelines, so every learned step is refitted on whatever data a model is trained on:

| Version | Used by | Columns | How they add up |
|---|---|---|---|
| Imputed | Tree | 95 | 34 numeric inputs + 1 unusual pressure change + 11 flags + 49 stations |
| Imputed, scaled, linear-safe | Logistic regression, network | 90 | 95 − 4 dropped 9 am parents − 1 reference station |
| Native | Boosting | 35 | 34 numeric inputs with their gaps left in + the station as one category |

The deployed (morning) model uses the native version restricted to the inputs known by 9 am (1.1).

**Roles after Modify** (the SAS Metadata view, printed in full above) and the **change log** (the last table) list every column and every step. In short:

- **Replaced everywhere:** raw Rainfall, Evaporation, `RainToday` and the compass directions, by their log, 1/0 and angle versions.
- **Masked:** Evaporation (2,902 values), Rainfall and `RainToday` (1,505) after a missing day; cloud code 9 (3).
- **Rejected for linear models only:** Humidity9am, Pressure9am, Temp9am and MinTemp (their differences keep the information).
- **Time ID:** Date. **Target:** `y`.
