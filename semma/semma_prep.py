"""Preparation steps for the SEMMA rain model (notebook step 3, Modify), shared with the scoring script.

- `mark_accumulations` sets Evaporation, Rainfall and RainToday to missing on a day that follows a missing day
  at the same station: such values are multi-day totals (post-gap readings average 2.0x (evaporation) and 2.8x
  (rainfall) the station's usual value, notebook 2.4).
- `add_features` turns raw weatherAUS rows into model inputs: wind directions as angles (sin/cos), with calm
  and missing directions coded as (0, 0); a 0/1 "calm" flag (speed 0; not for gusts, which are never 0) and a
  0/1 "missing" flag only when the direction is missing but a speed above 0 was recorded (when the speed is
  missing too, the instrument's "filled" flag already marks the gap); log-transformed rainfall and evaporation; RainToday
  as 0/1; cloud "9" (sky obscured, not an amount) as missing; season as a smooth cycle.
- `StationMedianImputer` fills gaps in the measured inputs with the training median of the same station and
  month (falling back to the all-station median for that month), adds one 0/1 "filled" flag per source
  variable that is missing on at least 1% of training days, and then computes the derived differences
  (pressure change, humidity change, temperature range and change) from the filled values. Fitted on
  training data only.
"""
import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin

DIRECTIONS = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE", "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]
ANGLE = {d: i * 22.5 for i, d in enumerate(DIRECTIONS)}
WIND_PAIRS = {"WindGustDir": "WindGustSpeed", "WindDir9am": "WindSpeed9am", "WindDir3pm": "WindSpeed3pm"}

MEASURED = ["MinTemp", "MaxTemp", "Rainfall_log", "Evaporation_log", "Sunshine", "WindGustSpeed", "WindSpeed9am",
            "WindSpeed3pm", "Humidity9am", "Humidity3pm", "Pressure9am", "Pressure3pm", "Cloud9am", "Cloud3pm",
            "Temp9am", "Temp3pm", "RainToday01"]
WIND = [f"{c}_{f}" for c in WIND_PAIRS for f in ("sin", "cos", "calm", "missing") if (c, f) != ("WindGustDir", "calm")]
DERIVED = {"PressureChange": ("Pressure3pm", "Pressure9am"), "HumidityChange": ("Humidity3pm", "Humidity9am"),
           "TempRange": ("MaxTemp", "MinTemp"), "TempChange": ("Temp3pm", "Temp9am")}
SEASON = ["month_sin", "month_cos"]
NUMERIC = MEASURED + WIND + list(DERIVED) + SEASON

# Inputs known by 9 am (the morning model, deployed): the 24 h to 9 am and the 9 am observations.
# (MaxTemp, Sunshine and the gust cover the 24 h to midnight, and the 3 pm readings fall later still.)
MORNING = ["MinTemp", "Rainfall_log", "Evaporation_log", "WindSpeed9am", "Humidity9am", "Pressure9am", "Cloud9am",
           "Temp9am", "RainToday01", "WindDir9am_sin", "WindDir9am_cos", "WindDir9am_calm", "WindDir9am_missing"] + SEASON


def mark_accumulations(raw):
    """Evaporation, Rainfall (and RainToday) after a missing or absent previous reading at the same station -> missing."""
    d = raw.sort_values(["Location", "Date"]).copy()
    prev_day = d.groupby("Location")["Date"].shift(1)
    for col, also in [("Evaporation", []), ("Rainfall", ["RainToday"])]:
        prev = d.groupby("Location")[col].shift(1)
        after_gap = (prev.isna() | (d["Date"] - prev_day != pd.Timedelta(days=1))) & d[col].notna()
        d.loc[after_gap, [col] + also] = np.nan
    return d.loc[raw.index]


def add_features(raw):
    """Raw weatherAUS rows (Date parsed) -> rows with every model input except the derived differences."""
    d = raw.copy()
    d["RainToday01"] = d["RainToday"].map({"Yes": 1.0, "No": 0.0})
    d["Rainfall_log"] = np.log1p(d["Rainfall"])
    d["Evaporation_log"] = np.log1p(d["Evaporation"])
    for col in ["Cloud9am", "Cloud3pm"]:
        d.loc[d[col] == 9, col] = np.nan                      # 9 = sky obscured, not a cloud amount
    for col, speed in WIND_PAIRS.items():
        angle = np.deg2rad(d[col].map(ANGLE))
        calm = d[col].isna() & (d[speed] == 0)
        missing = d[col].isna() & (d[speed] > 0)              # direction lost although the wind was measured
        d[f"{col}_sin"] = np.sin(angle).fillna(0.0)          # calm or unknown direction -> (0, 0): no direction
        d[f"{col}_cos"] = np.cos(angle).fillna(0.0)
        if col != "WindGustDir":                             # a gust of 0 km/h doesn't occur, so no calm flag for gusts
            d[f"{col}_calm"] = calm.astype(float)
        d[f"{col}_missing"] = missing.astype(float)
    month = d["Date"].dt.month
    d["month"] = month
    d["month_sin"], d["month_cos"] = np.sin(2 * np.pi * month / 12), np.cos(2 * np.pi * month / 12)
    for name, (a, b) in DERIVED.items():                     # raw differences, for exploration
        d[name] = d[a] - d[b]
    return d


