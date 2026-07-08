import re


def clean_text(text: str) -> str:
    """Clean extracted PDF text."""

    # Remove multiple spaces
    text = re.sub(r"[ \t]+", " ", text)

    # Remove multiple blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Remove page numbers like "123"
    text = re.sub(r"\n\s*\d+\s*\n", "\n", text)

    # Remove "Digitally signed..."
    text = re.sub(
        r"Digitally signed by.*?Signature Not Verified",
        "",
        text,
        flags=re.DOTALL,
    )

    # Remove REPORTABLE
    text = text.replace("REPORTABLE", "")

    # Strip spaces
    text = text.strip()

    return text