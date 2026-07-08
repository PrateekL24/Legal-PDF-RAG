import re


def extract_section(text: str) -> str:

    patterns = [
        r"PART\s+[A-Z]+",
        r"J\s*U\s*D\s*G\s*M\s*E\s*N\s*T",
        r"ORDER",
        r"CONCLUSION",
        r"INDEX",
        r"APPENDIX\s+[A-ZIVX]+",
        r"CHAPTER\s+\d+",
        r"[A-Z]\.\s+[A-Za-z ].+",
    ]

    for pattern in patterns:

        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            return match.group().replace("\n", " ").strip()

    return "Unknown"