# One "filled" flag per instrument: readings from the same instrument are missing together.
FLAG_GROUPS = {"rain": ["Rainfall_log", "RainToday01"], "evaporation": ["Evaporation_log"], "sunshine": ["Sunshine"],
               "gust": ["WindGustSpeed"], "wind9am": ["WindSpeed9am"], "wind3pm": ["WindSpeed3pm"],
               "humidity9am": ["Humidity9am"], "humidity3pm": ["Humidity3pm"], "pressure": ["Pressure9am", "Pressure3pm"],
               "cloud": ["Cloud9am", "Cloud3pm"], "temp": ["MinTemp", "MaxTemp", "Temp9am", "Temp3pm"]}
# Parents dropped for LINEAR models, so that no input is an exact sum of two others (the difference keeps the information).
LINEAR_DROP = ["Humidity9am", "Pressure9am", "Temp9am", "MinTemp"]


class StationMedianImputer(BaseEstimator, TransformerMixin):
    """Fill gaps in the measured inputs (station-month median, then month median), flag them, and compute the
    derived differences from the filled values. Expects the numeric inputs plus 'Location' and 'month';
    returns the numeric inputs in `columns` order plus the flags."""

    def __init__(self, columns, flag_threshold=0.01, drop=()):
        self.columns = columns
        self.flag_threshold = flag_threshold
        self.drop = drop

    def fit(self, X, y=None):
        fill = [c for c in self.columns if c in MEASURED]
        self.fill_ = fill
        self.station_month_ = X.groupby(["Location", "month"])[fill].median()
        self.month_ = X.groupby("month")[fill].median()
        self.flag_groups_ = {k: [c for c in v if c in fill] for k, v in FLAG_GROUPS.items()}
        self.flag_groups_ = {k: v for k, v in self.flag_groups_.items() if v and X[v].isna().any(axis=1).mean() >= self.flag_threshold}
        self.flagged_ = list(self.flag_groups_)
        if "PressureChange" in self.columns:
            change = X["Pressure3pm"] - X["Pressure9am"]
            self.pc_median_ = change.groupby([X["Location"], X["month"]]).median()
        return self

    def transform(self, X):
        out = X[self.columns].copy()
        flags = pd.DataFrame({f"{k}_filled": out[v].isna().any(axis=1).astype(float) for k, v in self.flag_groups_.items()}, index=out.index)
        key = pd.MultiIndex.from_arrays([X["Location"], X["month"]])
        by_station = self.station_month_.reindex(key).set_axis(X.index)
        by_month = self.month_.reindex(X["month"]).set_axis(X.index)
        out[self.fill_] = out[self.fill_].fillna(by_station).fillna(by_month)
        for name, (a, b) in DERIVED.items():
            if name in out and a in out and b in out:
                out[name] = out[a] - out[b]
        extra = pd.DataFrame(index=out.index)
        if "PressureChange" in self.columns:
            # The pressure-change effect is U-shaped (notebook 3.5): the size of the departure from the usual daily change matters.
            usual = self.pc_median_.reindex(key).set_axis(X.index).fillna(self.pc_median_.median())
            extra["PressureChange_unusual"] = (out["PressureChange"] - usual).abs()
        return pd.concat([out.drop(columns=list(self.drop)), extra, flags], axis=1)

    def get_feature_names_out(self, input_features=None):
        extra = ["PressureChange_unusual"] if "PressureChange" in self.columns else []
        return np.array([c for c in self.columns if c not in self.drop] + extra + [f"{c}_filled" for c in self.flagged_])

# Yesterday's readings are all known by 9 am today (its 3 pm readings, and its sunshine, gust and maximum temperature,
# which end by 9 am today at the latest). Tested as extra morning inputs in notebook 4.6; not in the deployed model.
LAG_SOURCE = ["Humidity3pm", "Cloud3pm", "Pressure3pm", "Temp3pm", "WindGustSpeed", "Sunshine", "MaxTemp"]
LAG_COLS = [f"{c}_yday" for c in LAG_SOURCE] + ["Pressure9am_change_24h", "Humidity9am_change_24h"]


def add_lags(raw):
    """Raw weatherAUS rows (all rows, Date parsed) -> yesterday's readings at the same station, when yesterday is on record."""
    d = raw.sort_values(["Location", "Date"])
    prev = d.groupby("Location")[LAG_SOURCE + ["Pressure9am", "Humidity9am", "Date"]].shift(1)
    ok = d["Date"] - prev["Date"] == pd.Timedelta(days=1)
    out = pd.DataFrame({f"{c}_yday": prev[c].where(ok) for c in LAG_SOURCE}, index=d.index)
    out.loc[out["Cloud3pm_yday"] == 9, "Cloud3pm_yday"] = np.nan             # 9 = sky obscured, not an amount
    out["Pressure9am_change_24h"] = d["Pressure9am"] - prev["Pressure9am"].where(ok)
    out["Humidity9am_change_24h"] = d["Humidity9am"] - prev["Humidity9am"].where(ok)
    return out.loc[raw.index]
