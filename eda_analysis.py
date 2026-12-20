import pandas as pd

# Load cleaned dataset
data = pd.read_csv("Atlantic_France_Cleaned.csv")

# Convert date column
data["date"] = pd.to_datetime(
    data["date"],
    format="%d-%m-%Y"
)

print("--- BASIC DATASET INFORMATION ---")

print("Total records:", len(data))
print("Unique songs:", data["song"].nunique())
print("Unique artists:", data["artist"].nunique())
print("Date range:", data["date"].min(), "to", data["date"].max())


# 1. Popularity Analysis
print("\n--- POPULARITY ANALYSIS ---")

print(data["popularity"].describe())

print("\nTop 10 songs by popularity:")

top_songs = data.sort_values(
    by="popularity",
    ascending=False
)[["song", "artist", "popularity"]].head(10)

print(top_songs.to_string(index=False))


# 2. Explicit Content Analysis
print("\n--- EXPLICIT CONTENT ANALYSIS ---")

print(data["is_explicit"].value_counts())

print("\nExplicit content percentage:")

print(data["is_explicit"].value_counts(normalize=True) * 100)


# 3. Album Type Analysis
print("\n--- ALBUM TYPE ANALYSIS ---")

print(data["album_type"].value_counts())

print("\nAverage popularity by album type:")

print(
    data.groupby("album_type")["popularity"].mean()
)


# 4. Duration Analysis
print("\n--- SONG DURATION ANALYSIS ---")

data["duration_minutes"] = data["duration_ms"] / 60000

print(data["duration_minutes"].describe())


# 5. Rank Analysis
print("\n--- RANK ANALYSIS ---")

print("Average popularity by rank tier:")

data["rank_tier"] = pd.cut(
    data["position"],
    bins=[0, 10, 25, 50],
    labels=["Top 10", "Top 25", "Top 50"]
)

print(
    data.groupby("rank_tier", observed=False)["popularity"].mean()
)


print("\nEDA analysis completed successfully!")
# 6. CONTENT COMPLIANCE ANALYSIS

print("\n--- CONTENT COMPLIANCE ANALYSIS ---")

# Compare explicit and clean content
content_analysis = data.groupby("is_explicit").agg(
    total_records=("song", "count"),
    average_popularity=("popularity", "mean"),
    average_duration=("duration_ms", "mean"),
    unique_songs=("song", "nunique")
)

content_analysis["average_duration"] = (
    content_analysis["average_duration"] / 60000
)

print("\nExplicit vs Clean comparison:")
print(content_analysis)


# 7. ZERO DURATION INVESTIGATION

print("\n--- ZERO DURATION INVESTIGATION ---")

zero_duration = data[data["duration_ms"] == 0]

print("Records with zero duration:", len(zero_duration))

print("\nZero duration records:")
print(
    zero_duration[
        ["date", "position", "song", "artist", "popularity"]
    ].to_string(index=False)
)


# 8. ARTIST ANALYSIS

print("\n--- ARTIST ANALYSIS ---")

artist_analysis = data.groupby("artist").agg(
    total_chart_entries=("song", "count"),
    average_popularity=("popularity", "mean")
)

artist_analysis = artist_analysis.sort_values(
    by="total_chart_entries",
    ascending=False
)

print("\nTop 10 artists by chart entries:")
print(artist_analysis.head(10))


print("\nContent compliance analysis completed!")
