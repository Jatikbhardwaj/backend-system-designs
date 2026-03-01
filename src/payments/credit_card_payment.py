from src.payments.payment import Payment


class CreditCardPayment(Payment):
    def process_payment(self, amount: float) -> None:
        print(f"[PAYMENT] Credit card payment of ₹{amount} processed successfully")