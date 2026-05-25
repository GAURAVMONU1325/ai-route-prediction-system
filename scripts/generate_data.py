import pandas as pd
import random
from datetime import datetime, timedelta

# -----------------------------
# CONFIGURATION
# -----------------------------

NUM_DRIVERS = 10
NUM_LOCATIONS = 50
NUM_RECORDS = 1200

# Bangalore coordinate range
LAT_RANGE = (12.90, 13.10)
LON_RANGE = (77.50, 77.70)

# -----------------------------
# CREATE DRIVERS
# -----------------------------

drivers = [f"D{i}" for i in range(1, NUM_DRIVERS + 1)]

# -----------------------------
# CREATE STORE LOCATIONS
# -----------------------------

locations = []

for i in range(NUM_LOCATIONS):

    location = {
        "store_name": f"Store_{i+1}",
        "latitude": round(random.uniform(*LAT_RANGE), 6),
        "longitude": round(random.uniform(*LON_RANGE), 6)
    }

    locations.append(location)

# -----------------------------
# GENERATE TRIP RECORDS
# -----------------------------

records = []

start_date = datetime(2026, 5, 1)

for _ in range(NUM_RECORDS):

    driver = random.choice(drivers)

    location = random.choice(locations)

    trip_date = start_date + timedelta(
        days=random.randint(0, 30)
    )

    visit_hour = random.randint(8, 18)

    visit_minute = random.choice([0, 15, 30, 45])

    visit_time = f"{visit_hour:02}:{visit_minute:02}"

    visit_duration = random.randint(10, 40)

    traffic_level = random.choice([
        "Low",
        "Medium",
        "High"
    ])

    records.append({
        "driver_id": driver,
        "date": trip_date.strftime("%Y-%m-%d"),
        "store_name": location["store_name"],
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "visit_time": visit_time,
        "visit_duration": visit_duration,
        "traffic_level": traffic_level
    })

# -----------------------------
# CREATE DATAFRAME
# -----------------------------

df = pd.DataFrame(records)

# -----------------------------
# SAVE CSV
# -----------------------------

output_path = "data/trips.csv"

df.to_csv(output_path, index=False)

# -----------------------------
# SUCCESS MESSAGE
# -----------------------------

print("Dataset generated successfully!")
print(f"Total records: {len(df)}")
print(f"Saved to: {output_path}")