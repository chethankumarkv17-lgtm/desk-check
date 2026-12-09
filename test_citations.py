
from pipeline.citations import Claim, verify_claim, filter_claims


chunks = {
    "tesla-001": "Tesla reported revenue growth in 2025.",
    "apple-001": "Apple launched a new product in 2025."
}


claims = [
    Claim("Tesla had revenue growth.", "tesla-001", "revenue growth"),
    Claim("Apple launched a product.", "apple-001", "launched a new product"),
    Claim("Tesla doubled revenue.", "tesla-001", "doubled its revenue"),
    Claim("Google launched a product.", "google-001", "launched a product")
]


kept, rejected, pass_rate = filter_claims(claims, chunks)

print("VERIFIED CLAIMS:", len(kept))
print("REJECTED CLAIMS:", len(rejected))
print("PASS RATE:", pass_rate)


print("\n--- EXTRA TESTS ---")

empty_quote = Claim("Empty evidence test", "tesla-001", "")

print("Empty quote:", verify_claim(empty_quote, chunks))

_, _, empty_rate = filter_claims([], chunks)

print("Empty list pass rate:", empty_rate)

invalid_source = Claim("Unknown source test", "unknown-001", "some evidence")

print("Invalid source:", verify_claim(invalid_source, chunks))
