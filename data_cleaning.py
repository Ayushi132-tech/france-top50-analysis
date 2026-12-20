import pandas as pd

# Load original dataset
data = pd.read_csv("Atlantic_France.csv")

print("Original dataset shape:", data.shape)

# Convert date into datetime format
data["date"] = pd.to_datetime(
    data["date"],
    format="%d-%m-%Y"
)

# Remove exact duplicate records
cleaned_data = data.drop_duplicates().copy()

print("\nExact duplicate rows removed:",
      len(data) - len(cleaned_data))

# Check missing song values
print("\nMissing song values:",
      cleaned_data["song"].isnull().sum())

# Check remaining duplicate records
print("\nRemaining duplicate rows:",
      cleaned_data.duplicated().sum())

# Check records per date
records_per_date = cleaned_data.groupby("date").size()

print("\nRecords per date:")
print(records_per_date.describe())

print("\nDates with records other than 50:")
print(records_per_date[records_per_date != 50])

# Save cleaned dataset
cleaned_data.to_csv(
    "Atlantic_France_Cleaned.csv",
    index=False,
    date_format="%d-%m-%Y"
)

print("\nCleaned dataset shape:", cleaned_data.shape)

print("\nCleaned dataset saved successfully!")
# Investigate remaining records for March 1, 2025

print("\n--- MARCH 1 INVESTIGATION ---")

march_data = cleaned_data[
    cleaned_data["date"] == "2025-03-01"
]

print("Total records:", len(march_data))

print("\nPosition frequency:")
print(
    march_data["position"]
    .value_counts()
    .sort_index()
)

print("\nMissing positions:")

all_positions = set(range(1, 51))
existing_positions = set(march_data["position"])

print(sorted(all_positions - existing_positions))

print("\nPositions outside Top 50:")

print(
    march_data[
        ~march_data["position"].between(1, 50)
    ][["position", "song", "artist"]]
)
# Check repeated positions on March 1, 2025

print("\n--- REPEATED POSITION INVESTIGATION ---")

repeated_positions = (
    march_data[
        march_data.duplicated(
            subset=["position"],
            keep=False
        )
    ]
    .sort_values("position")
)

print(
    repeated_positions[
        ["position", "song", "artist", "popularity",
         "duration_ms", "album_type"]
    ].to_string(index=False)
)


# Count repeated positions
print("\nRepeated position count:")

print(
    march_data["position"]
    .value_counts()
    .gt(1)
    .sum()
)


# Check whether repeated positions have different songs
print("\nUnique songs per position:")

print(
    march_data.groupby("position")["song"]
    .nunique()
    .loc[lambda x: x > 1]
)
# Compare repeated songs and their metadata

print("\n--- SONG METADATA COMPARISON ---")

comparison = (
    march_data.groupby("position")
    .agg(
        record_count=("song", "size"),
        unique_songs=("song", "nunique"),
        unique_artists=("artist", "nunique"),
        unique_popularity=("popularity", "nunique"),
        unique_duration=("duration_ms", "nunique")
    )
)

print(comparison[comparison["record_count"] > 1].to_string())

# Check whether all records belong to two distinct groups
print("\n--- DATE RECORD SUMMARY ---")

print("Total records:", len(march_data))
print("Unique songs:", march_data["song"].nunique())
print("Unique artists:", march_data["artist"].nunique())
print("Unique album covers:", march_data["album_cover_url"].nunique())
print("\n--- ORIGINAL MARCH 1 ROW ORDER ---")

march_original = data[
    data["date"] == pd.Timestamp("2025-03-01")
].copy()

march_original["original_row"] = march_original.index

print(
    march_original[
        ["original_row", "position", "song", "artist"]
    ].to_string(index=False)
)
# Compare the two original March 1 chart groups

first_group = march_original.iloc[:50]
second_group = march_original.iloc[50:]

print("\n--- GROUP COMPARISON ---")

print("First group records:", len(first_group))
print("Second group records:", len(second_group))

print(
    "Same songs in both groups:",
    set(first_group["song"].dropna())
    == set(second_group["song"].dropna())
)

print(
    "Same positions in both groups:",
    set(first_group["position"])
    == set(second_group["position"])
)
# FINAL DATA VALIDATION

print("\n--- FINAL DATA VALIDATION ---")

# 1. Check dataset shape
print("\nFinal dataset shape:")
print(cleaned_data.shape)

# 2. Check duplicate rows
print("\nRemaining duplicate rows:")
print(cleaned_data.duplicated().sum())

# 3. Check missing values
print("\nMissing values in each column:")
print(cleaned_data.isnull().sum())

# 4. Check date validity
print("\nInvalid dates:")
print(cleaned_data["date"].isnull().sum())

# 5. Check position range
print("\nPositions outside Top 50:")
print(
    cleaned_data[
        (cleaned_data["position"] < 1) |
        (cleaned_data["position"] > 50)
    ].shape[0]
)

# 6. Check records per date
records_per_date = cleaned_data.groupby("date").size()

print("\nNumber of dates:", len(records_per_date))

print("\nDates with records other than 50:")
print(records_per_date[records_per_date != 50])

# 7. Final status
print("\n--- VALIDATION SUMMARY ---")

if cleaned_data.duplicated().sum() == 0:
    print("PASS: No exact duplicate rows remain.")
else:
    print("CHECK: Duplicate rows still exist.")

if cleaned_data["date"].isnull().sum() == 0:
    print("PASS: All dates are valid.")
else:
    print("CHECK: Invalid dates found.")

if (
    (cleaned_data["position"] >= 1) &
    (cleaned_data["position"] <= 50)
).all():
    print("PASS: All positions are within Top 50.")
else:
    print("CHECK: Invalid chart positions found.")

print("\nValidation completed.")