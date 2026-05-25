import pandas as pd
from sklearn.cluster import KMeans
from math import radians, sin, cos, sqrt, atan2

# -----------------------------
# LOAD DATA
# -----------------------------

df = pd.read_csv("data/processed_trips.csv")

# -----------------------------
# REMOVE DUPLICATE STORES
# -----------------------------

locations_df = df[
    ["store_name", "latitude", "longitude"]
].drop_duplicates()

# -----------------------------
# APPLY KMEANS CLUSTERING
# -----------------------------

kmeans = KMeans(
    n_clusters=5,
    random_state=42
)

locations_df["cluster"] = kmeans.fit_predict(
    locations_df[["latitude", "longitude"]]
)

# -----------------------------
# HAVERSINE DISTANCE FUNCTION
# -----------------------------

def haversine(lat1, lon1, lat2, lon2):

    R = 6371  # Earth radius in km

    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)

    a = (
        sin(dlat / 2) ** 2
        + cos(radians(lat1))
        * cos(radians(lat2))
        * sin(dlon / 2) ** 2
    )

    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    return R * c

# -----------------------------
# NEAREST NEIGHBOR ROUTE
# -----------------------------

def nearest_neighbor_route(locations):

    if len(locations) == 0:
        return []

    unvisited = locations.copy()

    route = [unvisited.pop(0)]

    while unvisited:

        current = route[-1]

        nearest = min(
            unvisited,
            key=lambda x: haversine(
                current["latitude"],
                current["longitude"],
                x["latitude"],
                x["longitude"]
            )
        )

        route.append(nearest)

        unvisited.remove(nearest)

    return route

# -----------------------------
# SAMPLE ROUTE GENERATION
# -----------------------------

sample_locations = locations_df.head(10).to_dict(
    orient="records"
)

optimized_route = nearest_neighbor_route(
    sample_locations
)

# -----------------------------
# DISPLAY RESULTS
# -----------------------------

print("\nOptimized Route:\n")

for idx, stop in enumerate(optimized_route, start=1):

    print(
        f"{idx}. {stop['store_name']} "
        f"(Cluster {stop['cluster']})"
    )