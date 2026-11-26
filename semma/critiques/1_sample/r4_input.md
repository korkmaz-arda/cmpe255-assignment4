## 1. Sample

*SAS EM nodes: Input Data, Sample, Data Partition*

### 1.1 Input data and variable roles

**Expected output:** data source description, target and input roles.

```python
DATA_PATH = Path("data") / "weatherAUS.csv"
source = DATA_PATH if DATA_PATH.exists() else f"{REPO_RAW}/semma/data/weatherAUS.csv"
df = pd.read_csv(source, parse_dates=["Date"])
print(f"Loaded {source}")
print(f"Rows: {len(df):,}  Columns: {df.shape[1]}")
```

Output:
```text
Loaded data/weatherAUS.csv
Rows: 145,460  Columns: 23
```

```python
print("Dates:", df["Date"].min().date(), "to", df["Date"].max().date())
print("Stations:", df["Location"].nunique())
print("\nRainTomorrow:")
print(df["RainTomorrow"].value_counts(dropna=False, normalize=True).round(3))
```

Output:
```text
Dates: 2007-11-01 to 2017-06-25
Stations: 49

RainTomorrow:
RainTomorrow
No     0.758
Yes    0.219
NaN    0.022
Name: proportion, dtype: float64
```

```python
# Rows per year: stations join at different times, and 2007 and 2017 are partial years
df["Date"].dt.year.value_counts().sort_index()
```

Output:
```text
Date
2007       61
2008     2270
2009    16789
2010    16782
2011    15407
2012    15409
2013    16415
2014    17885
2015    17885
2016    17934
2017     8623
Name: count, dtype: int64
```

```python
import hashlib, io, urllib.request
raw_bytes = DATA_PATH.read_bytes() if DATA_PATH.exists() else urllib.request.urlopen(source).read()
md5 = hashlib.md5(raw_bytes).hexdigest()
print("MD5 of the file read:", md5)
assert md5 == "a65cf8b8719b1a65db4f361eeec18457", "not the documented file"
df = pd.read_csv(io.BytesIO(raw_bytes), parse_dates=["Date"])   # analyse exactly the bytes that were checked

# Is RainTomorrow simply the next day's RainToday at the same station? (It should be.)
s = df.sort_values(["Location", "Date"])
nxt = s.groupby("Location")["RainToday"].shift(-1)
next_day = s.groupby("Location")["Date"].shift(-1) - s["Date"] == pd.Timedelta(days=1)
pairs = next_day & nxt.notna() & s["RainTomorrow"].notna()
print(f"Consecutive-day pairs: {pairs.sum():,}; RainTomorrow equals next day's RainToday in {(s.loc[pairs, 'RainTomorrow'] == nxt[pairs]).mean():.1%}")
print(f"RainToday is 'Yes' exactly when Rainfall > 1 mm: {((df['Rainfall'] > 1) == (df['RainToday'] == 'Yes'))[df['Rainfall'].notna()].mean():.1%}")
print(f"Cloud code 9 (sky obscured, not an amount): {(df[['Cloud9am', 'Cloud3pm']] == 9).sum().to_dict()} -> set to missing in Modify (3.3)")
df.head(3).T
```

Output:
```text
MD5 of the file read: a65cf8b8719b1a65db4f361eeec18457
Consecutive-day pairs: 142,017; RainTomorrow equals next day's RainToday in 100.0%
RainToday is 'Yes' exactly when Rainfall > 1 mm: 100.0%
Cloud code 9 (sky obscured, not an amount): {'Cloud9am': 2, 'Cloud3pm': 1} -> set to missing in Modify (3.3)
```

