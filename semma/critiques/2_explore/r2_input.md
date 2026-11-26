## 2. Explore

*SAS EM nodes: StatExplore, Graph Explore, MultiPlot, Variable Clustering, Variable Selection*

Exploration uses the **training partition only**, so nothing about the validation or test years shapes the choices that follow.

### 2.1 Univariate analysis

**Expected output:** distributions and summary statistics of the inputs.

```python
NUM_RAW = ["MinTemp", "MaxTemp", "Rainfall", "Evaporation", "Sunshine", "WindGustSpeed", "WindSpeed9am", "WindSpeed3pm",
           "Humidity9am", "Humidity3pm", "Pressure9am", "Pressure3pm", "Cloud9am", "Cloud3pm", "Temp9am", "Temp3pm"]
stats = train[NUM_RAW].describe(percentiles=[0.01, 0.5, 0.99]).T
stats["skew"] = train[NUM_RAW].skew()
stats["missing %"] = 100 * train[NUM_RAW].isna().mean()
display(stats[["count", "mean", "std", "min", "1%", "50%", "99%", "max", "skew", "missing %"]].round(1))

fig, axes = plt.subplots(4, 4, figsize=(14, 10))
for ax, col in zip(axes.ravel(), NUM_RAW):
    train[col].plot(kind="hist", bins=40, ax=ax, title=col)
    ax.set_ylabel("")
plt.suptitle("Distributions of the inputs (training years). Rainfall and Evaporation are heavily skewed."); plt.tight_layout(); plt.show()
```

Output:
```text
                 count    mean   std    min      1%     50%     99%     max  skew  missing %
MinTemp        98554.0    12.0   6.3   -8.5    -1.9    11.8    25.5    33.9   0.0        0.4
MaxTemp        98790.0    23.0   7.0   -4.1     9.2    22.4    40.0    48.1   0.2        0.2
Rainfall       97988.0     2.4   8.5    0.0     0.0     0.0    37.8   371.0  10.0        1.0
Evaporation    61878.0     5.3   4.0    0.0     0.2     4.6    17.4    82.4   3.1       37.5
Sunshine       58292.0     7.6   3.8    0.0     0.0     8.4    13.4    14.3  -0.5       41.1
WindGustSpeed  92086.0    40.2  13.7    6.0    15.0    39.0    81.0   135.0   0.9        7.0
WindSpeed9am   97855.0    14.1   9.0    0.0     0.0    13.0    41.0    87.0   0.8        1.1
WindSpeed3pm   97848.0    18.8   8.9    0.0     2.0    19.0    43.0    87.0   0.6        1.2
Humidity9am    97723.0    68.7  19.0    0.0    17.0    70.0   100.0   100.0  -0.5        1.3
Humidity3pm    97802.0    51.5  20.7    0.0     8.0    52.0    97.0   100.0   0.0        1.2
Pressure9am    89643.0  1017.5   7.1  980.5  1000.1  1017.5  1033.7  1041.0  -0.1        9.4
Pressure3pm    89679.0  1015.1   7.0  979.0   998.3  1015.1  1031.4  1039.6  -0.1        9.4
Cloud9am       63224.0     4.3   2.9    0.0     0.0     5.0     8.0     9.0  -0.2       36.1
Cloud3pm       62222.0     4.4   2.7    0.0     0.0     5.0     8.0     9.0  -0.2       37.1
Temp9am        98205.0    16.8   6.4   -5.9     2.7    16.5    30.9    40.2   0.1        0.8
Temp3pm        98325.0    21.5   6.8   -5.1     7.9    20.9    38.4    46.1   0.3        0.7
```

Output:
```text
<Figure size 1400x1000 with 16 Axes>
```

```python
# Wind directions: how often each compass point occurs, and how often there is no direction (training)
wind = pd.DataFrame({c: train[c].value_counts(normalize=True).mul(100).round(1) for c in ["WindGustDir", "WindDir9am", "WindDir3pm"]}).T
wind["no direction %"] = [100 * train[c].isna().mean() for c in wind.index]
wind.round(1)
```

