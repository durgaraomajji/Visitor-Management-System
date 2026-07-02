from enum import Enum


class UserRole(str, Enum):
    ADMIN = "Admin"
    RECEPTIONIST = "Receptionist"


class VisitStatus(str, Enum):
    SCHEDULED = "Scheduled"

    CHECKED_IN = "Checked In"

    CHECKED_OUT = "Checked Out"

    CANCELLED = "Cancelled"