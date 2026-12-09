
from pipeline.rumours import assess_rumour, detect_rumour

# Test 1: Normal claim
result1 = detect_rumour("The company reported revenue growth.")
assert result1 is False

# Test 2: Suspicious wording
result2 = detect_rumour("This stock is a guaranteed profit.")
assert result2 is True

# Test 3: Missing evidence
result3 = detect_rumour(
    "The company will grow next year.",
    has_evidence=False
)
assert result3 is True

# Test 4: Empty claim
result4 = assess_rumour("")
assert result4 == ["Claim is empty."]

print("ALL RUMOUR TESTS PASSED!")
