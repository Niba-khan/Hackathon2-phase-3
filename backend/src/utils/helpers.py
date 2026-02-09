from datetime import datetime
from typing import Optional
import uuid


def generate_uuid() -> str:
    """
    Generate a UUID string.
    """
    return str(uuid.uuid4())


def get_current_timestamp() -> datetime:
    """
    Get the current UTC timestamp.
    """
    return datetime.utcnow()


def validate_email(email: str) -> bool:
    """
    Basic email validation.
    """
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def sanitize_input(input_str: str, max_length: Optional[int] = None) -> str:
    """
    Sanitize input string by stripping whitespace and optionally limiting length.
    """
    sanitized = input_str.strip()
    if max_length and len(sanitized) > max_length:
        sanitized = sanitized[:max_length]
    return sanitized