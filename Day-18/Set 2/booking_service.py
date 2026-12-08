import datetime
from datetime import datetime as DateTime

def is_seat_available(available_seats, requested_seats):
    """Check whether the requested seats are available."""

    if not isinstance(available_seats, int) or isinstance(available_seats, bool):
        raise ValueError("Available seats must be an integer.")

    if not isinstance(requested_seats, int) or isinstance(requested_seats, bool):
        raise ValueError("Requested seats must be an integer.")

    if available_seats < 0:
        raise ValueError("Available seats cannot be negative.")

    if requested_seats <= 0:
        raise ValueError("Requested seats must be positive.")

    return requested_seats <= available_seats


class BookingService:

    def __init__(self, booking_dao, payment_gateway):
        self.booking_dao = booking_dao
        self.payment_gateway = payment_gateway

    def book_ticket(
        self,
        customer_name,
        travel_date,
        requested_seats,
        total_seats,
        amount,
        payment_method
    ):

        # Validate customer name
        if not isinstance(customer_name, str) or not customer_name.strip():
            raise ValueError("Customer name cannot be empty.")

        # Validate travel date
        if not isinstance(travel_date, DateTime):
            raise ValueError("Invalid travel date.")

        if travel_date <= datetime.datetime.now():
            raise ValueError("Travel date must be in the future.")

        # Validate total seats
        if not isinstance(total_seats, int) or isinstance(total_seats, bool):
            raise ValueError("Total seats must be an integer.")

        if total_seats < 0:
            raise ValueError("Total seats cannot be negative.")

        # Check seat availability
        available_seats = self.booking_dao.get_available_seats(total_seats)

        if not is_seat_available(available_seats, requested_seats):
            raise ValueError("Requested seats are not available.")

        # Validate amount and payment method
        if amount <= 0:
            raise ValueError("Booking amount must be positive.")

        if not isinstance(payment_method, str) or not payment_method.strip():
            raise ValueError("Invalid payment method.")

        # Process payment
        payment_result = self.payment_gateway.process_payment(
            amount,
            payment_method
        )

        if not payment_result or payment_result.get("status") != "success":
            raise RuntimeError("Payment failed.")

        # Prepare booking details
        booking = {
            "customer_name": customer_name,
            "travel_date": travel_date,
            "seats": requested_seats,
            "amount": amount,
            "payment_method": payment_method,
            "payment_status": "success"
        }

        # Save booking
        try:
            booking_id = self.booking_dao.save_booking(booking)
        except Exception as exc:
            raise RuntimeError("Booking database operation failed.") from exc

        return {
            "booking_id": booking_id,
            "status": "confirmed",
            "booking": booking
        }
