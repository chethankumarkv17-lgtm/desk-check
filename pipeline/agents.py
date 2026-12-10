
import json
from pathlib import Path

from pipeline.citations import Claim, filter_claims


def load_claims(claims_path="claims/claims.json"):
    """Load independently written claims from JSON."""

    path = Path(claims_path)

    data = json.loads(
        path.read_text(encoding="utf-8")
    )

    claims = []

    for item in data:
        claim = Claim(
            text=item["text"],
            chunk_id=item["chunk_id"],
            quote=item["quote"],
            claim_id=item["claim_id"]
        )

        claims.append(claim)

    return claims


def run_analyst(chunks: dict):

    claims = load_claims()

    # Extract text from metadata dictionaries
    text_chunks = {
        chunk_id: (
            item["text"] if isinstance(item, dict) else item
        )
        for chunk_id, item in chunks.items()
    }

    kept, rejected, pass_rate = filter_claims(
        claims,
        text_chunks
    )

    return {
        "verified": kept,
        "rejected": rejected,
        "pass_rate": pass_rate,
        "total_claims": len(claims)
    }
