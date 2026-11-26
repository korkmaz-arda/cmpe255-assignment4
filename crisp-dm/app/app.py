"""Hotel cancellation risk: scoring app for the CRISP-DM project (notebook Phase 6).

Run from the repository root:
    pip install -r crisp-dm/app/requirements.txt
    streamlit run crisp-dm/app/app.py
"""
import json
import sys
from datetime import date, timedelta
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st

import features as F

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cost_model as cm  # noqa: E402

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data" / "hotel_bookings.csv"

st.set_page_config(page_title="Cancellation risk", layout="wide")


@st.cache_resource
def load_models():
    return (joblib.load(HERE / "model.joblib"), joblib.load(HERE / "logistic.joblib"),
            json.loads((HERE / "model_meta.json").read_text()))


@st.cache_data
def load_bookings():
    return F.prepare(pd.read_csv(DATA))


model, logistic, meta = load_models()
bookings = load_bookings()

st.title("Hotel booking cancellation risk")
st.caption(f"Pilot decision aid (notebook 5.3), trained on {meta['trained_on']}. Risk scores: {meta['ranking_model']} "
           f"(test AUC {meta['test_auc']}). Overbooking suggestion: {meta['overbooking_model']}. Both under-predict "
           "long-lead resort bookings (notebook 5.1).")

ratio = st.sidebar.select_slider("Cost of walking a guest, in empty-room nights", options=[1, 2, 3, 4], value=3,
                                 help="c_walk : c_empty from notebook 1.2. 3:1 or 4:1 is realistic.")
st.sidebar.markdown(f"Overbooking rule: sell extra rooms up to the level the hotel is "
                    f"**{1 - 1 / (ratio + 1):.0%} sure** will be cancelled.")

score_tab, night_tab = st.tabs(["Score a booking", "Plan a night"])

# ------------------------------------------------------------------ score one booking
with score_tab:
    agents = sorted(bookings["agent_id"].value_counts().loc[lambda s: s >= 20].index, key=lambda a: (a != "none", a))
    c1, c2, c3 = st.columns(3)
    with c1:
        hotel = st.selectbox("Hotel", ["City Hotel", "Resort Hotel"])
        booked = st.date_input("Booking date", date(2017, 3, 1))
        arrival = st.date_input("Arrival date", date(2017, 5, 15))
        weekend = st.number_input("Weekend nights", 0, 20, 1)
        week = st.number_input("Week nights", 0, 50, 2)
    with c2:
        adults = st.number_input("Adults", 0, 10, 2)
        children = st.number_input("Children", 0, 10, 0)
        babies = st.number_input("Babies", 0, 10, 0)
        meal = st.selectbox("Meal plan", ["BB", "HB", "FB", "SC"])
        room = st.selectbox("Reserved room type", sorted(bookings["reserved_room_type"].unique()))
        adr = st.number_input("Price per night (adr)", 0.0, 1000.0, 100.0)
    with c3:
        segment = st.selectbox("Market segment", sorted(bookings["market_segment"].unique()), index=5)
        channel = st.selectbox("Distribution channel", sorted(bookings["distribution_channel"].unique()), index=3)
        deposit = st.selectbox("Deposit type", ["No Deposit", "Non Refund", "Refundable"])
        customer = st.selectbox("Customer type", ["Transient", "Transient-Party", "Contract", "Group"])
        agent = st.selectbox("Travel agent ID", agents)
        batch = st.number_input("Identical bookings made the same day (same dates, room, meal, price and agent)", 1, 200, 1)
        repeated = st.checkbox("Repeat guest")
        prev_ok = st.number_input("Guest's previous completed stays", 0, 80, 0)

    lead = (arrival - booked).days
    if lead < 0:
        st.error("Arrival date is before the booking date.")
    elif adults + children + babies == 0:
        st.error("A booking needs at least one guest.")
    else:
        row = pd.DataFrame([{
            "lead_time": lead, "stays_in_weekend_nights": weekend, "stays_in_week_nights": week,
            "adults": adults, "children": children, "babies": babies, "is_repeated_guest": int(repeated),
            "previous_bookings_not_canceled": prev_ok, "adr": adr,
            "batch_size": batch, "hotel": hotel, "meal": meal, "market_segment": segment,
            "distribution_channel": channel, "reserved_room_type": room, "deposit_type": deposit,
            "customer_type": customer, "agent_id": agent}])[F.FEATURES]
        p = model.predict_proba(row)[0, 1]
        flat = meta["flat_rate"][hotel]
        m1, m2, m3 = st.columns(3)
        m1.metric("Cancellation risk", f"{p:.0%}")
        m2.metric(f"{hotel} average", f"{flat:.0%}", delta=f"{100 * (p - flat):+.0f} points vs average",
                  delta_color="inverse")
        m3.metric("Lead time", f"{lead} days")
        st.write("Risk is an association, not a cause (notebook 1.1): a high score says this kind of booking "
                 "often cancels, not that a reminder or deposit would prevent it.")

# ------------------------------------------------------------------ plan overbooking for one night
with night_tab:
    st.write("Pick a night from the data's test period. Every booking on the books for that night is scored. "
             "The suggestion comes from logistic regression, which was cheapest in notebook 5.1. It is compared with "
             "the boosting model, two flat-rate approaches (each hotel's share of cancelled bookings, and its share of cancelled "
             "booking-nights on recent nights, the fairer one) and what actually happened.")
    c1, c2 = st.columns(2)
    hotel_n = c1.selectbox("Hotel ", ["City Hotel", "Resort Hotel"])
    night = c2.date_input("Night", date(2017, 4, 15), min_value=date(2017, 1, 1), max_value=date(2017, 8, 30))
    night = pd.Timestamp(night)
    on_books = bookings[(bookings["hotel"] == hotel_n) & (bookings["nights"] > 0)
                        & (bookings["arrival"] <= night) & (bookings["departure"] > night)]
    q = 1 / (ratio + 1)
    probs = {"Suggestion (logistic regression)": logistic.predict_proba(on_books[F.FEATURES])[:, 1],
             "Boosting model": model.predict_proba(on_books[F.FEATURES])[:, 1],
             "Flat rate (per booking)": np.full(len(on_books), meta["flat_rate"][hotel_n]),
             "Flat rate (recent nights)": np.full(len(on_books), meta["flat_rate_recent_nights"][hotel_n])}
    factor = {"Suggestion (logistic regression)": "logistic", "Boosting model": "boosting",
              "Flat rate (per booking)": "flat rate", "Flat rate (recent nights)": "flat rate (recent nights)"}
    actual = int(on_books["is_canceled"].sum())
    out = []
    for method, p in probs.items():
        blocks = pd.DataFrame({"p": p, "batch": on_books["batch_id"].to_numpy()}).groupby("batch").agg(
            p=("p", "mean"), size=("p", "size"))
        dist = cm.widen(cm.count_distribution(blocks["p"].to_numpy(), blocks["size"].to_numpy()),
                       meta["variance_factor"][factor[method]])
        level = cm.overbooking_level(dist, q)
        walked, empty = max(level - actual, 0), max(actual - level, 0)
        out.append({"method": method, "expected cancellations": round(float((np.arange(len(dist)) * dist).sum()), 1),
                    "suggested overbooking": level, "walked guests": walked, "empty rooms": empty,
                    "cost (empty-room nights)": walked * ratio + empty})
    st.metric("Bookings on the books", len(on_books))
    st.dataframe(pd.DataFrame(out).set_index("method"))
    st.caption(f"Actually cancelled: {actual}. Assumes the hotel is full and every extra booking turns up (notebook 1.2, A4).")
