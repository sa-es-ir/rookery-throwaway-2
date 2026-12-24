"""Convert text into a URL-friendly slug."""

import re


def slugify(text: str) -> str:
    """Return *text* lower-cased with runs of non-ASCII-alphanumerics turned into '-'.

    Leading and trailing '-' are stripped. Raises ValueError if *text* is not a str.
    """
    if not isinstance(text, str):
        raise ValueError("text must be a str")
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
