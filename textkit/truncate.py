"""Truncate text to a maximum width."""


def truncate(text: str, width: int) -> str:
    """Return *text* truncated to at most *width* characters.

    Text that already fits is returned unchanged. Longer text is cut to
    ``width - 1`` characters followed by a single ellipsis (U+2026).
    When *width* is 1 and *text* is longer, the result is only the ellipsis.
    Raises ValueError if *text* is not a str, *width* is not a non-bool int,
    or *width* is less than 1.
    """
    if not isinstance(text, str):
        raise ValueError("text must be a str")
    if isinstance(width, bool) or not isinstance(width, int):
        raise ValueError("width must be an int")
    if width < 1:
        raise ValueError("width must be at least 1")
    if len(text) <= width:
        return text
    return text[:width - 1] + "…"
