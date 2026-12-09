
def compare_claims(previous_claims, current_claims):
    """
    Compare two claim versions using unique claim IDs.

    Returns added, kept, removed, and changed claims.
    """

    previous = {
        claim.claim_id: claim
        for claim in previous_claims
    }

    current = {
        claim.claim_id: claim
        for claim in current_claims
    }

    added = []
    kept = []
    removed = []
    changed = []

    # Check claims in the new version
    for claim_id, new_claim in current.items():

        if claim_id not in previous:
            added.append(new_claim)

        else:
            old_claim = previous[claim_id]

            if (
                old_claim.text != new_claim.text
                or old_claim.quote != new_claim.quote
                or old_claim.chunk_id != new_claim.chunk_id
            ):
                changed.append({
                    "claim_id": claim_id,
                    "before": old_claim,
                    "after": new_claim
                })

            else:
                kept.append(new_claim)

    # Check claims that disappeared
    for claim_id, old_claim in previous.items():

        if claim_id not in current:
            removed.append(old_claim)

    return {
        "added": added,
        "kept": kept,
        "removed": removed,
        "changed": changed
    }
