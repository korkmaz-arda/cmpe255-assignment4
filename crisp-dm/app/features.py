"""Booking preparation used by the scoring app.

This is a copy of the Phase 3 code in the notebook (3.2 Clean data, 3.3 Construct data).
The notebook checks in 6.1 that both give identical model inputs.
"""
import numpy as np
import pandas as pd

NUMERIC = ["lead_time", "stays_in_weekend_nights", "stays_in_week_nights", "adults", "children", "babies",
           "is_repeated_guest", "previous_bookings_not_canceled", "adr", "batch_size"]
CATEGORICAL = ["hotel", "meal", "market_segment", "distribution_channel", "reserved_room_type",
               "deposit_type", "customer_type", "agent_id"]
FEATURES = NUMERIC + CATEGORICAL

BATCH_KEY = ["hotel", "booking_date", "arrival", "stays_in_weekend_nights", "stays_in_week_nights", "adults",
             "children", "babies", "meal", "market_segment", "distribution_channel", "reserved_room_type",
             "deposit_type", "agent_id", "customer_type", "adr"]


def add_dates(d):
    """Arrival date from its three parts; booking date = arrival - lead time."""
    d = d.copy()
    d["arrival"] = pd.to_datetime(
        d["arrival_date_year"].astype(str) + "-" + d["arrival_date_month"] + "-"
        + d["arrival_date_day_of_month"].astype(str), format="%Y-%B-%d")
    d["booking_date"] = d["arrival"] - pd.to_timedelta(d["lead_time"], unit="D")
    return d


def clean(d):
    """Same fixes as notebook 3.2."""
    d = d.copy()
    d["children"] = d["children"].fillna(0)
    d["meal"] = d["meal"].replace("Undefined", "SC")
    d.loc[(d["adr"] < 0) | (d["adr"] > 1000), "adr"] = np.nan
    d["agent_id"] = d["agent"].fillna(-1).astype(int).astype(str).replace("-1", "none")
    d.loc[d["children"] >= 10, "children"] = 0
    d.loc[d["babies"] >= 9, "babies"] = 0
    return d


def construct(d):
    """Same derived columns as notebook 3.3."""
    d = d.copy()
    d["nights"] = d["stays_in_weekend_nights"] + d["stays_in_week_nights"]
    d["departure"] = d["arrival"] + pd.to_timedelta(d["nights"], unit="D")
    d["batch_size"] = d.groupby(BATCH_KEY, dropna=False)["hotel"].transform("size")
    d["batch_id"] = d.groupby(BATCH_KEY, dropna=False).ngroup()
    d["batch_size_no_adr"] = d.groupby([k for k in BATCH_KEY if k != "adr"], dropna=False)["hotel"].transform("size")
    return d


def prepare(raw):
    """Raw rows in the Kaggle format -> rows with every model input."""
    d = add_dates(raw)
    no_guests = d[["adults", "children", "babies"]].fillna(0).sum(axis=1) == 0
    group_placeholders = d["adults"] > 10
    return construct(clean(d[~no_guests & ~group_placeholders]))