Output:
```text
               E  ENE  ESE    N   NE  NNE  NNW   NW    S   SE  SSE  SSW   SW    W  WNW  WSW  no direction %
WindGustDir  6.7  6.0  5.4  7.0  5.3  4.9  4.9  6.0  6.8  6.9  6.7  6.3  6.7  7.3  6.2  6.7             7.0
WindDir9am   6.7  5.9  5.6  8.9  5.7  6.0  6.0  6.5  6.5  6.9  6.6  5.5  6.2  6.4  5.4  5.2             7.4
WindDir3pm   6.1  5.5  5.9  6.3  6.0  4.7  5.5  6.2  6.9  7.9  6.6  5.6  6.6  7.1  6.3  6.8             2.1
```

**Univariate summary.**

- **Rainfall is extremely skewed.** Its skew is 10.0: most days are 0, and the maximum is 371 mm at Coffs Harbour. Evaporation is less skewed than it first looks (1.1), once multi-day totals are removed in 3.
- **Temperatures, humidity and pressure are roughly symmetric**, within plausible ranges.
- **Cloud** is in oktas, eighths of the sky (0–8). The code 9 means "sky obscured", for example by fog, and is not an amount.
- **Four variables are missing very often:** Sunshine (41% of training days), Evaporation (38%) and the two Cloud readings (36–37%). 2.4 shows that this is mostly *structural*: whole stations never record them.
- **Wind directions are spread fairly evenly** over the 16 compass points. A direction is missing on 7% of mornings, and 2.4 shows that is usually calm.

### 2.2 Rain rate by input, station and season

**Expected output:** how the target varies with each input, with the station and with the season.

```python
def rate_by_band(col, bands=10):
    b = pd.qcut(train[col], bands, duplicates="drop")
    return (100 * train.groupby(b, observed=True)["y"].mean()).round(1)

fig, axes = plt.subplots(1, 4, figsize=(16, 3.5))
for ax, col in zip(axes, ["Humidity3pm", "Sunshine", "Pressure3pm", "WindGustSpeed"]):
    r = rate_by_band(col)
    ax.plot(range(len(r)), r.values, marker="o")
    ax.set_xticks(range(len(r))); ax.set_xticklabels([f"{i.mid:.0f}" for i in r.index], rotation=45)
    ax.set(title=f"{col}", ylabel="% rain tomorrow")
plt.suptitle("Rain-tomorrow rate by tenth of the days, sorted by each input (training)"); plt.tight_layout(); plt.show()
for col in ["Humidity3pm", "Sunshine", "Pressure3pm", "WindGustSpeed"]:
    r = rate_by_band(col)
    print(f"{col}: lowest tenth {r.iloc[0]}% -> highest tenth {r.iloc[-1]}%")
okta = train.groupby("Cloud3pm")["y"].agg(days="size", rain_pct=lambda s: round(100 * s.mean(), 1))
print("Cloud at 3 pm (oktas; 9 = sky obscured):"); print(okta.T.to_string())
print("RainToday:", (100 * train.groupby("RainToday")["y"].mean()).round(1).to_dict())
```

Output:
```text
[Figure output: the image itself is not shown to the reviewer]
<Figure size 1600x350 with 4 Axes>
```

Output:
```text
Humidity3pm: lowest tenth 3.7% -> highest tenth 75.7%
Sunshine: lowest tenth 60.7% -> highest tenth 1.8%
Pressure3pm: lowest tenth 46.1% -> highest tenth 12.4%
WindGustSpeed: lowest tenth 13.8% -> highest tenth 47.0%
Cloud at 3 pm (oktas; 9 = sky obscured):
Cloud3pm     0.0      1.0     2.0     3.0     4.0     5.0     6.0      7.0     8.0  9.0
days      3928.0  10911.0  5198.0  5146.0  3881.0  5177.0  6893.0  13541.0  7546.0  1.0
rain_pct     0.8      4.9     8.5    12.2    17.4    19.8    25.2     36.2    59.1  0.0
RainToday: {'No': 15.1, 'Yes': 46.8}
```

```python
by_station = (100 * train.groupby("Location")["y"].mean()).sort_values()
by_month = (100 * train.groupby(train["Date"].dt.month)["y"].mean()).round(1)
print(f"Rain-tomorrow rate by station: {by_station.min():.1f}% ({by_station.idxmin()}) to {by_station.max():.1f}% ({by_station.idxmax()})")
print("Driest 5:", by_station.head(5).round(1).to_dict())
print("Wettest 5:", by_station.tail(5).round(1).to_dict())
print("By month (all stations):", by_month.to_dict())
pair = (100 * train[train["Location"].isin(["Darwin", "Perth"])].groupby(["Location", train["Date"].dt.month])["y"].mean()).round(0).unstack()
pair
```

