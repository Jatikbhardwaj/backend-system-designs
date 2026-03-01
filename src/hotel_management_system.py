from threading import Lock
from models.guest import Guest
from models.room import Room
from models.reservation import Reservation
from payments.payment import Payment


class HotelManagementSystem:
    _instance = None
    _lock = Lock()

    def __init__(self):
        self.guests = {}
        self.rooms = {}
        self.reservations = {}

    @classmethod
    def get_instance(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = cls()
            return cls._instance

    def add_guest(self, guest: Guest):
        self.guests[guest.id] = guest

    def add_room(self, room: Room):
        self.rooms[room.id] = room

    def book_room(self, guest_id: str, room_id: str, check_in: str, check_out: str) -> Reservation:
        with self._lock:
            room = self.rooms.get(room_id)
            if not room:
                raise Exception("Room not found")

            room.book()
            reservation = Reservation(self.guests[guest_id], room, check_in, check_out)
            self.reservations[reservation.id] = reservation
            return reservation

    def cancel_reservation(self, reservation_id: str):
        reservation = self.reservations.get(reservation_id)
        if not reservation:
            raise Exception("Reservation not found")
        reservation.cancel()

    def check_in(self, reservation_id: str):
        self.reservations[reservation_id].room.check_in()

    def check_out(self, reservation_id: str):
        self.reservations[reservation_id].room.check_out()

    def process_payment(self, payment: Payment, amount: float):
        payment.process_payment(amount)