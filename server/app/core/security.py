"""Compatibility imports for authentication helpers.

The helpers live in ``app.models.security``; routes continue to import this
module as their stable public location.
"""

from app.models.security import (
    create_access_token,
    get_current_user,
    get_password_hash,
    oauth2_scheme,
    verify_password,
)

__all__ = [
    "create_access_token",
    "get_current_user",
    "get_password_hash",
    "oauth2_scheme",
    "verify_password",
]
