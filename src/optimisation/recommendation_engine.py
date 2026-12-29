def generate_recommendations(hour, predicted_consumption, average_consumption):

    recommendations = []

    # High consumption
    if predicted_consumption > average_consumption * 1.5:
        recommendations.append(
            "Predicted consumption is unusually high. "
            "Review electricity usage during this period."
        )

    # Evening peak
    if 18 <= hour <= 21:
        recommendations.append(
            "Evening is a typical high-demand period. "
            "Consider shifting flexible electricity usage to another time."
        )

    # Morning peak
    elif 6 <= hour <= 9:
        recommendations.append(
            "Review simultaneous use of high-consumption appliances "
            "during morning hours."
        )

    # Normal consumption
    if not recommendations:
        recommendations.append(
            "Consumption appears within the usual range. "
            "Continue monitoring your usage pattern."
        )

    return recommendations