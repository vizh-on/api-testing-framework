from data.booking_data import build_booking


def test_get_all_bookings(booking_api):
    response = booking_api.get_all_bookings()
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)
    for item in data:
        assert isinstance(item.get("bookingid"), int)


def test_get_booking_by_id(booking_api, created_booking):
    response = booking_api.get_booking(created_booking)
    assert response.status_code == 200

    data = response.json()
    assert data["firstname"] == "Alex"
    assert data["lastname"] == "Smith"
    assert data["totalprice"] == 150
    assert data["depositpaid"] is True
    assert set(data["bookingdates"]) == {"checkin", "checkout"}


def test_get_nonexistent_booking(booking_api):
    response = booking_api.get_booking(99999999)
    assert response.status_code == 404


def test_create_booking(booking_api, auth_token):
    booking_id = None
    try:
        payload = build_booking(
            firstname="John", lastname="Brown", totalprice=250
        )
        response = booking_api.create_booking(payload)
        assert response.status_code == 200

        data = response.json()
        booking_id = data.get("bookingid")
        assert isinstance(booking_id, int)
        assert data.get("booking") == payload
    finally:
        if booking_id is not None:
            cleanup = booking_api.delete_booking(booking_id, auth_token)
            assert cleanup.status_code in (201, 404)


def test_filter_bookings_by_firstname(booking_api, created_booking):
    response = booking_api.get_all_bookings(params={"firstname": "Alex"})
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert created_booking in [item["bookingid"] for item in data]


def test_put_update_booking(booking_api, created_booking, auth_token):
    updated = build_booking(
        firstname="Updated",
        lastname="Customer",
        totalprice=500,
        depositpaid=False,
        additionalneeds="Dinner",
    )
    response = booking_api.update_booking(created_booking, updated, auth_token)
    assert response.status_code == 200
    assert response.json() == updated

    check = booking_api.get_booking(created_booking)
    assert check.status_code == 200
    assert check.json()["firstname"] == "Updated"


def test_patch_partial_update(booking_api, created_booking, auth_token):
    response = booking_api.partial_update_booking(
        created_booking, {"firstname": "PatchedName"}, auth_token
    )
    assert response.status_code == 200

    data = response.json()
    assert data["firstname"] == "PatchedName"
    assert data["lastname"] == "Smith"
    assert data["totalprice"] == 150


def test_update_booking_without_auth(booking_api, created_booking):
    response = booking_api.update_booking(
        created_booking, build_booking(firstname="Unauthorized")
    )
    assert response.status_code == 403


def test_delete_booking(booking_api, created_booking, auth_token):
    response = booking_api.delete_booking(created_booking, auth_token)
    assert response.status_code == 201

    check = booking_api.get_booking(created_booking)
    assert check.status_code == 404