Output:
```text
                                 0                    1                    2
Date           2008-12-01 00:00:00  2008-12-02 00:00:00  2008-12-03 00:00:00
Location                    Albury               Albury               Albury
MinTemp                       13.4                  7.4                 12.9
MaxTemp                       22.9                 25.1                 25.7
Rainfall                       0.6                  0.0                  0.0
Evaporation                    NaN                  NaN                  NaN
Sunshine                       NaN                  NaN                  NaN
WindGustDir                      W                  WNW                  WSW
WindGustSpeed                 44.0                 44.0                 46.0
WindDir9am                       W                  NNW                    W
WindDir3pm                     WNW                  WSW                  WSW
WindSpeed9am                  20.0                  4.0                 19.0
WindSpeed3pm                  24.0                 22.0                 26.0
Humidity9am                   71.0                 44.0                 38.0
Humidity3pm                   22.0                 25.0                 30.0
Pressure9am                 1007.7               1010.6               1007.6
Pressure3pm                 1007.1               1007.8               1008.7
Cloud9am                       8.0                  NaN                  NaN
Cloud3pm                       NaN                  NaN                  2.0
Temp9am                       16.9                 17.2                 21.0
Temp3pm                       21.8                 24.3                 23.2
RainToday                       No                   No                   No
RainTomorrow                    No                   No                   No
```

```python
# "Known by" follows the Bureau of Meteorology's notes for its Daily Weather Observations.
ROLES = pd.DataFrame([
    ("Date", "time ID", "date", "-", "Identifies the day; sets the time split and the season. Not an input itself."),
    ("Location", "input", "nominal (49)", "always", "Station; climates differ a lot"),
    ("MinTemp", "input", "interval", "9 am today", "Lowest temperature (°C) in the 24 h to 9 am"),
    ("Rainfall, RainToday", "input", "interval / binary", "9 am today", "Rain (mm) in the 24 h to 9 am; RainToday = Rainfall > 1 mm"),
    ("Evaporation", "input", "interval", "9 am today", "Water evaporated from a standard open pan (mm) in the 24 h to 9 am"),
    ("WindDir9am", "input", "nominal (16 points)", "9 am today", "Wind direction at 9 am"),
    ("WindSpeed9am, Humidity9am, Pressure9am, Temp9am", "input", "interval", "9 am today", "The other 9 am readings"),
    ("Cloud9am", "input", "ordinal (0-8 oktas)", "9 am today", "Eighths of the sky covered at 9 am"),
    ("WindDir3pm", "input", "nominal (16 points)", "3 pm today", "Wind direction at 3 pm"),
    ("WindSpeed3pm, Humidity3pm, Pressure3pm, Temp3pm", "input", "interval", "3 pm today", "The other 3 pm readings"),
    ("Cloud3pm", "input", "ordinal (0-8 oktas)", "3 pm today", "Eighths of the sky covered at 3 pm"),
    ("Sunshine, WindGustSpeed", "input", "interval", "midnight tonight", "Hours of bright sunshine; strongest gust (km/h): 24 h to midnight"),
    ("WindGustDir", "input", "nominal (16 points)", "midnight tonight", "Direction of the strongest gust"),
    ("MaxTemp", "input", "interval", "9 am tomorrow", "Highest temperature (°C) in the 24 h from 9 am today"),
    ("RainTomorrow", "target", "binary", "9 am tomorrow", "More than 1 mm in the 24 h from 9 am today to 9 am tomorrow"),
], columns=["variable(s)", "role", "level", "known by", "meaning"]).set_index("variable(s)")
ROLES["in the morning model?"] = np.where(ROLES["known by"].isin(["always", "9 am today"]), "yes", "no")
ROLES.loc["Date", "in the morning model?"] = "season only"; ROLES.loc["RainTomorrow", "in the morning model?"] = "target"
ROLES
```

