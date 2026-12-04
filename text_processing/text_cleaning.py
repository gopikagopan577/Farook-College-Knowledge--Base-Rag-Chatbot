import re


def clean_text(text):
    """
    Clean extracted document text by removing
    unnecessary spaces and formatting.
    """

    if not text:
        return ""

    # Replace multiple spaces with a single space
    text = re.sub(r"[ \t]+", " ", text)

    # Remove excessive blank lines
    text = re.sub(r"\n\s*\n+", "\n\n", text)

    # Remove spaces at the beginning and end
    text = text.strip()

    return text