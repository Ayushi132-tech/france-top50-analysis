import pandas as pd
import plotly.express as px

# Load cleaned dataset
data = pd.read_csv("Atlantic_France_Cleaned.csv")

# Convert duration into minutes
data["duration_minutes"] = data["duration_ms"] / 60000


# 1. Explicit vs Clean Popularity
content_popularity = data.groupby("is_explicit")[
    "popularity"
].mean().reset_index()

content_popularity["content_type"] = (
    content_popularity["is_explicit"]
    .map({True: "Explicit", False: "Clean"})
)

fig1 = px.bar(
    content_popularity,
    x="content_type",
    y="popularity",
    title="Average Popularity: Explicit vs Clean Content",
    labels={
        "content_type": "Content Type",
        "popularity": "Average Popularity"
    }
)

fig1.show()


# 2. Album Type Distribution
album_counts = data["album_type"].value_counts().reset_index()

album_counts.columns = ["album_type", "count"]

fig2 = px.pie(
    album_counts,
    names="album_type",
    values="count",
    title="Distribution of Album Types"
)

fig2.show()


# 3. Song Duration Distribution
fig3 = px.histogram(
    data,
    x="duration_minutes",
    nbins=30,
    title="Distribution of Song Durations",
    labels={"duration_minutes": "Duration (Minutes)"}
)

fig3.show()


# 4. Top 10 Artists by Chart Entries
top_artists = (
    data.groupby("artist")
    .size()
    .reset_index(name="chart_entries")
    .sort_values("chart_entries", ascending=False)
    .head(10)
)

fig4 = px.bar(
    top_artists,
    x="artist",
    y="chart_entries",
    title="Top 10 Artists by Chart Entries"
)

fig4.show()


print("All visualizations generated successfully!")