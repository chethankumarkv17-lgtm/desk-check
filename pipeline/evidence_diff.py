
def compare_claims(previous_claims, current_claims):
    """
    Compare two claim versions using unique claim IDs.

    Detects added, kept, removed, and modified claims.
    Explains exactly which fields changed.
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
            added.append({
                "claim_id": claim_id,
                "claim": new_claim,
                "review_status": "Needs review"
            })

        else:
            old_claim = previous[claim_id]

            changes = []

            if old_claim.text != new_claim.text:
                changes.append("Claim text changed")

            if old_claim.quote != new_claim.quote:
                changes.append("Evidence quote changed")

            if old_claim.chunk_id != new_claim.chunk_id:
                changes.append("Source document changed")

            if changes:
                changed.append({
                    "claim_id": claim_id,
                    "before": old_claim,
                    "after": new_claim,
                    "changes": changes,
                    "severity": (
                        "High" if len(changes) >= 2 else "Medium"
                    ),
                    "review_status": "Needs review"
                })

            else:
                kept.append(new_claim)

    # Check claims that disappeared
    for claim_id, old_claim in previous.items():

        if claim_id not in current:
            removed.append({
                "claim_id": claim_id,
                "claim": old_claim,
                "review_status": "Needs review"
            })

    return {
        "added": added,
        "kept": kept,
        "removed": removed,
        "changed": changed
    }
