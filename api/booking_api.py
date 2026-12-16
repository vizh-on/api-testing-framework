class BookingAPI:
    def __init__(self, client):
        self.client = client

    def get_all_bookings(self, params=None):
        return self.client.request("GET", "/booking", params=params)

    def get_booking(self, booking_id):
        return self.client.request("GET", f"/booking/{booking_id}")

    def create_booking(self, booking_data):
        return self.client.request("POST", "/booking", json=booking_data)

    def _auth_headers(self, token):
        return {"Cookie": f"token={token}"} if token else {}

    def update_booking(self, booking_id, booking_data, token=None):
        return self.client.request(
            "PUT",
            f"/booking/{booking_id}",
            json=booking_data,
            headers=self._auth_headers(token),
        )

    def partial_update_booking(self, booking_id, booking_data, token=None):
        return self.client.request(
            "PATCH",
            f"/booking/{booking_id}",
            json=booking_data,
            headers=self._auth_headers(token),
        )

    def delete_booking(self, booking_id, token=None):
        return self.client.request(
            "DELETE",
            f"/booking/{booking_id}",
            headers=self._auth_headers(token),
        )
