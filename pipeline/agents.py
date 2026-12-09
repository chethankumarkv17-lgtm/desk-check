
import re

from pipeline.citations import Claim, filter_claims


def extract_sentences(source_text: str) -> list[str]:
    """Split a source document into individual sentences."""

    sentences = re.split(r"(?<=[.!?])\s+", source_text.strip())

    return [
        sentence.strip()
        for sentence in sentences
        if len(sentence.split()) >= 3
    ]


def make_evidence_quote(sentence: str) -> str:
    """Select a shorter phrase from the end of a sentence."""

    words = sentence.split()

    quote_length = min(4, len(words) - 1)

    return " ".join(words[-quote_length:])


def run_analyst(chunks: dict[str, str]):

    claims = []

    for chunk_id, source_text in chunks.items():

        if not source_text or not source_text.strip():
            continue

        sentences = extract_sentences(source_text)

        for sentence in sentences:

            quote = make_evidence_quote(sentence)

            claim = Claim(
                text=sentence,
                chunk_id=chunk_id,
                quote=quote
            )

            claims.append(claim)

    kept, rejected, pass_rate = filter_claims(
        claims,
        chunks
    )

    return {
        "verified": kept,
        "rejected": rejected,
        "pass_rate": pass_rate,
        "total_claims": len(claims)
    }
