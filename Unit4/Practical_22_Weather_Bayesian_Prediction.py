"""
Practical 22: Weather prediction using a simple probabilistic model.
Uses a small illustrative training dataset and a Naive Bayes-style model.
Run: python Practical_22_Weather_Bayesian_Prediction.py
"""

# Each record: (humidity category, temperature category, weather).
DATA = [
    ("high", "cool", "rainy"),
    ("high", "warm", "rainy"),
    ("medium", "cool", "cloudy"),
    ("medium", "warm", "sunny"),
    ("low", "warm", "sunny"),
    ("low", "hot", "sunny"),
    ("high", "hot", "rainy"),
    ("medium", "hot", "cloudy"),
    ("low", "cool", "cloudy"),
]


def train(records):
    """Build class counts and feature-value counts."""
    classes = {}
    feature_counts = {}
    for humidity, temperature, label in records:
        classes[label] = classes.get(label, 0) + 1
        for feature, value in (("humidity", humidity), ("temperature", temperature)):
            key = (label, feature, value)
            feature_counts[key] = feature_counts.get(key, 0) + 1
    return classes, feature_counts


def predict(humidity, temperature, records):
    """Predict class with Laplace-smoothed conditional probabilities."""
    classes, counts = train(records)
    total = len(records)
    labels = list(classes)
    humidity_values = {"low", "medium", "high"}
    temperature_values = {"cool", "warm", "hot"}
    scores = {}
    for label in labels:
        # Prior probability and smoothed likelihoods.
        score = classes[label] / total
        score *= (counts.get((label, "humidity", humidity), 0) + 1) / (classes[label] + len(humidity_values))
        score *= (counts.get((label, "temperature", temperature), 0) + 1) / (classes[label] + len(temperature_values))
        scores[label] = score
    return max(scores, key=scores.get), scores


if __name__ == "__main__":
    humidity = input("Humidity (low/medium/high): ").strip().lower()
    temperature = input("Temperature (cool/warm/hot): ").strip().lower()
    if humidity not in {"low", "medium", "high"} or temperature not in {"cool", "warm", "hot"}:
        print("Invalid category.")
    else:
        label, scores = predict(humidity, temperature, DATA)
        print("Class scores:", {k: round(v, 5) for k, v in scores.items()})
        print("Predicted weather:", label)
