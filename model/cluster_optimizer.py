import pandas as pd
from sklearn.cluster import KMeans


def create_clusters(locations, n_clusters=2):

    if len(locations) < n_clusters:
        n_clusters = len(locations)

    df = pd.DataFrame(locations)

    kmeans = KMeans(
        n_clusters=n_clusters,
        random_state=42
    )

    df["cluster"] = kmeans.fit_predict(
        df[["latitude", "longitude"]]
    )

    return df.to_dict(orient="records")