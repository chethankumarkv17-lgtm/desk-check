
def detect_rumour(claim: str) -> bool:

    suspicious_words = [
        "unconfirmed",
        "rumour",
        "rumor",
        "allegedly",
        "might happen",
        "could happen",
        "reportedly"
    ]

    text = claim.lower()

    for word in suspicious_words:
        if word in text:
            return True

    return False
