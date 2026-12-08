import pytest

from datetime import datetime as RealDateTime
from unittest.mock import Mock, MagicMock, patch

from booking_service import (
    BookingService,
    is_seat_available
)

from booking_dao import BookingDAO
from payment_gateway import PaymentGateway


# ==========================================
# FIXTURES
# ==========================================

@pytest.fixture
def booking_dao():
    return Mock(spec=BookingDAO)


@pytest.fixture
def payment_gateway():
    return MagicMock(spec=PaymentGateway)


@pytest.fixture
def booking_service(booking_dao, payment_gateway):
    return BookingService(
        booking_dao,
        payment_gateway
    )


@pytest.fixture
def valid_booking_data():
    return {
        "customer_name": "Divya",
        "travel_date": RealDateTime(2027, 1, 15, 10, 0),
        "requested_seats": 2,
        "total_seats": 40,
        "amount": 2500,
        "payment_method": "UPI"
    }


# ==========================================
# SEAT AVAILABILITY TESTS
# ==========================================

@pytest.mark.parametrize(
    "available_seats, requested_seats, expected",
    [
        (10, 2, True),
        (5, 5, True),
        (2, 2, True),
        (1, 2, False),
        (0, 1, False),
        (20, 15, True),
    ]
)
def test_seat_availability(
    available_seats,
    requested_seats,
    expected
):
    assert is_seat_available(
        available_seats,
        requested_seats
    ) is expected


def test_negative_available_seats():
    with pytest.raises(ValueError):
        is_seat_available(-1, 2)


def test_zero_requested_seats():
    with pytest.raises(ValueError):
        is_seat_available(10, 0)


def test_invalid_seat_input():
    with pytest.raises(ValueError):
        is_seat_available("ten", 2)

# ==========================================
# SUCCESSFUL BOOKING TEST
# ==========================================

def test_successful_booking(
    booking_service,
    booking_dao,
    payment_gateway,
    valid_booking_data
):

    booking_dao.get_available_seats.return_value = 10

    payment_gateway.process_payment.return_value = {
        "status": "success",
        "amount": 2500
    }

    booking_dao.save_booking.return_value = 101

    result = booking_service.book_ticket(
        **valid_booking_data
    )

    assert result["booking_id"] == 101
    assert result["status"] == "confirmed"

    booking_dao.get_available_seats.assert_called_once_with(40)

    payment_gateway.process_payment.assert_called_once_with(
        2500,
        "UPI"
    )

    booking_dao.save_booking.assert_called_once_with(
        result["booking"]
    )

# ==========================================
# PAYMENT FAILURE TEST
# ==========================================

def test_payment_failure(
    booking_service,
    booking_dao,
    payment_gateway,
    valid_booking_data
):

    booking_dao.get_available_seats.return_value = 10

    payment_gateway.process_payment.side_effect = RuntimeError(
        "Payment gateway unavailable"
    )

    with pytest.raises(RuntimeError, match="Payment gateway unavailable"):
        booking_service.book_ticket(**valid_booking_data)

    payment_gateway.process_payment.assert_called_once_with(
        2500,
        "UPI"
    )

    # Booking should not be saved when payment fails.
    booking_dao.save_booking.assert_not_called()


# ==========================================
# PAYMENT DECLINED TEST
# ==========================================

def test_payment_declined(
    booking_service,
    booking_dao,
    payment_gateway,
    valid_booking_data
):

    booking_dao.get_available_seats.return_value = 10

    payment_gateway.process_payment.return_value = {
        "status": "failed"
    }

    with pytest.raises(RuntimeError, match="Payment failed"):
        booking_service.book_ticket(**valid_booking_data)

    booking_dao.save_booking.assert_not_called()


# ==========================================
# DATABASE FAILURE TEST
# ==========================================

def test_database_failure(
    booking_service,
    booking_dao,
    payment_gateway,
    valid_booking_data
):

    booking_dao.get_available_seats.return_value = 10

    payment_gateway.process_payment.return_value = {
        "status": "success"
    }

    booking_dao.save_booking.side_effect = RuntimeError(
        "Database connection lost"
    )

    with pytest.raises(
        RuntimeError,
        match="Booking database operation failed"
    ):
        booking_service.book_ticket(**valid_booking_data)

    payment_gateway.process_payment.assert_called_once_with(
        2500,
        "UPI"
    )

    booking_dao.save_booking.assert_called_once()

    # No second payment should be attempted.
    payment_gateway.process_payment.assert_called_once()

# ==========================================
# SEAT UNAVAILABLE TEST
# ==========================================

def test_seats_unavailable(
    booking_service,
    booking_dao,
    payment_gateway,
    valid_booking_data
):

    booking_dao.get_available_seats.return_value = 1

    with pytest.raises(ValueError, match="not available"):
        booking_service.book_ticket(**valid_booking_data)

    payment_gateway.process_payment.assert_not_called()
    booking_dao.save_booking.assert_not_called()

