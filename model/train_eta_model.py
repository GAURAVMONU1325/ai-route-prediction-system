import pandas as pd
import random
from xgboost import XGBRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
import joblib

# -----------------------------
# LOAD DATA
# -----------------------------

df = pd.read_csv("data/processed_trips.csv")

# -----------------------------
# CREATE SYNTHETIC TARGET
# -----------------------------

df["estimated_travel_time"] = (
    df["visit_duration"]
    + df["traffic_encoded"] * 10
    + df["driver_total_visits"] * 0.1
    + random.randint(5, 20)
)

# -----------------------------
# SELECT FEATURES
# -----------------------------

features = [
    "hour",
    "traffic_encoded",
    "visit_duration",
    "driver_total_visits",
    "store_visit_frequency",
    "is_weekend"
]

X = df[features]

y = df["estimated_travel_time"]

# -----------------------------
# TRAIN TEST SPLIT
# -----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# -----------------------------
# CREATE MODEL
# -----------------------------

model = XGBRegressor(
    n_estimators=100,
    max_depth=5,
    learning_rate=0.1,
    random_state=42
)

# -----------------------------
# TRAIN MODEL
# -----------------------------

model.fit(X_train, y_train)

# -----------------------------
# PREDICTIONS
# -----------------------------

predictions = model.predict(X_test)

# -----------------------------
# EVALUATE
# -----------------------------

mae = mean_absolute_error(
    y_test,
    predictions
)

print("\nModel Training Completed!")

print(f"\nMean Absolute Error: {mae:.2f}")

# -----------------------------
# SAVE MODEL
# -----------------------------

joblib.dump(
    model,
    "model/xgboost_eta_model.pkl"
)

print("\nModel saved successfully!")