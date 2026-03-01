import uuid

from src.enums import ReservationStatus, RoomStatus
from src.models.guest import Guest
from src.models.room import Room


class Reservation:
    def __init__(self, guest: Guest, room: Room, check_in_date: str, check_out_date: str):
        self.id = str(uuid.uuid4())
        self.guest = guest
        self.room = room
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date
        self.status = ReservationStatus.CONFIRMED

    def cancel(self):
        if self.status == ReservationStatus.CANCELLED:
            return
        self.status = ReservationStatus.CANCELLED
        self.room.status = RoomStatus.AVAILABLE

    def __repr__(self):
        return f"Reservation(id={self.id}, guest={self.guest.name}, room={self.room.room_type.value})"