# ==========================================
# INVALID TRAVEL DATE TEST
# ==========================================

@patch("booking_service.datetime.datetime")
def test_past_travel_date(
    mock_datetime,
    booking_service,
    booking_dao,
    payment_gateway,
    valid_booking_data
):

    mock_datetime.now.return_value = RealDateTime(
        2026, 12, 8, 12, 0
    )

    valid_booking_data["travel_date"] = RealDateTime(
        2026, 12, 7, 10, 0
    )

    with pytest.raises(ValueError, match="future"):
        booking_service.book_ticket(**valid_booking_data)

    booking_dao.get_available_seats.assert_not_called()
    payment_gateway.process_payment.assert_not_called()


# ==========================================
# FUTURE DATE TEST WITH PATCH
# ==========================================

@patch("booking_service.datetime.datetime")
def test_future_travel_date(
    mock_datetime,
    booking_service,
    booking_dao,
    payment_gateway,
    valid_booking_data
):

    mock_datetime.now.return_value = RealDateTime(
        2026, 12, 8, 10, 0
    )

    booking_dao.get_available_seats.return_value = 10
    payment_gateway.process_payment.return_value = {
        "status": "success"
    }
    booking_dao.save_booking.return_value = 102

    result = booking_service.book_ticket(**valid_booking_data)

    assert result["status"] == "confirmed"


# ==========================================
# INVALID CUSTOMER TESTS
# ==========================================

@pytest.mark.parametrize(
    "customer_name",
    ["", "   ", None]
)
def test_invalid_customer_name(
    booking_service,
    booking_dao,
    customer_name,
    valid_booking_data
):

    valid_booking_data["customer_name"] = customer_name

    with pytest.raises(ValueError, match="Customer name"):
        booking_service.book_ticket(**valid_booking_data)

    booking_dao.get_available_seats.assert_not_called()


# ==========================================
# INVALID PAYMENT INPUT TESTS
# ==========================================

def test_zero_booking_amount(
    booking_service,
    booking_dao,
    payment_gateway,
    valid_booking_data
):

    booking_dao.get_available_seats.return_value = 10
    valid_booking_data["amount"] = 0

    with pytest.raises(ValueError, match="positive"):
        booking_service.book_ticket(**valid_booking_data)

    payment_gateway.process_payment.assert_not_called()


def test_invalid_payment_method(
    booking_service,
    booking_dao,
    payment_gateway,
    valid_booking_data
):

    booking_dao.get_available_seats.return_value = 10
    valid_booking_data["payment_method"] = ""

    with pytest.raises(ValueError, match="payment method"):
        booking_service.book_ticket(**valid_booking_data)

    payment_gateway.process_payment.assert_not_called()


# ==========================================
# INVALID DATE TEST
# ==========================================

def test_invalid_date_type(
    booking_service,
    booking_dao,
    valid_booking_data
):

    valid_booking_data["travel_date"] = "2027-01-15"

    with pytest.raises(ValueError, match="travel date"):
        booking_service.book_ticket(**valid_booking_data)

    booking_dao.get_available_seats.assert_not_called()


# ==========================================
# INVALID TOTAL SEATS TEST
# ==========================================

def test_invalid_total_seats(
    booking_service,
    booking_dao,
    valid_booking_data
):

    valid_booking_data["total_seats"] = -10

    with pytest.raises(ValueError, match="negative"):
        booking_service.book_ticket(**valid_booking_data)

    booking_dao.get_available_seats.assert_not_called()


def test_total_seats_wrong_type(
    booking_service,
    booking_dao,
    valid_booking_data
):

    valid_booking_data["total_seats"] = "forty"

    with pytest.raises(ValueError, match="integer"):
        booking_service.book_ticket(**valid_booking_data)

    booking_dao.get_available_seats.assert_not_called()


# ==========================================
# INVALID PAYMENT RESULT
# ==========================================

@pytest.mark.parametrize(
    "payment_result",
    [None, {}, {"status": "pending"}]
)
def test_unsuccessful_payment_result(
    booking_service,
    booking_dao,
    payment_gateway,
    valid_booking_data,
    payment_result
):

    booking_dao.get_available_seats.return_value = 10
    payment_gateway.process_payment.return_value = payment_result

    with pytest.raises(RuntimeError, match="Payment failed"):
        booking_service.book_ticket(**valid_booking_data)

    booking_dao.save_booking.assert_not_called()


# ==========================================
# DAO FAILURE DURING SEAT CHECK
# ==========================================

def test_seat_check_database_failure(
    booking_service,
    booking_dao,
    payment_gateway,
    valid_booking_data
):

    booking_dao.get_available_seats.side_effect = RuntimeError(
        "Database unavailable"
    )

    with pytest.raises(RuntimeError, match="Database unavailable"):
        booking_service.book_ticket(**valid_booking_data)

    payment_gateway.process_payment.assert_not_called()
    booking_dao.save_booking.assert_not_called()
