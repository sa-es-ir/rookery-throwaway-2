"""Return the initials of each word in a name."""


def initials(name: str) -> str:
    """Return the first letter of each word in *name*, uppercased and joined.

    Words are separated by whitespace or hyphens. An empty string maps to the
    empty string. Raises ValueError if *name* is not a str.
    """
    if not isinstance(name, str):
        raise ValueError("name must be a str")
    return "".join(word[0].upper() for word in name.replace("-", " ").split())
