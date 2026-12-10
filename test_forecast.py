
from pipeline.forecast import (
    calculate_brier_score,
    get_demo_forecast
)

forecast = get_demo_forecast()

assert forecast["probability"] == 0.58
assert forecast["horizon"] == "4 weeks"
assert forecast["brier_score"] is not None

assert calculate_brier_score([]) is None

print("FORECAST TEST PASSED!")
print("Demo probability:", forecast["probability"])
print("Brier score:", round(forecast["brier_score"], 4))
