class BookingService:
    def __init__(self):
        self.bookings = {}

    def create(self, tenant_id, operation_id, name):
        if len(self.bookings) >= 2:
            raise ValueError('capacity full')
        booking_id = str(len(self.bookings) + 1)
        result = {'id': booking_id, 'tenant_id': tenant_id, 'operation_id': operation_id, 'name': name}
        self.bookings[booking_id] = result
        return dict(result)

    def get(self, tenant_id, booking_id):
        return dict(self.bookings[booking_id])
