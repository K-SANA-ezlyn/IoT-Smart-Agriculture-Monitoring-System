def get_recommendation(soil, temp, water):

    recommendations = []

    if soil < 30:
        recommendations.append(
            "Activate irrigation immediately."
        )

    if temp > 35:
        recommendations.append(
            "High temperature detected. Consider cooling measures."
        )

    if water < 20:
        recommendations.append(
            "Refill water tank soon."
        )

    if not recommendations:
        recommendations.append(
            "Farm conditions are optimal."
        )

    return recommendations