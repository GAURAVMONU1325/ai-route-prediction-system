import folium


def generate_route_map(
    optimized_route,
    road_metrics
):

    first_location = optimized_route[0]

    route_map = folium.Map(
        location=[
            first_location["latitude"],
            first_location["longitude"]
        ],
        zoom_start=12
    )

    # Add markers

    for stop in optimized_route:

        folium.Marker(
            [
                stop["latitude"],
                stop["longitude"]
            ],
            popup=stop["store_name"],
            tooltip=stop["store_name"]
        ).add_to(route_map)

    # Draw route lines

    coordinates = [
        (
            stop["latitude"],
            stop["longitude"]
        )
        for stop in optimized_route
    ]

    folium.PolyLine(
        coordinates,
        color="blue",
        weight=5,
        opacity=0.8
    ).add_to(route_map)

    # Save map

    route_map.save(
        "route_map.html"
    )

    return "route_map.html"