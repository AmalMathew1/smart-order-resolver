"""
Domain enums for SmartOrderResolver.

Uses (str, Enum) mixin pattern for Python 3.8 compatibility
(StrEnum was added in 3.11). String values enable direct
JSON serialization and database storage.
"""

from enum import Enum


class IntentType(str, Enum):
    """Supported complaint intent types."""

    TRACKING_MISSING = "tracking_missing"
    UPDATE_PHONE = "update_phone"
    UPDATE_ADDRESS = "update_address"
    CANCEL_ORDER = "cancel_order"
    REFUND_REQUEST = "refund_request"
    EXCHANGE_REQUEST = "exchange_request"
    DELIVERY_DELAY = "delivery_delay"
    PAYMENT_INQUIRY = "payment_inquiry"
    UNKNOWN = "unknown"


class ComplaintStatus(str, Enum):
    """Complaint lifecycle statuses."""

    PENDING = "pending"
    AWAITING_INFO = "awaiting_info"
    AUTO_RESOLVED = "auto_resolved"
    ESCALATED = "escalated"
    MANUALLY_RESOLVED = "manually_resolved"


class ResolutionResult(str, Enum):
    """Outcome of a resolution attempt."""

    SUCCESS = "success"
    FAILURE = "failure"
    SKIPPED = "skipped"


# Intents that can be auto-resolved without human intervention
AUTOMATABLE_INTENTS = frozenset({
    IntentType.TRACKING_MISSING,
    IntentType.UPDATE_PHONE,
    IntentType.UPDATE_ADDRESS,
    IntentType.CANCEL_ORDER,
})

# Required entities per intent for auto-resolution
REQUIRED_ENTITIES = {
    IntentType.TRACKING_MISSING: ("order_id",),
    IntentType.UPDATE_PHONE: ("order_id", "phone_number"),
    IntentType.UPDATE_ADDRESS: ("order_id", "address"),
    IntentType.CANCEL_ORDER: ("order_id",),
    IntentType.REFUND_REQUEST: ("order_id",),
    IntentType.EXCHANGE_REQUEST: ("order_id",),
    IntentType.DELIVERY_DELAY: ("order_id",),
    IntentType.PAYMENT_INQUIRY: ("order_id",),
}

# Follow-up prompts when entities are missing
FOLLOW_UP_PROMPTS = {
    "order_id": "Could you please provide your order ID? "
                "It looks like #12345 or ORD-2021-1234.",
    "phone_number": "What is the correct phone number you'd like "
                    "us to update? (e.g., 081234567890)",
    "address": "What is the correct delivery address?",
    "email": "Could you provide your email address for "
             "follow-up communication?",
}
