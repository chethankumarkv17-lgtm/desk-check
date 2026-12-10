
def verify_source_metadata(chunks, claims):
    """
    Check whether research claims reference
    identifiable source metadata.
    """

    report = {}

    for chunk_id, item in chunks.items():

        source = item.get("source", "Unknown source")
        source_type = item.get("source_type", "Unknown type")

        report[chunk_id] = {
            "source": source,
            "source_type": source_type,
            "metadata_present": (
                source != "Unknown source"
                and source_type != "Unclassified"
            ),
            "linked_claims": 0,
            "status": "Needs review"
        }

    # Connect claims to their source chunks
    for claim in claims:

        chunk_id = claim.chunk_id

        if chunk_id in report:
            report[chunk_id]["linked_claims"] += 1

    # Assign transparent metadata status
    for item in report.values():

        if item["metadata_present"] and item["linked_claims"] > 0:
            item["status"] = "Metadata present"

        elif not item["metadata_present"]:
            item["status"] = "Missing metadata"

        else:
            item["status"] = "No linked claims"

    return report
