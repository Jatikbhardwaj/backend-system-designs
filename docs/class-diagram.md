# Class Diagram Description

- Guest
  - id, name, email, phone
- Room
  - id, room_type, price, status
  - book(), check_in(), check_out()
- Reservation
  - id, guest, room, check_in_date, check_out_date, status
  - cancel()
- HotelManagementSystem (Singleton)
  - add_guest(), add_room(), book_room(), cancel_reservation()
  - check_in(), check_out(), process_payment()
- Payment (interface)
  - CashPayment, CreditCardPayment implement Payment
- Enums: RoomType, RoomStatus, ReservationStatus
