
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(
    page_title="France Top 50 Analysis",
    layout="wide"
)

st.title("France Top 50 Playlist Analysis")
st.caption("Audience Sensitivity, Content Compliance & Format Preference")

# Load dataset
@st.cache_data
def load_data():
    data = pd.read_csv("Atlantic_France_Cleaned.csv")
    data["date"] = pd.to_datetime(
        data["date"], dayfirst=True, errors="coerce"
    )
    data["duration_min"] = data["duration_ms"] / 60000
    data["album_type"] = data["album_type"].astype(str).str.lower().str.strip()
    data["is_explicit"] = (
        data["is_explicit"].astype(str).str.lower().str.strip()
        .map({"true": True, "false": False, "1": True, "0": False})
    )
    data["position"] = pd.to_numeric(data["position"], errors="coerce")
    data["popularity"] = pd.to_numeric(data["popularity"], errors="coerce")
    data["total_tracks"] = pd.to_numeric(data["total_tracks"], errors="coerce")
    return data

try:
    df = load_data()
except Exception as error:
    st.error(f"Dataset load nahi hua: {error}")
    st.stop()

st.success(f"Dataset loaded: {len(df):,} rows")

# Sidebar filters
st.sidebar.header("Analysis Filters")

valid_dates = df["date"].dropna()

if not valid_dates.empty:
    date_range = st.sidebar.date_input(
        "Date range",
        value=(valid_dates.min().date(), valid_dates.max().date()),
        min_value=valid_dates.min().date(),
        max_value=valid_dates.max().date()
    )
else:
    date_range = ()

rank_tier = st.sidebar.selectbox(
    "Playlist rank",
    ["Top 10", "Top 25", "Top 50"]
)

explicit_filter = st.sidebar.selectbox(
    "Explicit content",
    ["All", "Explicit only", "Clean only"]
)

album_filter = st.sidebar.selectbox(
    "Album type",
    ["All", "single", "album"]
)

filtered = df.copy()

if len(date_range) == 2:
    start_date, end_date = date_range
    filtered = filtered[
        filtered["date"].dt.date.between(start_date, end_date)
    ]

rank_limit = {"Top 10": 10, "Top 25": 25, "Top 50": 50}[rank_tier]
filtered = filtered[filtered["position"] <= rank_limit]

if explicit_filter == "Explicit only":
    filtered = filtered[filtered["is_explicit"] == True]
elif explicit_filter == "Clean only":
    filtered = filtered[filtered["is_explicit"] == False]

if album_filter != "All":
    filtered = filtered[filtered["album_type"] == album_filter]

st.subheader("Key Performance Indicators")

k1, k2, k3, k4 = st.columns(4)

k1.metric("Filtered tracks", f"{len(filtered):,}")

avg_popularity = filtered["popularity"].mean()
k2.metric(
    "Average popularity",
    f"{avg_popularity:.1f}" if pd.notna(avg_popularity) else "N/A"
)

avg_duration = filtered["duration_min"].mean()
k3.metric(
    "Average duration",
    f"{avg_duration:.2f} min" if pd.notna(avg_duration) else "N/A"
)

known_explicit = filtered["is_explicit"].dropna()
explicit_share = (
    known_explicit.mean() * 100 if len(known_explicit) else None
)
k4.metric(
    "Explicit content share",
    f"{explicit_share:.1f}%" if explicit_share is not None else "N/A"
)

st.caption(
    "KPIs and charts below use the selected filters. "
    "Explicit share excludes records with an unknown explicit flag."
)

st.divider()
st.subheader("Content and Format Analysis")

left, right = st.columns(2)

with left:
    explicit_data = filtered["is_explicit"].map({
        True: "Explicit",
        False: "Clean"
    }).fillna("Unknown").value_counts().rename_axis("Content type").reset_index(name="Tracks")

    fig = px.pie(
        explicit_data,
        names="Content type",
        values="Tracks",
        title="Explicit vs Clean Tracks",
        hole=0.4
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    album_data = (
        filtered["album_type"].value_counts()
        .rename_axis("Album type")
        .reset_index(name="Tracks")
    )

    fig = px.bar(
        album_data,
        x="Album type",
        y="Tracks",
        title="Single vs Album Distribution",
        color="Album type"
    )
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Song Duration Analysis")

duration_data = filtered.dropna(subset=["duration_min"])

if not duration_data.empty:
    fig = px.histogram(
        duration_data,
        x="duration_min",
        nbins=30,
        title="Distribution of Song Durations",
        labels={"duration_min": "Duration (minutes)"}
    )
    st.plotly_chart(fig, use_container_width=True)

    fig = px.scatter(
        duration_data,
        x="duration_min",
        y="popularity",
        color="album_type",
        hover_data=["song", "artist", "position"],
        title="Song Duration vs Popularity"
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("Selected filters ke liye duration data available nahi hai.")

st.subheader("Album Size Analysis")

album_size_data = filtered.dropna(
    subset=["total_tracks", "popularity"]
)

if not album_size_data.empty:
    fig = px.scatter(
        album_size_data,
        x="total_tracks",
        y="popularity",
        color="album_type",
        hover_data=["song", "artist"],
        title="Album Size vs Track Popularity",
        labels={
            "total_tracks": "Tracks in Album",
            "popularity": "Popularity"
        }
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("Album size analysis ke liye sufficient data nahi hai.")

st.subheader("Data Quality")

quality = pd.DataFrame({
    "Column": filtered.columns,
    "Missing values": filtered.isna().sum().values
})
st.dataframe(quality, use_container_width=True, hide_index=True)

st.subheader("Filtered Dataset Preview")
st.dataframe(filtered.head(100), use_container_width=True)
