from src.payments.payment import Payment


class CashPayment(Payment):
    def process_payment(self, amount: float) -> None:
        print(f"[PAYMENT] Cash payment of ₹{amount} processed successfully")