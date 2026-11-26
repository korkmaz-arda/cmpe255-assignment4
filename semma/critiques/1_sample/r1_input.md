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
df.head()
```

Output:
```text
        Date Location  MinTemp  MaxTemp  Rainfall  Evaporation  Sunshine WindGustDir  WindGustSpeed WindDir9am WindDir3pm  WindSpeed9am  WindSpeed3pm  Humidity9am  Humidity3pm  Pressure9am  Pressure3pm  Cloud9am  Cloud3pm  Temp9am  Temp3pm  \
0 2008-12-01   Albury     13.4     22.9       0.6          NaN       NaN           W           44.0          W        WNW          20.0          24.0         71.0         22.0       1007.7       1007.1       8.0       NaN     16.9     21.8   
1 2008-12-02   Albury      7.4     25.1       0.0          NaN       NaN         WNW           44.0        NNW        WSW           4.0          22.0         44.0         25.0       1010.6       1007.8       NaN       NaN     17.2     24.3   
2 2008-12-03   Albury     12.9     25.7       0.0          NaN       NaN         WSW           46.0          W        WSW          19.0          26.0         38.0         30.0       1007.6       1008.7       NaN       2.0     21.0     23.2   
3 2008-12-04   Albury      9.2     28.0       0.0          NaN       NaN          NE           24.0         SE          E          11.0           9.0         45.0         16.0       1017.6       1012.8       NaN       NaN     18.1     26.5   
4 2008-12-05   Albury     17.5     32.3       1.0          NaN       NaN           W           41.0        ENE         NW           7.0          20.0         82.0         33.0       1010.8       1006.0       7.0       8.0     17.8     29.7   

  RainToday RainTomorrow  
0        No           No  
1        No           No  
2        No           No  
3        No           No  
4        No           No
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
# Is RainTomorrow simply the next day's RainToday at the same station? (It should be.)
s = df.sort_values(["Location", "Date"])
nxt = s.groupby("Location")["RainToday"].shift(-1)
next_day = s.groupby("Location")["Date"].shift(-1) - s["Date"] == pd.Timedelta(days=1)
pairs = next_day & nxt.notna() & s["RainTomorrow"].notna()
print(f"Consecutive-day pairs: {pairs.sum():,}; RainTomorrow equals next day's RainToday in {(s.loc[pairs, 'RainTomorrow'] == nxt[pairs]).mean():.1%}")
print(f"RainToday is 'Yes' exactly when Rainfall > 1 mm: {((df['Rainfall'] > 1) == (df['RainToday'] == 'Yes'))[df['Rainfall'].notna()].mean():.1%}")
```

Output:
```text
Consecutive-day pairs: 142,017; RainTomorrow equals next day's RainToday in 100.0%
RainToday is 'Yes' exactly when Rainfall > 1 mm: 100.0%
```

```python
ROLES = pd.DataFrame([
    ("Date", "ID", "date", "Identifies the day; used for the time split and to derive the season"),
    ("Location", "input", "nominal (49)", "Station; climates differ a lot"),
    ("MinTemp, MaxTemp, Temp9am, Temp3pm", "input", "interval", "Temperatures (°C)"),
    ("Rainfall, RainToday", "input", "interval / binary", "Rain in the 24 h to 9 am; RainToday = Rainfall > 1 mm"),
    ("Evaporation, Sunshine", "input", "interval", "Class-A pan evaporation (mm), bright sunshine (hours)"),
    ("WindGustDir, WindDir9am, WindDir3pm", "input", "nominal (16)", "Compass directions"),
    ("WindGustSpeed, WindSpeed9am, WindSpeed3pm", "input", "interval", "km/h"),
    ("Humidity9am, Humidity3pm", "input", "interval", "Relative humidity (%)"),
    ("Pressure9am, Pressure3pm", "input", "interval", "Air pressure at sea level (hPa)"),
    ("Cloud9am, Cloud3pm", "input", "ordinal (0-9)", "Sky covered by cloud, in eighths (oktas)"),
    ("RainTomorrow", "target", "binary", "Rain over 1 mm on the next day"),
], columns=["variable(s)", "role", "level", "meaning"]).set_index("variable(s)")
ROLES
```

Output:
```text
                                             role              level                                                               meaning
