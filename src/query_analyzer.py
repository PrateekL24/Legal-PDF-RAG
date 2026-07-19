import re

def analyze_query(query: str):

    query = query.lower()

    analysis = {
        "tags": [],
        "boost_section": None,
        "section_filter": None
    }

    if "asi" in query:
        analysis["tags"].append("asi")

    if "waqf" in query:
        analysis["tags"].append("waqf")

    if "suit 5" in query:
        analysis["tags"].append("suit5")

    if "final" in query and "judgement" in query:
        analysis["tags"].append("final_judgement")
        analysis["boost_section"] = "PART Q"

    match = re.search(r"part\s+([a-z])", query)

    if match:
        analysis["section_filter"] = f"PART {match.group(1).upper()}"

    return analysis