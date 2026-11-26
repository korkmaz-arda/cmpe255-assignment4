"""Knowledge explorer for the KDD project (notebook step 7). Run from the repository root:

    streamlit run kdd/app/explorer.py

Reads the files the notebook exports to kdd/app/: genres.csv, rules.csv, subgroups.csv.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

HERE = Path(__file__).resolve().parent
st.set_page_config(page_title="Genre explorer", layout="wide")


@st.cache_data
def load():
    return (pd.read_csv(HERE / "genres.csv", index_col=0), pd.read_csv(HERE / "rules.csv"),
            pd.read_csv(HERE / "subgroups.csv"))


genres, rules, subgroups = load()
FEATURES = ["danceability", "energy", "loudness", "speechiness", "acousticness", "instrumentalness", "liveness",
            "valence", "tempo", "log_minutes"]

st.title("What the audio says about 114 Spotify genres")
st.caption("Knowledge mined in the KDD notebook (kdd/kdd_spotify_tracks.ipynb). Patterns describe 1,000 tracks per "
           "genre as collected from the Spotify API in 2022; they are associations, not rules of music.")
map_tab, rules_tab, pop_tab = st.tabs(["Genre map", "Characteristics that go together", "What popular songs look like"])

with map_tab:
    genre = st.selectbox("Genre", sorted(genres.index), index=sorted(genres.index).index("rock"))
    g = genres.loc[genre]
    c1, c2 = st.columns([3, 2])
    with c1:
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.scatter(genres["PC1"], genres["PC2"], c=genres["cluster"], cmap="tab20", s=25)
        for name, r in genres.iterrows():
            ax.annotate(name, (r["PC1"], r["PC2"]), fontsize=6, alpha=0.6)
        ax.scatter([g["PC1"]], [g["PC2"]], s=200, facecolors="none", edgecolors="red", linewidths=2)
        ax.set(xlabel="PC1: calm and acoustic (right) vs loud and energetic (left)", ylabel="PC2", title="Genre map")
        st.pyplot(fig)
    with c2:
        st.metric("Data-driven cluster", f"C{g['cluster']}: {g['cluster_label']}")
        st.caption(g["cluster_name"].split(": ", 1)[1])
        st.write(f"**Human family:** {g['family']}")
        st.write(f"**Nearest genres by sound:** {g['neighbours']}")
        st.write(f"**Stays in its cluster in {g['stability']:.0%} of resamples**")
        st.write("**Other genres in the same cluster:** " + ", ".join(genres.index[(genres["cluster"] == g["cluster"]) & (genres.index != genre)]))
        typical = genres[FEATURES].median()
        compare = pd.DataFrame({genre: g[FEATURES], "typical genre": typical}).round(2)
        st.dataframe(compare)

with rules_tab:
    st.write("Rules: when a track has the characteristics on the left, it usually also has the one on the right. "
             "Support = share of songs the rule covers; confidence = how often the right side holds when the left does; "
             "lift = how many times more often than for songs in general. 'Held-out lift' = the lift on artists the rule "
             "was not found on.")
    min_lift = st.slider("Minimum lift", 1.5, 8.0, 2.0, 0.5)
    shown = rules[rules["lift"] >= min_lift].sort_values("lift", ascending=False)
    st.dataframe(shown[["rule", "support", "confidence", "lift"] + [c for c in ["held-out lift", "holds on held-out artists"] if c in shown]].round(3),
                 hide_index=True)

with pop_tab:
    st.write("Kinds of songs that are more (or less) often in the top quarter of popularity within their own genre. "
             "Lift = how many times the usual rate (1 = no difference). WRAcc weighs that difference by the group's size. "
             "Only a few groups were checked on held-out artists (artists not used to find them).")
    confirmed = st.checkbox("Only groups confirmed on held-out artists", value=True)
    view = subgroups[subgroups["holds on held-out artists"] == True] if confirmed else subgroups
    n = st.slider("Show top", 5, 30, 10)
    st.subheader("More often popular")
    st.dataframe(view[view["lift"] > 1].sort_values("lift", ascending=False).head(n).round(3), hide_index=True)
    st.subheader("Less often popular")
    st.dataframe(view[view["lift"] < 1].sort_values("lift").head(n).round(3), hide_index=True)
