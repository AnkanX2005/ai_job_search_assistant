import re
from html import unescape

def clean_job_description(text: str) -> str:
    if not text:
        return ""

    # Decode HTML entities
    text = unescape(text)

    # Remove HTML tags
    text = re.sub(r"<.*?>", " ", text)

    # Remove excessive whitespace
    text = re.sub(r"\s+", " ", text)

    # Remove non-informative boilerplate phrases
    boilerplate = [
        "Equal Opportunity Employer",
        "Reasonable Accommodation",
        "Telework eligible"
    ]

    for phrase in boilerplate:
        text = text.replace(phrase, "")

    return text.strip()
