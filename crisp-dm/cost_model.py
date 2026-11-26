"""Per-night overbooking cost model used in notebook section 5.1 (and by the app).

In short:
- For each hotel-night, the number of cancelled rooms is a sum of yes/no events, one per booking
  (or one per block of identical bookings, which cancel together), with the predicted probabilities.
  `count_distribution` computes its exact distribution; `widen` keeps the mean and inflates the
  variance when bookings are more linked than the model assumes.
- `overbooking_level` applies the newsvendor rule from notebook 1.2: sell extra rooms up to the
  largest number the hotel is at least 1 - q sure will cancel, with q = c_empty / (c_walk + c_empty).
- `night_costs` counts walked guests and empty rooms against what actually happened.
"""
import numpy as np
import pandas as pd
from scipy.stats import norm


def count_distribution(p, sizes=None):
    """Exact distribution of the number of cancelled rooms: independent events,
    each cancelling `size` rooms with probability p (size 1 = one booking)."""
    sizes = np.ones(len(p), dtype=int) if sizes is None else np.asarray(sizes, dtype=int)
    dist = np.zeros(sizes.sum() + 1)
    dist[0] = 1.0
    top = 0
    for pi, si in zip(p, sizes):
        new = dist * (1 - pi)
        new[si:top + si + 1] += dist[:top + 1] * pi
        dist, top = new, top + si
    return dist


def mean_var(dist):
    k = np.arange(len(dist))
    m = (k * dist).sum()
    return m, ((k - m) ** 2 * dist).sum()


def normal_dist(mean, var, size):
    """A normal curve with this mean and variance, discretised to 0..size-1."""
    k = np.arange(size)
    sd = np.sqrt(max(var, 1e-9))
    w = norm.cdf(k + 0.5, mean, sd) - norm.cdf(k - 0.5, mean, sd)
    return w / w.sum()


def widen(dist, factor):
    """Same mean, variance multiplied by `factor`. factor 1 = unchanged."""
    if factor == 1:
        return dist
    m, v = mean_var(dist)
    return normal_dist(m, factor * v, len(dist))


def nightly_distributions(nights, prob, batch_id, blocks):
    """For each hotel-night: the predicted distribution of cancelled rooms and the actual count.
    `nights` has one row per (booking, night) with columns row, hotel, night, is_canceled.
    blocks=True lets each block of identical bookings (same batch_id) cancel together."""
    t = nights.assign(p=prob.reindex(nights["row"]).to_numpy(), batch=batch_id.reindex(nights["row"]).to_numpy())
    out = []
    for (hotel, night), s in t.groupby(["hotel", "night"]):
        if blocks:
            b = s.groupby("batch").agg(p=("p", "mean"), size=("p", "size"))
            dist = count_distribution(b["p"].to_numpy(), b["size"].to_numpy())
        else:
            dist = count_distribution(s["p"].to_numpy())
        out.append({"hotel": hotel, "night": night, "actual": int(s["is_canceled"].sum()), "dist": dist})
    return out


def coverage(nightly, factor=1):
    """Share of nights whose actual count is inside the predicted 10%-90% range."""
    hits = []
    for r in nightly:
        cdf = np.cumsum(widen(r["dist"], factor))
        hits.append(np.searchsorted(cdf, 0.10) <= r["actual"] <= np.searchsorted(cdf, 0.90))
    return float(np.mean(hits))


def overbooking_level(dist, q):
    """Largest k such that P(cancelled rooms >= k) >= 1 - q (the newsvendor rule)."""
    at_least = np.cumsum(dist[::-1])[::-1]
    return int(np.flatnonzero(at_least >= 1 - q - 1e-12).max())


def night_costs(nightly, factor=None, ratios=(1, 2, 3, 4), dists=None):
    """Walked guests, empty rooms and cost per night for each cost ratio (walk cost : empty-room cost)."""
    rows = []
    for j, r in enumerate(nightly):
        dist = dists[j] if dists is not None else widen(r["dist"], factor)
        for ratio in ratios:
            k = overbooking_level(dist, 1 / (ratio + 1))
            walked, empty = max(k - r["actual"], 0), max(r["actual"] - k, 0)
            rows.append({"ratio": ratio, "hotel": r["hotel"], "night": r["night"], "level": k,
                         "walked": walked, "empty": empty, "cost": walked * ratio + empty})
    return pd.DataFrame(rows)


def bootstrap_share(costs, a, b, ratio, n=1000, seed=42):
    """Resample whole weeks of nights n times. Returns (% of resamples in which method `a` costs less than `b`,
    total saving of a over b). `costs` has columns method, ratio, hotel, night, cost (from night_costs)."""
    c = costs[(costs["ratio"] == ratio) & costs["method"].isin([a, b])]
    wide = c.pivot_table(index=["hotel", "night"], columns="method", values="cost").reset_index()
    wide["week"] = wide["night"].dt.to_period("W")
    weekly = wide.groupby("week")[[a, b]].sum()
    diff = (weekly[b] - weekly[a]).to_numpy()
    draws = np.random.default_rng(seed).integers(0, len(diff), size=(n, len(diff)))
    return 100 * float(np.mean(diff[draws].sum(axis=1) > 0)), float(diff.sum())
