class PaymentGateway:

    def process_payment(self, amount, payment_method):
        if amount <= 0:
            raise ValueError("Payment amount must be positive.")

        return {
            "status": "success",
            "amount": amount,
            "payment_method": payment_method
        }
