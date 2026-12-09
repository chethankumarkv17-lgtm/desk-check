
from pipeline.ingest import load_chunks
from pipeline.agents import run_analyst
from pipeline.citations import Claim, filter_claims

# Test the analyst
chunks = load_chunks()
results = run_analyst(chunks)

assert results["total_claims"] == 3
assert len(results["verified"]) == 3
assert len(results["rejected"]) == 0
assert results["pass_rate"] == 1.0

# Check that evidence quotes are shorter than claims
for claim in results["verified"]:
    assert claim.quote != claim.text
    assert claim.quote in chunks[claim.chunk_id]

# Test a fabricated quote
fake_claim = Claim(
    text="Tesla doubled its profits in 2025.",
    chunk_id="sample-0",
    quote="profits doubled in 2025."
)

kept, rejected, pass_rate = filter_claims(
    [fake_claim],
    chunks
)

assert len(kept) == 0
assert len(rejected) == 1
assert pass_rate == 0.0

print("ANALYST TESTS PASSED!")
print("Verified claims:", len(results["verified"]))
print("Rejected claims:", len(results["rejected"]))
print("Pass rate:", results["pass_rate"])
print("Fabricated quote correctly rejected!")
