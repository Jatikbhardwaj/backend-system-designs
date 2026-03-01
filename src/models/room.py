import uuid
from src.enums import RoomStatus, RoomType


class Room:
    def __init__(self, room_type: RoomType, price: float):
        self.id = str(uuid.uuid4())
        self.room_type = room_type
        self.price = price
        self.status = RoomStatus.AVAILABLE

    def book(self):
        if self.status != RoomStatus.AVAILABLE:
            raise Exception("Room is not available for booking")
        self.status = RoomStatus.BOOKED

    def check_in(self):
        if self.status != RoomStatus.BOOKED:
            raise Exception("Room must be booked before check-in")
        self.status = RoomStatus.OCCUPIED

    def check_out(self):
        self.status = RoomStatus.AVAILABLE

    def __repr__(self):
        return f"Room(id={self.id}, type={self.room_type.value}, status={self.status.value})"
