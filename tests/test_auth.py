import pytest

from config import PASSWORD, USERNAME


def test_successful_authentication(auth_api):
    response = auth_api.create_token(USERNAME, PASSWORD)

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data.get("token"), str)
    assert data["token"]


@pytest.mark.parametrize(
    "username,password",
    [
        ("wrong_user", "password123"),
        ("admin", "wrong_password"),
        ("wrong_user", "wrong_password"),
    ],
)
def test_authentication_with_invalid_credentials(auth_api, username, password):
    response = auth_api.create_token(username, password)

    # Restful Booker returns HTTP 200 with a reason field for bad credentials.
    assert response.status_code == 200
    data = response.json()
    assert data.get("reason") == "Bad credentials"
    assert "token" not in data
