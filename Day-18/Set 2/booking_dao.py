class BookingDAO:

    def __init__(self):
        self.bookings = {}

    def save_booking(self, booking):
        booking_id = len(self.bookings) + 1
        self.bookings[booking_id] = booking
        return booking_id

    def get_available_seats(self, total_seats):
        booked_seats = len(self.bookings)
        return total_seats - booked_seats

    def get_booking(self, booking_id):
        return self.bookings.get(booking_id)
