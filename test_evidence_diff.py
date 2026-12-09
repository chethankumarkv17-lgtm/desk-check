
from pipeline.citations import Claim
from pipeline.evidence_diff import compare_claims


# Previous version of claims
old_claims = [
    Claim("Tesla revenue declined.", "sample-0", "revenue declined", "TSLA-001"),
    Claim("Tesla income declined.", "sample-1", "income declined", "TSLA-002"),
    Claim("Tesla increased cash.", "sample-2", "cash increased", "TSLA-003"),
]

# Updated version of claims
new_claims = [
    Claim("Tesla revenue declined.", "sample-0", "revenue declined", "TSLA-001"),
    Claim("Tesla cash increased significantly.", "sample-2", "cash increased significantly", "TSLA-003"),
    Claim("Tesla energy storage grew.", "sample-3", "energy storage grew", "TSLA-004"),
]

result = compare_claims(old_claims, new_claims)

print("ADDED:", len(result["added"]))
print("KEPT:", len(result["kept"]))
print("REMOVED:", len(result["removed"]))
print("CHANGED:", len(result["changed"]))

assert len(result["added"]) == 1
assert len(result["kept"]) == 1
assert len(result["removed"]) == 1
assert len(result["changed"]) == 1

assert result["added"][0].claim_id == "TSLA-004"
assert result["removed"][0].claim_id == "TSLA-002"
assert result["changed"][0]["claim_id"] == "TSLA-003"

print("\nALL EVIDENCE DIFF TESTS PASSED!")
