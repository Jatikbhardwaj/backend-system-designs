from hotel_management_system import HotelManagementSystem
from models.guest import Guest
from models.room import Room
from enums import RoomType
from payments.credit_card_payment import CreditCardPayment


def main():
    system = HotelManagementSystem.get_instance()

    guest = Guest("Jatik Bhardwaj", "jatik@gmail.com", "+91-123000000")
    room = Room(RoomType.DELUXE, 5000)

    system.add_guest(guest)
    system.add_room(room)

    reservation = system.book_room(
        guest.id,
        room.id,
        check_in="2025-03-01",
        check_out="2025-03-05"
    )

    print("Reservation created:", reservation)

    system.check_in(reservation.id)
    print("Guest checked in")

    payment = CreditCardPayment()
    system.process_payment(payment, room.price)

    system.check_out(reservation.id)
    print("Guest checked out")


if __name__ == "__main__":
    main()