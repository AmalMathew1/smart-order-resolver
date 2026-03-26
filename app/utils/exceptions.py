"""
Custom exception hierarchy for SmartOrderResolver.

All exceptions carry a human-readable message and an optional
details dict for structured error context. Exceptions are
immutable data carriers — no mutable state.

Hierarchy:
    SmartResolverError (base)
    ├── NLPError              — preprocessing / classification failures
    ├── EntityExtractionError — entity extraction failures
    ├── ResolutionError       — handler / resolution failures
    ├── OrderAPIError         — external Order API failures
    └── ValidationError       — input validation failures
"""

from typing import Any, Dict, Optional


class SmartResolverError(Exception):
    """Base exception for all SmartOrderResolver errors."""

    def __init__(
        self,
        message: str,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message)
        self._message = message
        self._details = details or {}

    @property
    def message(self) -> str:
        return self._message

    @property
    def details(self) -> Dict[str, Any]:
        return dict(self._details)

    def to_dict(self) -> Dict[str, Any]:
        """Serialize exception for API responses or logging."""
        return {
            "error_type": self.__class__.__name__,
            "message": self._message,
            "details": self._details,
        }


class NLPError(SmartResolverError):
    """Raised when text preprocessing or classification fails."""
    pass


class EntityExtractionError(SmartResolverError):
    """Raised when entity extraction encounters an error."""
    pass


class ResolutionError(SmartResolverError):
    """Raised when complaint resolution fails."""
    pass


class OrderAPIError(SmartResolverError):
    """Raised when the Order Management API call fails."""

    def __init__(
        self,
        message: str,
        status_code: Optional[int] = None,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message, details)
        self._status_code = status_code

    @property
    def status_code(self) -> Optional[int]:
        return self._status_code

    def to_dict(self) -> Dict[str, Any]:
        result = super().to_dict()
        result["status_code"] = self._status_code
        return result


class ValidationError(SmartResolverError):
    """Raised when input validation fails."""
    pass
