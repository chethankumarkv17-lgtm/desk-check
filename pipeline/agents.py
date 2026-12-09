
from pipeline.citations import Claim, filter_claims


def run_analyst(chunks: dict[str, str]):

    claims = []

    for chunk_id, source_text in chunks.items():

        # Ignore empty source documents
        if not source_text or not source_text.strip():
            continue

        # Create a claim linked to its original evidence
        claim = Claim(
            text=source_text.strip(),
            chunk_id=chunk_id,
            quote=source_text.strip()
        )

        claims.append(claim)

    # Verify every claim against its source
    kept, rejected, pass_rate = filter_claims(
        claims,
        chunks
    )

    # Return verification results
    return {
        "verified": kept,
        "rejected": rejected,
        "pass_rate": pass_rate,
        "total_claims": len(claims)
    }
