
from dataclasses import dataclass


@dataclass
class Claim:
    text: str
    chunk_id: str
    quote: str
    claim_id: str = ""


def verify_claim(claim: Claim, chunks: dict[str, str]) -> bool:

    source = chunks.get(claim.chunk_id)

    if source is None:
        return False

    if not claim.quote.strip():
        return False

    return claim.quote.strip() in source


def filter_claims(claims: list[Claim], chunks: dict[str, str]):

    kept = []
    rejected = []

    for claim in claims:

        if verify_claim(claim, chunks):
            kept.append(claim)
        else:
            rejected.append(claim)

    pass_rate = len(kept) / len(claims) if claims else 0.0

    return kept, rejected, pass_rate
