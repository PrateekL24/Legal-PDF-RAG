def analyze_query(query: str):

    query = query.lower()

    analysis = {
        "tags": [],
        "boost_last_pages": False
    }

    if "asi" in query:
        analysis["tags"].append("asi")

    if "waqf" in query:
        analysis["tags"].append("waqf")

    if "suit 5" in query:
        analysis["tags"].append("suit5")

    if "final" in query and "judgement" in query:
        analysis["tags"].append("final_judgement")
        analysis["boost_last_pages"] = True

    return analysis