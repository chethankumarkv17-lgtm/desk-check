
from pipeline.ingest import load_chunks
from pipeline.agents import load_claims
from pipeline.source_verification import verify_source_metadata

chunks = load_chunks()
claims = load_claims()

report = verify_source_metadata(chunks, claims)

# Basic checks
assert len(report) == 15

for chunk_id, item in report.items():
    assert item["source"] != "Unknown source"
    assert item["metadata_present"] is True

# Check claim linkage
linked_claims = sum(
    item["linked_claims"]
    for item in report.values()
)

assert linked_claims == len(claims)

print("SOURCE VERIFICATION TEST PASSED!")
print("Total source chunks:", len(report))
print("Linked claims:", linked_claims)

for source in report.values():
    print(
        source["source"],
        "|",
        source["status"],
        "| Linked claims:",
        source["linked_claims"]
    )