Output:
```text
Rain-tomorrow rate by station: 7.0% (Woomera) to 36.6% (Portland)
Driest 5: {'Woomera': 7.0, 'Uluru': 7.2, 'AliceSprings': 8.3, 'Mildura': 11.3, 'Cobar': 12.2}
Wettest 5: {'MountGambier': 30.9, 'Cairns': 31.0, 'Dartmoor': 32.3, 'Walpole': 33.1, 'Portland': 36.6}
By month (all stations): {1: 17.2, 2: 22.9, 3: 21.1, 4: 21.6, 5: 23.0, 6: 27.3, 7: 26.1, 8: 25.2, 9: 21.9, 10: 19.7, 11: 22.6, 12: 21.5}
```

Output:
```text
Date        1     2     3     4     5     6     7     8     9     10    11    12
Location                                                                        
Darwin    67.0  60.0  51.0  30.0   9.0   0.0   0.0   0.0   7.0  20.0  36.0  55.0
Perth      5.0   2.0   4.0  11.0  25.0  34.0  46.0  34.0  37.0  12.0  15.0   5.0
```

**What goes with rain tomorrow** (training years only; each panel sorts the days by one input and cuts them into tenths):

- **Afternoon humidity is the strongest single sign.** The rain rate rises from 3.7% in the driest tenth of afternoons to 75.7% in the most humid.
- **More sunshine means less rain.** The rate is 60.7% after the least sunny days and 1.8% after the sunniest.
- **More cloud means more rain, steadily.** The 3 pm cloud table goes from 0.8% at 0 oktas to 59.1% at 8 oktas. The single "9" (sky obscured) is too rare to read.
- **Low pressure and strong gusts go with rain.** The rate is 46.1% in the lowest pressure tenth and 12.4% in the highest; 47.0% after the gustiest days and 13.8% after the calmest.
- **Persistence is real.** Rain follows 46.8% of rainy days and 15.1% of dry ones, three times as often. But it describes only one yes/no fact about the day.
- **Stations differ a lot.** The rate runs from 7% at Woomera (desert) to 37% at Portland (south coast).
- **Season depends on the climate.** Darwin is wet in summer (67% in January, 0% from June to August) and Perth in winter (46% in July). A national month effect averages these away, so season is useful only together with the station (2.5, 4.5).

### 2.3 Multivariate analysis

**Expected output:** correlations and redundant variables.

```python
corr = train[NUM_RAW].corr()
plt.figure(figsize=(9, 7)); sns.heatmap(corr, cmap="RdBu_r", center=0, vmin=-1, vmax=1)
plt.title("Correlations between inputs (training): the temperatures and the two pressures move together"); plt.show()
pairs = corr.where(np.triu(np.ones(corr.shape, dtype=bool), 1)).stack()
print("Pairs with |r| >= 0.7:")
print(pairs[pairs.abs() >= 0.7].sort_values(key=abs, ascending=False).round(2).to_string())

from scipy.cluster.hierarchy import linkage, fcluster
from scipy.spatial.distance import squareform
dist = 1 - corr.abs()
clusters = fcluster(linkage(squareform(dist.values, checks=False), "average"), t=0.3, criterion="distance")
groups = pd.Series(corr.index, index=clusters).groupby(level=0).apply(list)
print("\nVariable clusters (average |r| above about 0.7 within a cluster):")
for g in groups:
    print(" ", ", ".join(g))
```

Output:
```text
[Figure output: the image itself is not shown to the reviewer]
<Figure size 900x700 with 2 Axes>
```

