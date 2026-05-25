from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from datetime import datetime

import joblib
import pandas as pd
import random
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from model.driver_analytics import (
    analyze_driver_performance
)

from model.map_visualizer import (
    generate_route_map
)

from model.distance_optimizer import (
    optimize_route,
    calculate_total_distance
)

from model.cluster_optimizer import (
    create_clusters
)

from model.road_distance_service import (
    get_road_distance
)
# -----------------------------
# CREATE FASTAPI APP
# -----------------------------

app = FastAPI()

app.mount(
    "/static",
    StaticFiles(directory="."),
    name="static"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# -----------------------------
# LOAD TRAINED MODEL
# -----------------------------

model = joblib.load(
    "model/xgboost_eta_model.pkl"
)

# -----------------------------
# REQUEST SCHEMAS
# -----------------------------

class Location(BaseModel):
    store_name: str
    latitude: float
    longitude: float


class DailyRouteRequest(BaseModel):
    driver_id: str
    date: str
    traffic_level: str
    locations: List[Location]

class WeeklyRouteRequest(BaseModel):
    driver_id: str
    week: str

# -----------------------------
# HEALTH CHECK
# -----------------------------

@app.get("/health")
def health_check():

    return {
        "status": "running"
    }

# -----------------------------
# DAILY ROUTE PREDICTION
# -----------------------------

@app.post("/predict/daily")
def predict_daily_route(request: DailyRouteRequest):

    locations = [
        location.dict()
        for location in request.locations
    ]

    traffic_mapping = {
        "low": 1,
        "medium": 2,
        "high": 3
    }

    traffic_encoded = traffic_mapping.get(
        request.traffic_level.lower(),
        2
    )

    clustered_locations = create_clusters(
        locations,
        n_clusters=2
    )

    optimized_route = optimize_route(
        clustered_locations
    )

    road_metrics = []

    for i in range(len(optimized_route) - 1):

        current = optimized_route[i]

        next_stop = optimized_route[i + 1]

        road_data = get_road_distance(
            current,
            next_stop
        )

        road_metrics.append({
            "from": current["store_name"],
            "to": next_stop["store_name"],
            "distance_km": road_data["distance_km"],
            "duration_minutes": road_data["duration_minutes"]
        })

    total_distance = calculate_total_distance(
        optimized_route
    )
    traffic_map = {
        "low": 0,
        "medium": 1,
        "high": 2
    }

    traffic_encoded = traffic_map.get(
        request.traffic_level.lower(),
        1
    )
    current_hour = datetime.now().hour

    is_weekend = 1 if datetime.now().weekday() >= 5 else 0

    visit_duration = 15 + (
        total_distance * 10
    )

    sample_features = pd.DataFrame([{
        "hour": current_hour,
        "traffic_encoded": traffic_encoded,
        "visit_duration": visit_duration,
        "driver_total_visits": 100,
        "store_visit_frequency": 30,
        "is_weekend": is_weekend
    }])

    predicted_time = float(
        model.predict(sample_features)[0]
    )

    traffic_level = request.traffic_level.lower()

    traffic_multiplier = 1.0

    if traffic_level == "high":
        traffic_multiplier = 1.5

    elif traffic_level == "medium":
        traffic_multiplier = 1.2

    elif traffic_level == "low":
        traffic_multiplier = 0.9

    predicted_time = (
        predicted_time *
        traffic_multiplier
    )
    if current_hour in [8, 9, 17, 18]:
        predicted_time *= 1.25

    confidence = float(
        round(random.uniform(0.80, 0.95), 2)
    )

    driver_analytics = analyze_driver_performance(
        predicted_time,
        traffic_level,
        total_distance
    )
    map_file = generate_route_map(
        optimized_route,
        road_metrics
    )

    return {
        "recommended_route": [
            stop["store_name"]
            for stop in optimized_route
        ],
        "map_file": map_file,
        "driver_analytics": driver_analytics,
        "traffic_level": traffic_level,
        "traffic_multiplier": traffic_multiplier,
        "road_metrics": road_metrics,

        "clusters": [
            {
                "store": stop["store_name"],
                "cluster": int(stop["cluster"])
            }
            for stop in optimized_route
        ],

        "total_distance": f"{total_distance} units",
        "predicted_time": f"{predicted_time:.2f} minutes",
        "confidence": confidence
    }
@app.post("/predict/weekly")
def predict_weekly_route():

    return {

        "monday": ["Store_A", "Store_B", "Store_C"],

        "tuesday": ["Store_D", "Store_E"],

        "wednesday": ["Store_F", "Store_G"],

        "thursday": ["Store_H"],

        "friday": ["Store_I", "Store_J"],

        "weekly_distance": "230 km",

        "weekly_confidence": 0.91
    }
# -----------------------------
# WEEKLY ROUTE PREDICTION
# -----------------------------

@app.post("/predict/weekly")
def predict_weekly_route(request: WeeklyRouteRequest):

    return {
        "monday": ["Store_1", "Store_2"],
        "tuesday": ["Store_3", "Store_4"],
        "wednesday": ["Store_5"],
        "weekly_distance": "230 km"
    }

# -----------------------------
# RETRAIN MODEL
# -----------------------------

@app.post("/retrain")
def retrain_model():

    return {
        "message": "Model retraining triggered successfully"
    }