Output:
```text
                                                    role                level          known by                                                                       meaning in the morning model?
variable(s)                                                                                                                                                                                        
Date                                             time ID                 date                 -  Identifies the day; sets the time split and the season. Not an input itself.           season only
Location                                           input         nominal (49)            always                                                Station; climates differ a lot                   yes
MinTemp                                            input             interval        9 am today                                   Lowest temperature (°C) in the 24 h to 9 am                   yes
Rainfall, RainToday                                input    interval / binary        9 am today                    Rain (mm) in the 24 h to 9 am; RainToday = Rainfall > 1 mm                   yes
Evaporation                                        input             interval        9 am today            Water evaporated from a standard open pan (mm) in the 24 h to 9 am                   yes
WindDir9am                                         input  nominal (16 points)        9 am today                                                        Wind direction at 9 am                   yes
WindSpeed9am, Humidity9am, Pressure9am, Temp9am    input             interval        9 am today                                                       The other 9 am readings                   yes
Cloud9am                                           input  ordinal (0-8 oktas)        9 am today                                            Eighths of the sky covered at 9 am                   yes
WindDir3pm                                         input  nominal (16 points)        3 pm today                                                        Wind direction at 3 pm                    no
WindSpeed3pm, Humidity3pm, Pressure3pm, Temp3pm    input             interval        3 pm today                                                       The other 3 pm readings                    no
Cloud3pm                                           input  ordinal (0-8 oktas)        3 pm today                                            Eighths of the sky covered at 3 pm                    no
Sunshine, WindGustSpeed                            input             interval  midnight tonight             Hours of bright sunshine; strongest gust (km/h): 24 h to midnight                    no
WindGustDir                                        input  nominal (16 points)  midnight tonight                                               Direction of the strongest gust                    no
MaxTemp                                            input             interval     9 am tomorrow                          Highest temperature (°C) in the 24 h from 9 am today                    no
RainTomorrow                                      target               binary     9 am tomorrow                   More than 1 mm in the 24 h from 9 am today to 9 am tomorrow                target
```

**Input data and variable roles.** The data is the Australian Bureau of Meteorology's daily station observations, as packaged in the `weatherAUS` table of the rattle R package. There are 145,460 rows, one per station and day, at 49 stations from November 2007 to June 2017. The MD5 fingerprint of the file actually read, local or downloaded, is checked against `data/README.md`, and the analysis then reads exactly those checked bytes, so a changed file stops the notebook.

**What exactly is predicted, and when each input is known.** `RainTomorrow` is the next day's `RainToday`, which is "Yes" when more than 1 mm fell in the 24 hours to 9 am (checked above). So the target is **more than 1 mm of rain in the 24 hours from 9 am today to 9 am tomorrow**. The "known by" column, from the Bureau's notes for its Daily Weather Observations, shows when each input exists:

- **By 9 am:** the minimum temperature, rainfall and evaporation (all for the 24 hours to 9 am), and the 9 am readings.
- **Inside the target window:** the 3 pm readings (6 hours in); sunshine and the strongest gust, which cover the 24 hours to midnight (15 hours in); and the maximum temperature, which covers the 24 hours *from* 9 am, so it is only complete at 9 am tomorrow, when the window is over.

So a model using *all* inputs can only run once the window it predicts has ended. It describes the day rather than forecasting it. We therefore build two models:

- **The deployed (morning) model** uses only inputs known by 9 am (the last column of the table). It is a true forecast of the whole window, and it is the one deployed (step 6).
- **The full model (reference)** uses every input. The gap between the two measures how much hindsight is worth, not skill a forecaster could achieve.

