import pandas as pd

# -----------------------------
# LOAD DATASET
# -----------------------------

df = pd.read_csv("data/trips.csv")

# -----------------------------
# CONVERT DATE COLUMN
# -----------------------------

df["date"] = pd.to_datetime(df["date"])

# -----------------------------
# TIME FEATURES
# -----------------------------

df["day_of_week"] = df["date"].dt.day_name()

df["day_number"] = df["date"].dt.weekday

df["is_weekend"] = df["day_number"].apply(
    lambda x: 1 if x >= 5 else 0
)

# -----------------------------
# EXTRACT HOUR
# -----------------------------

df["hour"] = df["visit_time"].str.split(":").str[0].astype(int)

# -----------------------------
# TRAFFIC ENCODING
# -----------------------------

traffic_mapping = {
    "Low": 1,
    "Medium": 2,
    "High": 3
}

df["traffic_encoded"] = df["traffic_level"].map(
    traffic_mapping
)

# -----------------------------
# DRIVER FEATURES
# -----------------------------

driver_visit_counts = df.groupby("driver_id")[
    "store_name"
].transform("count")

df["driver_total_visits"] = driver_visit_counts

# -----------------------------
# LOCATION FEATURES
# -----------------------------

location_visit_counts = df.groupby("store_name")[
    "driver_id"
].transform("count")

df["store_visit_frequency"] = location_visit_counts

# -----------------------------
# SAVE PROCESSED DATA
# -----------------------------

output_path = "data/processed_trips.csv"

df.to_csv(output_path, index=False)

# -----------------------------
# SUCCESS MESSAGE
# -----------------------------

print("Feature engineering completed!")
print(f"Processed dataset saved to: {output_path}")

print("\nSample Data:\n")

print(df.head())