Output:
```text
Pairs with |r| >= 0.7:
MaxTemp      Temp3pm        0.98
Pressure9am  Pressure3pm    0.96
MinTemp      Temp9am        0.90
MaxTemp      Temp9am        0.88
Temp9am      Temp3pm        0.86
MinTemp      MaxTemp        0.73
Sunshine     Cloud3pm      -0.70
MinTemp      Temp3pm        0.70

Variable clusters (average |r| above about 0.7 within a cluster):
  WindGustSpeed
  WindSpeed3pm
  WindSpeed9am
  Humidity9am
  Humidity3pm
  Sunshine, Cloud3pm
  Cloud9am
  Pressure9am, Pressure3pm
  MinTemp, MaxTemp, Temp9am, Temp3pm
  Evaporation
  Rainfall
```

**Redundant inputs.** Eight pairs are correlated at |r| ≥ 0.7. All four temperatures move together (0.70–0.98), the two pressures are almost the same (0.96), and Sunshine and 3 pm cloud mirror each other (−0.70). The variable clusters, in the spirit of SAS's Variable Clustering node, confirm this.

**Decision: keep them.** The chosen models tolerate redundancy. Regularised regression shares weight between correlated inputs, and trees split on whichever works best at each step. The price is that **individual coefficients within a cluster aren't read on their own** (4.2). If the models ever need pruning, one representative per cluster (Temp3pm, Pressure3pm) is the fallback. Their *differences* are added in 3.5 (pressure change, humidity change, temperature range), because a difference measures how the day developed, which no single reading does.

### 2.4 Missing data and outliers

**Expected output:** missing-data patterns by station and variable, and outliers.

```python
miss_station = train.groupby("Location")[NUM_RAW + ["WindGustDir", "WindDir9am", "WindDir3pm"]].apply(lambda g: g.isna().mean())
never = (miss_station >= 0.99).sum().sort_values(ascending=False)
plt.figure(figsize=(12, 9)); sns.heatmap(miss_station, cmap="Reds", cbar_kws={"label": "share missing"})
plt.title("Share of days missing, by station and variable (training): whole columns missing = never recorded"); plt.show()
summary_missing = pd.DataFrame({"missing % overall": (100 * train[never.index].isna().mean()).round(1),
                                "stations that never record it": never,
                                "stations that record it": len(miss_station) - never})
display(summary_missing[summary_missing["missing % overall"] > 0])
print("Missing because the station never records it, as a share of all missing values:")
print((100 * (miss_station >= 0.99).mul(train.groupby("Location").size(), axis=0).sum()
       / train[never.index].isna().sum()).round(0).loc[["Sunshine", "Evaporation", "Cloud3pm", "Pressure9am"]].to_dict())
# A missing wind direction is usually calm: no wind, so no direction.
for c, sp_ in [("WindDir9am", "WindSpeed9am"), ("WindDir3pm", "WindSpeed3pm"), ("WindGustDir", "WindGustSpeed")]:
    m = train[c].isna()
    print(f"{c} missing on {m.mean():.1%} of days; of those, speed = 0 (calm): {(train.loc[m, sp_] == 0).mean():.0%}, speed also missing: {train.loc[m, sp_].isna().mean():.0%}")
print("Rain tomorrow %, value present vs missing:",
      {c: (round(100 * train.loc[train[c].notna(), 'y'].mean(), 1), round(100 * train.loc[train[c].isna(), 'y'].mean(), 1))
       for c in ["Sunshine", "Evaporation", "Cloud3pm", "Pressure3pm"]})
```

Output:
```text
[Figure output: the image itself is not shown to the reviewer]
<Figure size 1200x900 with 2 Axes>
```

Output:
```text
               missing % overall  stations that never record it  stations that record it
Sunshine                    41.1                             19                       30
Evaporation                 37.5                             16                       33
Cloud9am                    36.1                             12                       37
Cloud3pm                    37.1                             12                       37
Pressure9am                  9.4                              4                       45
Pressure3pm                  9.4                              4                       45
WindGustSpeed                7.0                              2                       47
WindGustDir                  7.0                              2                       47
MinTemp                      0.4                              0                       49
WindDir9am                   7.4                              0                       49
Temp3pm                      0.7                              0                       49
Temp9am                      0.8                              0                       49
Humidity3pm                  1.2                              0                       49
MaxTemp                      0.2                              0                       49
Humidity9am                  1.3                              0                       49
WindSpeed3pm                 1.2                              0                       49
WindSpeed9am                 1.1                              0                       49
Rainfall                     1.0                              0                       49
WindDir3pm                   2.1                              0                       49
```

