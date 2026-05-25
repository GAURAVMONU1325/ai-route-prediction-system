import random


def analyze_driver_performance(
    predicted_time,
    traffic_level,
    total_distance
):

    score = random.randint(70, 98)

    if score >= 90:
        performance = "Excellent"

    elif score >= 80:
        performance = "Good"

    else:
        performance = "Average"

    if traffic_level == "high":
        late_risk = "High"

    elif traffic_level == "medium":
        late_risk = "Medium"

    else:
        late_risk = "Low"

    if total_distance < 5:
        fuel_efficiency = "Excellent"

    elif total_distance < 15:
        fuel_efficiency = "Good"

    else:
        fuel_efficiency = "Average"

    return {
        "driver_score": score,
        "performance_level": performance,
        "late_delivery_risk": late_risk,
        "fuel_efficiency": fuel_efficiency
    }