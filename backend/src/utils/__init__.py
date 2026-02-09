from datetime import datetime
from typing import Any, Dict
import logging

# Set up basic logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def get_current_timestamp() -> datetime:
    """Get the current timestamp."""
    return datetime.utcnow()


def create_response(success: bool, data: Any = None, message: str = "") -> Dict:
    """Create a standardized response."""
    return {
        "success": success,
        "data": data,
        "message": message,
        "timestamp": get_current_timestamp().isoformat()
    }


def handle_error(error: Exception, context: str = "") -> Dict:
    """Handle errors and return a standardized error response."""
    logger.error(f"Error in {context}: {str(error)}")
    return create_response(
        success=False,
        message=f"An error occurred: {str(error)}",
        data=None
    )


def validate_uuid(uuid_string: str) -> bool:
    """Validate if a string is a valid UUID."""
    try:
        uuid_obj = uuid.UUID(uuid_string)
        return str(uuid_obj) == uuid_string
    except ValueError:
        return False