variable(s)                                                                                                                               
Date                                           ID               date  Identifies the day; used for the time split and to derive the season
Location                                    input       nominal (49)                                        Station; climates differ a lot
MinTemp, MaxTemp, Temp9am, Temp3pm          input           interval                                                     Temperatures (°C)
Rainfall, RainToday                         input  interval / binary                 Rain in the 24 h to 9 am; RainToday = Rainfall > 1 mm
Evaporation, Sunshine                       input           interval                 Class-A pan evaporation (mm), bright sunshine (hours)
WindGustDir, WindDir9am, WindDir3pm         input       nominal (16)                                                    Compass directions
WindGustSpeed, WindSpeed9am, WindSpeed3pm   input           interval                                                                  km/h
Humidity9am, Humidity3pm                    input           interval                                                 Relative humidity (%)
Pressure9am, Pressure3pm                    input           interval                                       Air pressure at sea level (hPa)
Cloud9am, Cloud3pm                          input      ordinal (0-9)                              Sky covered by cloud, in eighths (oktas)
RainTomorrow                               target             binary                                        Rain over 1 mm on the next day
```

**Input data and variable roles.** The data is the Australian Bureau of Meteorology's daily station observations, as packaged in the `weatherAUS` table of the rattle R package (file MD5 `a65cf8b8…`, see `data/README.md`). There are 145,460 rows, one per station and day, at 49 stations from November 2007 to June 2017.

The checks above confirm what the target means. `RainTomorrow` is exactly the next day's `RainToday` at the same station, and `RainToday` is "Yes" exactly when more than 1 mm fell. So the task is: **given one station's observations today, will more than 1 mm of rain fall tomorrow?**

The roles table is what SAS Enterprise Miner's Input Data node records:

- **ID:** `Date`. It is never a model input itself, but it sets the time split and gives the season.
- **Target:** `RainTomorrow`.
- **Inputs:** everything else.
- **Rejected:** nothing at this point. 2.5 screens the inputs.

The file contains no next-day measurement, such as rattle's `RISK_MM`, that would leak the answer.

**Who would use this and how.** Picture anyone who decides the evening before whether to prepare for rain: a farm deciding on irrigation, an outdoor event, a building site. They need a probability, plus a yes/no warning at a cutoff that suits their cost of a missed rain against a false alarm (5.1 and 5.4). The bar to beat is the rule of thumb **"rain tomorrow if it rained today"** (persistence).

### 1.2 Sampling design

**Expected output:** how rows are sampled and why, the handling of rows without a target, and representativeness.

```python
no_target = df["RainTomorrow"].isna()
print(f"Rows without a target: {no_target.sum():,} ({no_target.mean():.1%}); "
      f"they are the last day of a station's series or days before a gap: "
      f"{(df.loc[no_target, 'Rainfall'].isna()).mean():.0%} of them also lack today's rainfall")
data = df[~no_target].copy()
data["y"] = (data["RainTomorrow"] == "Yes").astype(int)
print(f"Modelling rows: {len(data):,}; rain-tomorrow rate {data['y'].mean():.1%}")

# Coverage: rows per station and year (stations join at different times)
coverage = data.pivot_table(index="Location", columns=data["Date"].dt.year, values="y", aggfunc="size", fill_value=0)
print(f"Stations with data in every year 2009-2016: {(coverage.loc[:, 2009:2016] > 0).all(axis=1).sum()} of {len(coverage)}")
print("Year in which each station's data starts:", coverage.apply(lambda r: r[r > 0].index.min(), axis=1).value_counts().sort_index().to_dict())
```

Output:
```text
Rows without a target: 3,267 (2.2%); they are the last day of a station's series or days before a gap: 57% of them also lack today's rainfall
Modelling rows: 142,193; rain-tomorrow rate 22.4%
Stations with data in every year 2009-2016: 46 of 49
Year in which each station's data starts: {2007: 1, 2008: 22, 2009: 23, 2013: 3}
```

**Sampling design.**

- **Rows without a target** (3,267, or 2.2%) are dropped. They are the last day before a gap in a station's record, so there is no "tomorrow" to learn from, and 57% of them also lack today's rainfall.
- **No down-sampling or over-sampling.** Rain tomorrow happens on 22.4% of days. That is not rare, and re-balancing would distort the probabilities that users need. SAS's Sample node is therefore set to use *all* rows. 142,193 rows is small enough to model in full.
- **Representativeness.** 46 of the 49 stations report in every year from 2009 to 2016. Three join in 2013, and most start in 2008–2009. So the partition below is by time, and each partition is checked for stations, rain rate and season.

### 1.3 Data partition

**Expected output:** training, validation and test partitions that avoid leakage between neighbouring days, and a check that each is representative.

```python
VALID_START, TEST_START = pd.Timestamp("2015-01-01"), pd.Timestamp("2016-01-01")
data["partition"] = np.select([data["Date"] < VALID_START, data["Date"] < TEST_START], ["train", "validation"], "test")
train, valid, test = (data[data["partition"] == p] for p in ["train", "validation", "test"])

check = data.groupby("partition").agg(rows=("y", "size"), first_day=("Date", "min"), last_day=("Date", "max"),
                                       stations=("Location", "nunique"), rain_rate=("y", "mean"))
check["rain_rate"] = (100 * check["rain_rate"]).round(1)
check["share of rows %"] = (100 * check["rows"] / len(data)).round(1)
display(check.loc[["train", "validation", "test"]])

# Representativeness: rain rate by season in each partition
season = data["Date"].dt.month.map({12: "summer", 1: "summer", 2: "summer", 3: "autumn", 4: "autumn", 5: "autumn",
                                     6: "winter", 7: "winter", 8: "winter", 9: "spring", 10: "spring", 11: "spring"})
(100 * data.groupby(["partition", season])["y"].mean()).round(1).unstack().loc[["train", "validation", "test"],
                                                                                ["summer", "autumn", "winter", "spring"]]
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

**Data partition.**

| Partition | Period | Share of rows |
|---|---|---|
| Training | Nov 2007 – Dec 2014 | 70% |
| Validation | 2015 | 12% |
| Test | Jan 2016 – Jun 2017 | 18% |

**Why by time and not at random?** Neighbouring days at a station are alike, and so are nearby stations on the same day: weather systems span days and hundreds of kilometres. A random split would put near-copies of the same weather on both sides and flatter every model. A time split asks the real question: does a model built on the past work on later years?

**One boundary detail.** The last training day's target (rain on 1 January 2015) is the first validation day's `RainToday`. That is an *input* on the validation side, known that morning, so no validation answer leaks into training.

**Representativeness check.** All 49 stations appear in every partition. The rain rate is similar (22.5%, 21.2%, 22.9%), and each partition has every season. Validation is a full year, so tuning sees every season once. Spring 2015 was drier than usual (17.5% against 21–24%). The test period has one and a half winters, the wettest season, which slightly raises its rain rate.