Output:
```text
Missing because the station never records it, as a share of all missing values:
{'Sunshine': 86.0, 'Evaporation': 81.0, 'Cloud3pm': 63.0, 'Pressure9am': 88.0}
WindDir9am missing on 7.4% of days; of those, speed = 0 (calm): 84%, speed also missing: 15%
WindDir3pm missing on 2.1% of days; of those, speed = 0 (calm): 41%, speed also missing: 56%
WindGustDir missing on 7.0% of days; of those, speed = 0 (calm): 0%, speed also missing: 99%
Rain tomorrow %, value present vs missing: {'Sunshine': (22.8, 22.1), 'Evaporation': (22.2, 23.0), 'Cloud3pm': (23.2, 21.4), 'Pressure3pm': (22.6, 22.0)}
```

```python
# Outliers: are the extremes real weather or recording artefacts? A value that follows a missing day may be a
# multi-day total (gauges and evaporation pans are sometimes read after several days).
s = train.sort_values(["Location", "Date"])
for col, limit in [("Rainfall", 150), ("Evaporation", 50), ("WindGustSpeed", 120)]:
    prev_gap = s.groupby("Location")[col].shift(1).isna() | (s["Date"] - s.groupby("Location")["Date"].shift(1) != pd.Timedelta(days=1))
    big = s[col] > limit
    top = s.loc[s[col].idxmax()]
    print(f"{col} > {limit}: {big.sum()} days, {prev_gap[big].mean():.0%} of them right after a missing day "
          f"(all days: {prev_gap[s[col].notna()].mean():.0%}); max {top[col]} at {top['Location']} on {top['Date'].date()}")
print(f"Cloud = 9 (sky obscured): {(train[['Cloud9am', 'Cloud3pm']] == 9).sum().to_dict()}")
print(f"Pressure range: {train['Pressure9am'].min()} to {train['Pressure9am'].max()} hPa; Humidity range: {train['Humidity3pm'].min()} to {train['Humidity3pm'].max()} %")
```

Output:
```text
Rainfall > 150: 30 days, 13% of them right after a missing day (all days: 1%); max 371.0 at CoffsHarbour on 2009-11-07
Evaporation > 50: 30 days, 100% of them right after a missing day (all days: 3%); max 82.4 at Woomera on 2013-01-07
WindGustSpeed > 120: 7 days, 14% of them right after a missing day (all days: 2%); max 135.0 at Townsville on 2011-02-03
Cloud = 9 (sky obscured): {'Cloud9am': 2, 'Cloud3pm': 1}
Pressure range: 980.5 to 1041.0 hPa; Humidity range: 0.0 to 100.0 %
```

**Missing data is mostly structural.**

- **Whole stations.** 19 stations never record Sunshine, 16 never record Evaporation, 12 never record Cloud, 4 never record Pressure and 2 never record gusts. Those stations account for 86% of all missing Sunshine values, 81% of Evaporation, 63% of Cloud3pm and 88% of Pressure.
- **Missingness carries no rain signal.** The rain rate is about the same whether a value is present or missing (for example Sunshine 22.8% against 22.1%), so filling in values won't smuggle in information.
- **A missing wind direction is usually calm.** For 84% of missing 9 am directions the wind speed is 0, and with no wind there is no direction. Gust directions are missing together with the gust speed (99%), meaning they were not recorded. 3.3 codes "calm" and "not recorded" separately.

**Outliers: real weather, except one variable.**

- **Evaporation is the exception.** Every Evaporation reading above 50 mm (30 days) comes **right after a missing day**, against 3% of all days. So these are multi-day totals read off the pan at once, not one day's evaporation. Modify sets every Evaporation value that follows a missing day to missing (2,902 values).
- **Rainfall extremes are mostly genuine.** Only 13% of the 30 days above 150 mm follow a missing day, and the largest, 371 mm at Coffs Harbour on 7 November 2009, matches the floods there that month. They are kept, and the log transform (3.4) tames them.
- **Gusts are genuine too.** The 135 km/h gust at Townsville on 3 February 2011 is Cyclone Yasi.
- **Cloud = 9** occurs 3 times and is set to missing (3.3).
- **Pressure (980–1041 hPa) and humidity (0–100%)** are inside physical limits.

