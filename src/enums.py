from enum import Enum


class RoomType(Enum):
    SINGLE = "Single"
    DOUBLE = "Double"
    DELUXE = "Deluxe"
    SUITE = "Suite"


class RoomStatus(Enum):
    AVAILABLE = "Available"
    BOOKED = "Booked"
    OCCUPIED = "Occupied"


class ReservationStatus(Enum):
    CONFIRMED = "Confirmed"
    CANCELLED = "Cancelled"
