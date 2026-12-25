"""Truncate text to a maximum width, cutting at a word boundary when possible."""


def truncate(text: str, width: int, suffix: str = "...") -> str:
    """Return *text* truncated so the result, *suffix* included, is at most *width* characters.

    Text that already fits in *width* is returned unchanged. Raises ValueError
    if *text* is not a str, *width* is not an int, *suffix* is not a str, or
    *text* is too long and *width* is shorter than *suffix*.
    """
    if not isinstance(text, str):
        raise ValueError("text must be a str")
    if not isinstance(width, int) or isinstance(width, bool):
        raise ValueError("width must be an int")
    if not isinstance(suffix, str):
        raise ValueError("suffix must be a str")
    if len(text) <= width:
        return text
    if width < len(suffix):
        raise ValueError("width must be at least the length of the suffix")
    limit = width - len(suffix)
    head = text[:limit]
    space = head.rfind(" ")
    if space != -1:
        head = head[:space]
    head = head.rstrip(" ")
    return head + suffix