### 2.5 Variable screening

**Expected output:** a shortlist of candidate inputs, with reasons.

```python
from sklearn.metrics import roc_auc_score, brier_score_loss

def single_auc(x, y, present_only=False):
    """AUC of one input on its own. Numbers are cut into 10 bands (tenths of the days); each band is replaced by
    its rain rate computed on the OTHER training years, so the score isn't flattered by fitting and scoring on
    the same rows. A missing value is its own band."""
    yr = train.loc[x.index, "Date"].dt.year
    if present_only:
        keep = x.notna()
        x, y, yr = x[keep], y[keep], yr[keep]
    x = pd.qcut(x, 10, duplicates="drop").astype(str) if x.dtype != object and x.nunique() > 10 else x.astype(str)
    enc = pd.Series(np.nan, index=x.index)
    for yv in yr.unique():
        fit = yr != yv
        enc[~fit] = x[~fit].map(y[fit].groupby(x[fit]).mean()).fillna(y[fit].mean())
    return roc_auc_score(y, enc)

screen_cols = NUM_RAW + ["RainToday", "WindGustDir", "WindDir9am", "WindDir3pm", "Location"]
screen = pd.DataFrame({"AUC on its own": {c: single_auc(train[c], train["y"]) for c in screen_cols},
                       "AUC, days with a value only": {c: single_auc(train[c], train["y"], present_only=True) for c in screen_cols}})
screen.loc["month"] = [single_auc(train["Date"].dt.month, train["y"])] * 2
screen.loc["station x month"] = [single_auc(train["Location"] + "-" + train["Date"].dt.month.astype(str), train["y"])] * 2
screen.sort_values("AUC on its own", ascending=False).round(3)
```

Output:
```text
                 AUC on its own  AUC, days with a value only
Humidity3pm               0.794                        0.796
Sunshine                  0.712                        0.798
Cloud3pm                  0.703                        0.771
Humidity9am               0.685                        0.686
Rainfall                  0.683                        0.681
Cloud9am                  0.668                        0.725
station x month           0.666                        0.666
RainToday                 0.651                        0.648
Pressure9am               0.649                        0.657
WindGustSpeed             0.638                        0.640
Pressure3pm               0.634                        0.641
Temp3pm                   0.630                        0.630
MaxTemp                   0.607                        0.607
Location                  0.600                        0.600
WindDir9am                0.582                        0.583
Evaporation               0.566                        0.592
WindGustDir               0.565                        0.567
WindDir3pm                0.558                        0.557
MinTemp                   0.553                        0.553
WindSpeed9am              0.550                        0.550
WindSpeed3pm              0.543                        0.543
Temp9am                   0.523                        0.521
month                     0.520                        0.520
```

**Variable screening.** Each input is scored on its own with the AUC: the chance that a randomly chosen rainy-tomorrow day gets a higher score than a randomly chosen dry one (0.5 = no signal, 1 = perfect). A number is cut into ten bands (tenths of the days), and each band is replaced by its rain rate. That rate is computed on the *other* training years, so inputs with many values (station, wind direction) aren't flattered by being scored on the rows they were fitted on. The second column scores only days that have a value, which separates an input's real signal from the effect of it being missing.

- **Strongest:** afternoon humidity (0.79), sunshine (0.71, or 0.80 where it is recorded), 3 pm cloud (0.70; 0.77 where recorded), morning humidity and today's rainfall (0.68–0.69).
- **Persistence is beaten on its own.** RainToday scores 0.65, so afternoon humidity alone (0.79) already ranks days far better. Beating persistence is realistic; the question is by how much.
- **Season matters only per station.** Month on its own scores 0.52, but station × month reaches 0.67, which confirms 2.2.
- **Weakest:** morning temperature (0.52) and the wind speeds (0.54–0.55).

**Shortlist decision: keep every input.** All but month alone score clearly above 0.5, and month is kept as a smooth seasonal cycle to work with the station. Model-based selection happens in step 4, through regularisation and split choice, as in SAS where Regression and Tree nodes select among the inputs that Variable Selection passes. If pruning is ever needed, the first to drop are Temp9am, MinTemp and one of the two pressures (2.3). RainToday and Rainfall are redundant (1.1), and both are kept on purpose.