**Roles** (SAS Enterprise Miner's Input Data node):

- **Time ID:** `Date`. It sets the time split and gives the season, but is never an input itself.
- **Target:** `RainTomorrow`.
- **Inputs:** everything else. `RainToday` is exactly "Rainfall > 1 mm", a known redundant pair, and it is kept because it *is* the persistence rule.
- **Levels** (one per variable in the table): *interval* means a number where differences matter, *nominal* means categories with no order (the 16 compass points, the 49 stations), and *ordinal* means ordered categories. Cloud is ordinal in oktas, eighths of the sky (0–8); the code 9 means "sky obscured", occurs 3 times, and is set to missing in Modify.
- **No leak:** the file has no next-day measurement such as rattle's `RISK_MM`.

**Who would use this and how.** Anyone deciding in the morning about the next 24 hours: irrigation, an outdoor event, a building site. They need a probability, plus a yes/no warning at a cutoff that suits their cost of a missed rain against a false alarm (5.1). The bar to beat is **"rain tomorrow if it rained today"** (persistence), which also uses only what is known by 9 am.

### 1.2 Sampling design

**Expected output:** how rows are sampled and why, the handling of rows without a target, and representativeness.

```python
s = df.sort_values(["Location", "Date"])
nxt_date = s.groupby("Location")["Date"].shift(-1)
no_target = s["RainTomorrow"].isna()
cause = pd.Series(np.select([nxt_date.isna(), nxt_date - s["Date"] != pd.Timedelta(days=1)],
                            ["last day of the station's record", "next date missing"], "next day's rain reading missing"), index=s.index)
print(f"Rows without a target: {no_target.sum():,} ({no_target.mean():.1%}). Why:", cause[no_target].value_counts().to_dict())
print("Share of each year's rows without a target (%):", (100 * no_target.groupby(s["Date"].dt.year).mean()).round(1).to_dict())
by_station = no_target.groupby(s["Location"]).mean()
print(f"By station: {100 * by_station.min():.1f}% to {100 * by_station.max():.1f}% ({by_station.idxmax()})")
mel = s[(s["Location"] == "Melbourne") & (s["Date"].dt.year == 2015)]
print("Melbourne 2015, rows without a target by month:", mel["RainTomorrow"].isna().groupby(mel["Date"].dt.month).sum().to_dict())
after_missing = s.groupby("Location")["Rainfall"].shift(1).isna() & s["RainToday"].notna()
print(f"RainToday = Yes on {100 * s.loc[after_missing, 'RainToday'].eq('Yes').mean():.1f}% of days that follow a missing rain reading, "
      f"against {100 * s['RainToday'].dropna().eq('Yes').mean():.1f}% overall (possible multi-day totals: checked in Explore, 2.4)")
data = df[df["RainTomorrow"].notna()].copy()
data["y"] = (data["RainTomorrow"] == "Yes").astype(int)
print(f"Modelling rows: {len(data):,}; rain-tomorrow rate {data['y'].mean():.1%}")

coverage = data.pivot_table(index="Location", columns=data["Date"].dt.year, values="y", aggfunc="size", fill_value=0)
print(f"Stations with data in every year 2009-2016: {(coverage.loc[:, 2009:2016] > 0).all(axis=1).sum()} of {len(coverage)}")
print("Year in which each station's data starts:", coverage.apply(lambda r: r[r > 0].index.min(), axis=1).value_counts().sort_index().to_dict())
```

Output:
```text
Rows without a target: 3,267 (2.2%). Why: {"next day's rain reading missing": 3251, "last day of the station's record": 8, 'next date missing': 8}
Share of each year's rows without a target (%): {2007: 0.0, 2008: 1.1, 2009: 1.2, 2010: 2.2, 2011: 1.8, 2012: 2.4, 2013: 1.9, 2014: 2.7, 2015: 3.7, 2016: 2.4, 2017: 1.8}
By station: 0.0% to 23.7% (Melbourne)
Melbourne 2015, rows without a target by month: {1: 26, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
RainToday = Yes on 47.1% of days that follow a missing rain reading, against 22.4% overall (possible multi-day totals: checked in Explore, 2.4)
Modelling rows: 142,193; rain-tomorrow rate 22.4%
Stations with data in every year 2009-2016: 46 of 49
Year in which each station's data starts: {2007: 1, 2008: 22, 2009: 23, 2013: 3}
```

**Sampling design.**

- **Rows without a target.** 3,267 rows (2.2%) have none. Almost all (3,251) have a next day on record but no rain reading for it; only 16 are the last day of a record or come before a missing date.
- **Where they fall.** The share varies by year (1.1% to 3.7%, highest in 2015, the validation year) and by station (0% to 24%). Melbourne is the extreme: its target is missing on 26–31 days of *every* month of 2015, so it has almost no validation year (1.3, 5.3).
- **A warning for Explore.** On the day after a missing rain reading, `RainToday` is "Yes" 47.1% of the time, against 22.4% overall. That suggests the reading after a gap is often a total for several days. Explore (2.4) checks this and Modify masks such readings.
- **No down-sampling or over-sampling.** Rain tomorrow happens on 22.4% of days. That is not rare, and re-balancing would distort the probabilities that users need. SAS's Sample node is set to use *all* rows, since 142,193 rows is small enough to model in full.
- **Representativeness.** 46 of the 49 stations report in every year from 2009 to 2016. Three join in 2013, and most start in 2008–2009. So the partition below is by time, and each partition is checked for stations, rain rate, season and station mix.

### 1.3 Data partition

**Expected output:** training, validation and test partitions that avoid leakage between neighbouring days, and a check that each is representative.

```python
from sklearn.metrics import roc_auc_score
VALID_START, TEST_START = pd.Timestamp("2015-01-01"), pd.Timestamp("2016-01-01")
data["partition"] = np.select([data["Date"] < VALID_START, data["Date"] < TEST_START], ["train", "validation"], "test")
train, valid, test = (data[data["partition"] == p] for p in ["train", "validation", "test"])

check = data.groupby("partition").agg(rows=("y", "size"), first_day=("Date", "min"), last_day=("Date", "max"),
                                       stations=("Location", "nunique"), rain_rate=("y", "mean"))
check["rain_rate"] = (100 * check["rain_rate"]).round(1)
check["share of rows %"] = (100 * check["rows"] / len(data)).round(1)
display(check.loc[["train", "validation", "test"]])

season = data["Date"].dt.month.map({12: "summer", 1: "summer", 2: "summer", 3: "autumn", 4: "autumn", 5: "autumn",
                                     6: "winter", 7: "winter", 8: "winter", 9: "spring", 10: "spring", 11: "spring"})
display((100 * data.groupby(["partition", season])["y"].mean()).round(1).unstack().loc[["train", "validation", "test"],
                                                                                       ["summer", "autumn", "winter", "spring"]])
# Station mix: each station's share of rows in a partition divided by its share in training (1 = same weight).
share = data.groupby(["partition", "Location"]).size().groupby(level=0).apply(lambda s_: s_ / s_.sum()).droplevel(0).unstack(0)
ratio = pd.DataFrame({"validation / training": share["validation"] / share["train"], "test / training": share["test"] / share["train"]})
print("The 5 stations whose weight changes most (ratio of shares; criterion: outside 0.5-2 is a real reweighting):")
display(ratio.loc[np.log(ratio).abs().max(axis=1).sort_values(ascending=False).index[:5]].round(2))
for col in ratio:
    print(f"{col}: outside 0.5-2 -> {list(ratio.index[(ratio[col] < 0.5) | (ratio[col] > 2)])}")
```

Output:
```text
             rows  first_day   last_day  stations  rain_rate  share of rows %
partition                                                                    
train       98988 2007-11-01 2014-12-31        49       22.5             69.6
validation  17231 2015-01-01 2015-12-31        49       21.2             12.1
test        25974 2016-01-01 2017-06-25        49       22.9             18.3
```

Output:
```text
Date        summer  autumn  winter  spring
partition                                 
train         20.3    21.9    26.2    21.4
validation    20.6    22.4    24.1    17.5
test          20.1    21.5    27.4    24.2
```

Output:
```text
The 5 stations whose weight changes most (ratio of shares; criterion: outside 0.5-2 is a real reweighting):
```

Output:
```text
           validation / training  test / training
Location                                         
Melbourne                   0.01             0.80
Uluru                       3.32             3.24
Nhil                        3.15             3.11
Katherine                   3.12             3.04
Canberra                    0.82             0.82
```

Output:
```text
validation / training: outside 0.5-2 -> ['Katherine', 'Melbourne', 'Nhil', 'Uluru']
test / training: outside 0.5-2 -> ['Katherine', 'Nhil', 'Uluru']
```

```python
# The bar to beat: persistence ("rain tomorrow if it rained today"; a missing RainToday counts as dry), on every partition.
def persistence_row(d):
    warn, rain = (d["RainToday"] == "Yes").to_numpy(), (d["y"] == 1).to_numpy()
    return {"accuracy %": 100 * np.mean(warn == rain), "rainy days caught %": 100 * warn[rain].mean(),
            "dry days falsely flagged %": 100 * warn[~rain].mean(), "AUC (one ROC point)": roc_auc_score(rain, warn),
            "'always dry' accuracy %": 100 * (1 - rain.mean()), "RainToday missing %": 100 * d["RainToday"].isna().mean()}
pd.DataFrame({name: persistence_row(d) for name, d in [("train", train), ("validation", valid), ("test", test)]}).T.round(3)
```

Output:
```text
            accuracy %  rainy days caught %  dry days falsely flagged %  AUC (one ROC point)  'always dry' accuracy %  RainToday missing %
train           76.089               46.224                      15.235                0.655                   77.489                1.010
validation      77.192               45.532                      14.305                0.656                   78.829                0.824
test            74.825               44.332                      16.122                0.641                   77.108                1.016
```

**Data partition.**

| Partition | Period | Share of rows |
|---|---|---|
| Training | Nov 2007 – Dec 2014 | 70% |
| Validation | 2015 | 12% |
| Test | Jan 2016 – Jun 2017 | 18% |

**Why by time and not at random?** Neighbouring days at a station are alike, and so are nearby stations on the same day. A random split would put near-copies of the same weather on both sides and flatter every model. A time split asks the real question: does a model built on the past work on later years?

**The boundary.** The last training day's target (rain to 9 am on 1 January 2015) is the first validation day's `RainToday`. That is an *input* on the validation side, known that morning, so no validation answer leaks into training.

**Representativeness check.**

- **Stations, rain and season.** All 49 stations appear in every partition. The rain rate is similar (22.5%, 21.2%, 22.9%), and every season is present.
- **Station mix.** The ratio table divides each station's share of rows in a partition by its share in training (1 = the same weight). We call a ratio outside 0.5–2 a real reweighting. Four stations cross it. Melbourne is almost absent from validation (0.01). Uluru, Nhil and Katherine weigh about 3 times more in validation and test, because they joined only in 2013 and so have few training years. Tuning on 2015 therefore says almost nothing about Melbourne, and slightly over-weights those three inland stations. The other 45 stations are within 0.5–2.
- **An unusual validation year.** 2015 had a dry spring (17.5% against 21–24% in the other partitions). The Bureau's Annual Climate Statement 2015 describes a strong El Niño that year, which typically brings dry springs to eastern Australia. So tuning rests on one somewhat atypical year, and 5.4 checks the test period year by year.

**The bar to beat, on every partition** (second table). Persistence is a yes/no rule, so on a ROC curve it is a single point:

- It catches 44–46% of rainy days and raises a false alarm on 14–16% of dry days, worth an AUC of 0.64–0.66. A model beats it if it catches more rain at the same false-alarm rate.
- **It is less accurate than saying "dry" every day** in all three partitions (for example 76.1% against 77.5% in training), even though it catches almost half the rain. Accuracy alone is a poor yardstick here, which is why SEMMA's ranking measures are used: ROC/AUC, Gini, KS and lift, all of which ask how well rainy days are ranked above dry ones.
- `RainToday` is missing on about 1% of days; persistence counts those as "no rain".
