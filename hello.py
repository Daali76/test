"""Simple greeting helpers used by the sample tests."""


def greet(name: str) -> str:
    """Return a greeting for the given name."""
    cleaned = name.strip()
    if not cleaned:
        raise ValueError("name must not be empty")
    return f"Hello, {cleaned}!"


def add(a: int, b: int) -> int:
    """Return the sum of two integers."""
    return a + b
