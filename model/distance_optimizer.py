import math

# ---------------------------------
# CALCULATE DISTANCE
# ---------------------------------

def calculate_distance(lat1, lon1, lat2, lon2):

    return math.sqrt(
        (lat2 - lat1) ** 2 +
        (lon2 - lon1) ** 2
    )

# ---------------------------------
# NEAREST NEIGHBOR ROUTE OPTIMIZER
# ---------------------------------

def optimize_route(locations):

    if not locations:
        return []

    unvisited = locations.copy()

    optimized_route = []

    current = unvisited.pop(0)

    optimized_route.append(current)

    while unvisited:

        nearest = min(
            unvisited,
            key=lambda location:
            calculate_distance(
                current["latitude"],
                current["longitude"],
                location["latitude"],
                location["longitude"]
            )
        )

        optimized_route.append(nearest)

        unvisited.remove(nearest)

        current = nearest

    return optimized_route

# ---------------------------------
# TOTAL DISTANCE
# ---------------------------------

def calculate_total_distance(route):

    total_distance = 0

    for i in range(len(route) - 1):

        current = route[i]

        next_stop = route[i + 1]

        total_distance += calculate_distance(
            current["latitude"],
            current["longitude"],
            next_stop["latitude"],
            next_stop["longitude"]
        )

    return round(total_distance, 2)