
def assess_rumour(claim: str, has_evidence: bool = True) -> list[str]:
    """
    Identify warning signs in a claim.
    Returns a list of reasons why the claim needs further checking.
    """

    warnings = []

    if not claim or not claim.strip():
        return ["Claim is empty."]

    text = claim.lower()

    suspicious_words = [
        "unconfirmed",
        "rumour",
        "rumor",
        "allegedly",
        "reportedly",
        "might happen",
        "could happen",
        "guaranteed profit",
        "sure shot",
        "100% return",
        "secret tip"
    ]

    for word in suspicious_words:
        if word in text:
            warnings.append(f"Contains suspicious wording: '{word}'")

    if not has_evidence:
        warnings.append("No supporting evidence provided.")

    return warnings


def detect_rumour(claim: str, has_evidence: bool = True) -> bool:
    """Return True when a claim has warning signs."""
    return len(assess_rumour(claim, has_evidence)) > 0
