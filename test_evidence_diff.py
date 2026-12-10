from pipeline.agents import load_claims
from pipeline.citations import Claim
from pipeline.evidence_diff import compare_claims

claims = load_claims()

# Create an intentionally modified claim
changed_claim = Claim(
    text=claims[0].text + " [UPDATED]",
    chunk_id=claims[0].chunk_id,
    quote=claims[0].quote,
    claim_id=claims[0].claim_id
)

previous = claims[:3]

current = [
    changed_claim,
    claims[1],
    claims[3]
]

result = compare_claims(previous, current)

print("ADDED:", len(result["added"]))
print("KEPT:", len(result["kept"]))
print("REMOVED:", len(result["removed"]))
print("CHANGED:", len(result["changed"]))

# Verify added claim
assert result["added"][0]["claim_id"] == claims[3].claim_id

# Verify removed claim
assert result["removed"][0]["claim_id"] == claims[2].claim_id

# Verify kept claims
assert len(result["kept"]) == 1

# Verify changed claim
assert len(result["changed"]) == 1
assert "Claim text changed" in result["changed"][0]["changes"]
assert result["changed"][0]["severity"] == "Medium"
assert result["changed"][0]["review_status"] == "Needs review"

print("\nALL EVIDENCE INTELLIGENCE TESTS PASSED!")