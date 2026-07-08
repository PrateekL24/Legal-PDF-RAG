from sentence_transformers import CrossEncoder

# Simple rule-based query expansion

def expand_query(query: str) -> str:

    query = query.lower()

    expansions = {
        "judgement": "judgement judgment final order decree relief decision",
        "judgment": "judgement judgment final order decree relief decision",
        "asi": "archaeological survey of india excavation report",
        "temple": "mandir hindu religious structure shrine",
        "mosque": "babri masjid mosque islamic structure",
        "title": "ownership possession title rights",
    }

    expanded = query

    for key, value in expansions.items():
        if key in query:
            expanded += " " + value

    return expanded