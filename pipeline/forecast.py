
def calculate_brier_score(predictions):
    """
    Calculate Brier score for binary outcomes.

    Each prediction contains:
    probability: forecast probability between 0 and 1
    outcome: actual outcome (1 or 0)
    """
    if not predictions:
        return None

    total = 0

    for prediction in predictions:
        probability = prediction["probability"]
        outcome = prediction["outcome"]

        if not 0 <= probability <= 1:
            raise ValueError("Probability must be between 0 and 1.")

        if outcome not in (0, 1):
            raise ValueError("Outcome must be 0 or 1.")

        total += (probability - outcome) ** 2

    return total / len(predictions)


def get_demo_forecast():
    """Return a controlled example forecast and test outcomes."""

    predictions = [
        {"probability": 0.70, "outcome": 1},
        {"probability": 0.60, "outcome": 1},
        {"probability": 0.40, "outcome": 0},
        {"probability": 0.80, "outcome": 0},
        {"probability": 0.55, "outcome": 1},
    ]

    return {
        "probability": 0.58,
        "horizon": "4 weeks",
        "claim_ids": ["TSLA-001", "TSLA-002", "TSLA-003"],
        "predictions": predictions,
        "brier_score": calculate_brier_score(predictions)
    }
