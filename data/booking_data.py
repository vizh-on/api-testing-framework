def build_booking(
    firstname="Alex",
    lastname="Smith",
    totalprice=150,
    depositpaid=True,
    checkin="2027-01-10",
    checkout="2027-01-15",
    additionalneeds="Breakfast",
):
    return {
        "firstname": firstname,
        "lastname": lastname,
        "totalprice": totalprice,
        "depositpaid": depositpaid,
        "bookingdates": {"checkin": checkin, "checkout": checkout},
        "additionalneeds": additionalneeds,
    }
