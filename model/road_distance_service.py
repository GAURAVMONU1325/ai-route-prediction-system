import requests

API_KEY = "eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6IjU2ODY0ZjE5MzhmMDQ4OTE5ZGM3MWMyNDlmMjIwZDcwIiwiaCI6Im11cm11cjY0In0="


def get_road_distance(start, end):

    url = (
        "https://api.openrouteservice.org/v2/directions/driving-car"
    )

    headers = {
        "Authorization": API_KEY,
        "Content-Type": "application/json"
    }

    body = {
        "coordinates": [
            [
                start["longitude"],
                start["latitude"]
            ],
            [
                end["longitude"],
                end["latitude"]
            ]
        ]
    }

    response = requests.post(
        url,
        json=body,
        headers=headers
    )

    data = response.json()

    summary = data["routes"][0]["summary"]

    distance_km = (
        summary["distance"] / 1000
    )

    duration_minutes = (
        summary["duration"] / 60
    )

    return {
        "distance_km": round(
            distance_km,
            2
        ),
        "duration_minutes": round(
            duration_minutes,
            2
        )
    }