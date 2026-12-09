
from pipeline.ingest import load_chunks
from pipeline.agents import run_analyst

# Load source documents
chunks = load_chunks()

# Run analyst
results = run_analyst(chunks)

# Verify results
assert results["total_claims"] == 3
assert len(results["verified"]) == 3
assert len(results["rejected"]) == 0
assert results["pass_rate"] == 1.0

print("ANALYST TEST PASSED!")
print("Total claims:", results["total_claims"])
print("Verified:", len(results["verified"]))
print("Rejected:", len(results["rejected"]))
print("Pass rate:", results["pass_rate"])
