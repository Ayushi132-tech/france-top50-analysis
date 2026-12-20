import pandas as pd

# Load dataset
data = pd.read_csv("Atlantic_France.csv")

# 1. Dataset dimensions
print("\n--- DATASET SHAPE ---")
print(data.shape)

# 2. Column names
print("\n--- COLUMN NAMES ---")
print(data.columns.tolist())

# 3. Data types
print("\n--- DATA TYPES ---")
print(data.dtypes)

# 4. Missing values
print("\n--- MISSING VALUES ---")
print(data.isnull().sum())

# 5. Duplicate records
print("\n--- DUPLICATE RECORDS ---")
print(data.duplicated().sum())

# 6. Basic statistical summary
print("\n--- STATISTICAL SUMMARY ---")
print(data.describe(include="all"))

# 7. First five records
print("\n--- FIRST FIVE RECORDS ---")
print(data.head())
# 8. Check missing song record
print("\n--- MISSING SONG RECORD ---")
print(data[data["song"].isnull()])


# 9. Display exact duplicate records
print("\n--- EXACT DUPLICATE RECORDS ---")
duplicates = data[data.duplicated(keep=False)]
print(duplicates.sort_values(by=["date", "position"]))


# 10. Check records per date
print("\n--- RECORDS PER DATE ---")
records_per_date = data.groupby("date").size()
print(records_per_date.describe())


# 11. Check dates with unexpected record counts
print("\n--- DATES WITH RECORD COUNTS OTHER THAN 50 ---")
print(records_per_date[records_per_date != 50])


# 12. Check date conversion
print("\n--- DATE CONVERSION CHECK ---")
converted_dates = pd.to_datetime(
    data["date"],
    format="%d-%m-%Y",
    errors="coerce"
)

print("Invalid dates:", converted_dates.isna().sum())
print("Earliest date:", converted_dates.min())
print("Latest date:", converted_dates.max())
# 13. Investigate unusual date
print("\n--- INVESTIGATION: 01-03-2025 ---")

march_data = data[data["date"] == "01-03-2025"].copy()

print("Total records:", len(march_data))

print("\nRecords by position:")
print(march_data["position"].value_counts().sort_index())

print("\nUnique positions:", march_data["position"].nunique())

print("\nDuplicate positions:")
print(
    march_data[
        march_data.duplicated(subset=["position"], keep=False)
    ].sort_values("position")
)

print("\nRecords per position:")
print(march_data.groupby("position").size().value_counts().sort_index())


# 14. Check missing song record details
print("\n--- MISSING SONG DETAILS ---")

missing_song = data[data["song"].isnull()]

print(
    missing_song[
        ["date", "position", "artist", "popularity",
         "duration_ms", "album_type", "is_explicit"]
    ].to_string(index=False)
)