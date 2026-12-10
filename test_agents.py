
from pipeline.ingest import load_chunks
from pipeline.agents import run_analyst
from pipeline.citations import Claim, filter_claims

# Load source documents
chunks = load_chunks()

# Run analyst
results = run_analyst(chunks)

# Check expected results
assert results["total_claims"] == 16
assert len(results["verified"]) == 15
assert len(results["rejected"]) == 1
assert results["pass_rate"] == 15 / 16

# Check verified evidence quotes
for claim in results["verified"]:
    source_text = chunks[claim.chunk_id]["text"]
    assert claim.quote in source_text
    assert claim.quote != claim.text

# Extract text for the citation checker
text_chunks = {
    chunk_id: item["text"]
    for chunk_id, item in chunks.items()
}

# Check fabricated claim
fake_claim = Claim(
    text="Tesla doubled its revenue in 2025.",
    chunk_id="sample-0",
    quote="Tesla doubled its revenue in 2025."
)

kept, rejected, pass_rate = filter_claims(
    [fake_claim],
    text_chunks
)

assert len(kept) == 0
assert len(rejected) == 1
assert pass_rate == 0.0

print("ANALYST TESTS PASSED!")
print("Total claims:", results["total_claims"])
print("Verified claims:", len(results["verified"]))
print("Rejected claims:", len(results["rejected"]))
print("Pass rate:", results["pass_rate"])
print("Fabricated quote correctly rejected!")
