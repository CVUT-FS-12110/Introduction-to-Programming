"""Vlastní výjimka (část 4)."""


class ValidationError(Exception):
    """Raised when an input value is out of the allowed range."""

    def __init__(self, field: str, message: str):
        self.field = field
        self.message = message
        super().__init__(f"{field}: {message}")


def validate_age(age: int) -> int:
    """Return age if it is between 0 and 150, otherwise raise ValidationError."""
    if age < 0:
        raise ValidationError("age", "must be non-negative")
    if age > 150:
        raise ValidationError("age", "unreasonably high value")
    return age
